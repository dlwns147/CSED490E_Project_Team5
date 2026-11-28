#!/usr/bin/env python3
"""Manage this lab's local Ollama process and save reproducible C++ generations.

Run start, status, stop, pull [MODEL], or generate --mode cheap|think
--seed INTEGER --run-id NAME. Generated code is saved, never executed here.
"""
from __future__ import annotations

import argparse
from contextlib import contextmanager
from datetime import datetime, timezone
import fcntl
import hashlib
import json
import os
from pathlib import Path
import re
import signal
import socket
import subprocess
import sys
import time
import urllib.error
import urllib.request

ROOT = Path(__file__).resolve().parents[1]
BINARY = ROOT / "tools/ollama/bin/ollama"
HOST = "127.0.0.1:11435"
BASE_URL = "http://" + HOST
RUNS = ROOT / "runs"
MODELS = ROOT / "models"
SERVER_HOME = ROOT / "tools/ollama-home"
SERVER_CACHE = SERVER_HOME / ".cache"
STATE = RUNS / "ollama-server.json"
LOG = RUNS / "ollama-server.log"
CONFIG = ROOT / "configs/model.json"
PROMPT = ROOT / "prompts/matching.txt"
OPENER = urllib.request.build_opener(urllib.request.ProxyHandler({}))
DEFAULT_OPTIONS = {"num_ctx": 16384, "temperature": 0.6, "top_p": 0.95, "top_k": 20}
DEFAULT_BUDGETS = {"cheap": 2048, "think": 8192}
MAX_API_BYTES = 64 * 1024 * 1024
SYSTEM_PROMPT = (
    "You are a competitive programming assistant. In your final answer, output "
    "exactly one complete C++17 program in a single cpp code block. "
    "Do not include explanations, tests, or additional code blocks in the final answer."
)


class LabError(RuntimeError):
    pass


def utc_now():
    return datetime.now(timezone.utc).isoformat()


def save_json(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n",
                    encoding="utf-8")


def api(path, data=None, timeout=10):
    body = None if data is None else json.dumps(data).encode("utf-8")
    req = urllib.request.Request(BASE_URL + path, data=body,
                                 headers={"Content-Type": "application/json"})
    try:
        with OPENER.open(req, timeout=timeout) as response:
            raw = response.read(MAX_API_BYTES + 1)
    except urllib.error.HTTPError as exc:
        detail = exc.read(8192).decode("utf-8", errors="replace")
        raise LabError(f"Ollama HTTP {exc.code}: {detail}") from exc
    except (urllib.error.URLError, TimeoutError, OSError) as exc:
        raise LabError(f"Ollama request failed: {exc}") from exc
    if len(raw) > MAX_API_BYTES:
        raise LabError("Ollama response exceeded 64 MiB.")
    try:
        result = json.loads(raw)
    except (ValueError, UnicodeError) as exc:
        raise LabError("Ollama returned invalid JSON.") from exc
    if not isinstance(result, dict):
        raise LabError("Ollama returned a non-object response.")
    if result.get("error"):
        raise LabError(str(result["error"]))
    return result


def port_in_use():
    with socket.socket() as sock:
        sock.settimeout(0.3)
        return sock.connect_ex(("127.0.0.1", 11435)) == 0


def process_identity(pid):
    """Read only identity data needed to establish ownership; never print env."""
    if not isinstance(pid, int) or pid <= 1:
        raise LabError("Invalid managed server PID.")
    proc = Path("/proc") / str(pid)
    try:
        stat = (proc / "stat").read_text()
        fields = stat[stat.rfind(")") + 2:].split()
        if fields[0] == "Z":
            return None
        return {
            "exe": os.readlink(proc / "exe"),
            "argv": [x.decode() for x in (proc / "cmdline").read_bytes().split(b"\0") if x],
            "start_ticks": fields[19],
            "environment": set((proc / "environ").read_bytes().split(b"\0")),
        }
    except (FileNotFoundError, ProcessLookupError):
        return None
    except (OSError, UnicodeError, IndexError) as exc:
        raise LabError(f"Cannot validate server PID {pid}: {exc}") from exc


def read_state():
    if not STATE.exists():
        return None
    try:
        state = json.loads(STATE.read_text(encoding="utf-8"))
    except (ValueError, OSError) as exc:
        raise LabError(f"Invalid server state: {STATE}") from exc
    if not isinstance(state, dict):
        raise LabError(f"Invalid server state: {STATE}")
    return state


def owned_identity(state):
    identity = process_identity(state.get("pid"))
    if identity is None:
        return None
    expected = str(BINARY.resolve())
    expected_env = {
        f"OLLAMA_HOST={HOST}".encode(),
        f"OLLAMA_MODELS={MODELS.resolve()}".encode(),
        b"OLLAMA_NO_CLOUD=1",
        f"HOME={SERVER_HOME.resolve()}".encode(),
        f"XDG_CACHE_HOME={SERVER_CACHE.resolve()}".encode(),
    }
    if (identity["exe"] != expected
            or identity["argv"] != [expected, "serve"]
            or identity["start_ticks"] != str(state.get("start_ticks"))
            or not expected_env.issubset(identity["environment"])):
        raise LabError("Recorded PID is not this lab's Ollama server; refusing to control it.")
    return identity


@contextmanager
def server_lock():
    RUNS.mkdir(parents=True, exist_ok=True)
    with (RUNS / "ollama-server.lock").open("a") as handle:
        fcntl.flock(handle, fcntl.LOCK_EX)
        try:
            yield
        finally:
            fcntl.flock(handle, fcntl.LOCK_UN)


def server_start():
    with server_lock():
        state = read_state()
        if state and owned_identity(state):
            version = api("/api/version")
            return {"running": True, "pid": state["pid"], "host": HOST, **version}
        if port_in_use():
            raise LabError(f"{HOST} is already occupied by an unmanaged process.")
        if not BINARY.is_file() or not os.access(BINARY, os.X_OK):
            raise LabError(f"Install the lab-local Ollama binary first: {BINARY}")
        MODELS.mkdir(parents=True, exist_ok=True)
        SERVER_CACHE.mkdir(parents=True, exist_ok=True)
        env = os.environ.copy()
        env.update({
            "HOME": str(SERVER_HOME.resolve()),
            "XDG_CACHE_HOME": str(SERVER_CACHE.resolve()),
            "OLLAMA_HOST": HOST,
            "OLLAMA_MODELS": str(MODELS.resolve()),
            "OLLAMA_NO_CLOUD": "1",
            "OLLAMA_NUM_PARALLEL": "1",
            "OLLAMA_MAX_LOADED_MODELS": "1",
            "OLLAMA_CONTEXT_LENGTH": "16384",
            "OLLAMA_KEEP_ALIVE": "0",
        })
        with LOG.open("ab") as log:
            process = subprocess.Popen(
                [str(BINARY.resolve()), "serve"], cwd=ROOT, env=env,
                stdin=subprocess.DEVNULL, stdout=log, stderr=subprocess.STDOUT,
                start_new_session=True, close_fds=True,
            )
        identity = process_identity(process.pid)
        if identity is None:
            raise LabError(f"Ollama exited while starting. See {LOG}")
        state = {"pid": process.pid, "start_ticks": identity["start_ticks"],
                 "host": HOST, "models": str(MODELS.resolve()),
                 "server_home": str(SERVER_HOME.resolve()), "started_at": utc_now()}
        save_json(STATE, state)
        deadline = time.monotonic() + 30
        while time.monotonic() < deadline:
            if process.poll() is not None:
                STATE.unlink(missing_ok=True)
                raise LabError(f"Ollama exited with {process.returncode}. See {LOG}")
            try:
                version = api("/api/version", timeout=0.5)
                owned_identity(state)
                return {"running": True, "pid": process.pid, "host": HOST, **version}
            except LabError:
                time.sleep(0.2)
        raise LabError(f"Ollama did not become ready within 30 seconds. See {LOG}; use stop.")


def server_status():
    state = read_state()
    if not state or not owned_identity(state):
        return {"running": False, "managed": False, "host": HOST,
                "port_in_use": port_in_use()}
    version = api("/api/version", timeout=2)
    return {"running": True, "managed": True, "pid": state["pid"],
            "host": HOST, "models_directory": str(MODELS), **version}


def server_stop():
    with server_lock():
        state = read_state()
        if not state or not owned_identity(state):
            STATE.unlink(missing_ok=True)
            return {"running": False, "message": "No managed server is running."}
        pid = state["pid"]
        # A pidfd pins the process identity across validation and signalling.
        pidfd = os.pidfd_open(pid) if hasattr(os, "pidfd_open") else None
        try:
            if owned_identity(state) is None:
                STATE.unlink(missing_ok=True)
                return {"running": False}
            if pidfd is not None and hasattr(signal, "pidfd_send_signal"):
                signal.pidfd_send_signal(pidfd, signal.SIGTERM)
            else:
                os.kill(pid, signal.SIGTERM)
        except ProcessLookupError:
            pass
        finally:
            if pidfd is not None:
                os.close(pidfd)
        deadline = time.monotonic() + 15
        while time.monotonic() < deadline:
            if owned_identity(state) is None:
                STATE.unlink(missing_ok=True)
                return {"running": False, "stopped_pid": pid}
            time.sleep(0.2)
        raise LabError(f"Server PID {pid} has not stopped; state retained for inspection.")


def load_config(required=False):
    if not CONFIG.exists():
        if required:
            raise LabError(f"Missing model configuration: {CONFIG}")
        return {}
    try:
        config = json.loads(CONFIG.read_text(encoding="utf-8"))
    except (OSError, ValueError) as exc:
        raise LabError(f"Cannot read model configuration: {CONFIG}") from exc
    if not isinstance(config, dict):
        raise LabError("model.json must contain a JSON object.")
    configured_host = config.get("host", HOST).removeprefix("http://").rstrip("/")
    if configured_host != HOST:
        raise LabError(f"This isolated launcher only permits {HOST}.")
    return config


def model_name(config, explicit=None):
    name = explicit or config.get("model", "qwen3:4b-q4_K_M")
    if not isinstance(name, str) or not name.strip() or name.lower().endswith("-cloud"):
        raise LabError("Specify a nonempty local model name.")
    return name


def model_info(model):
    names = {model, model if ":" in model else model + ":latest"}
    for item in api("/api/tags").get("models", []):
        if item.get("name") in names or item.get("model") in names:
            return item
    raise LabError(f"Model {model!r} is not installed; run local_model.py pull {model}.")


def pull_model(model):
    server_start()
    body = json.dumps({"model": model, "stream": True}).encode("utf-8")
    req = urllib.request.Request(BASE_URL + "/api/pull", data=body,
                                 headers={"Content-Type": "application/json"})
    last_print = 0.0
    last_status = None
    success = False
    try:
        with OPENER.open(req, timeout=1800) as response:
            for line in response:
                if not line.strip():
                    continue
                event = json.loads(line)
                if event.get("error"):
                    raise LabError(str(event["error"]))
                status = event.get("status", "downloading")
                now = time.monotonic()
                if status != last_status or now - last_print >= 5:
                    total = event.get("total", 0)
                    progress = (f" {100 * event.get('completed', 0) / total:.1f}%"
                                if total else "")
                    print(status + progress, flush=True)
                    last_print, last_status = now, status
                success = success or status == "success"
    except (urllib.error.URLError, OSError, ValueError) as exc:
        raise LabError(f"Model download failed: {exc}") from exc
    if not success:
        raise LabError("Model pull stream ended without reporting success.")
    return model_info(model)


def extract_cpp(text):
    if not isinstance(text, str) or not text.strip():
        raise LabError("The model returned no answer text.")
    text = text.strip()
    if "```" in text:
        blocks = list(re.finditer(r"```([^\n`]*)\n(.*?)```", text, re.DOTALL))
        if len(blocks) != 1 or text.count("```") != 2:
            raise LabError("Expected exactly one complete fenced C++ block.")
        if blocks[0].group(1).strip().lower() not in {"cpp", "c++", "cxx", ""}:
            raise LabError("The answer's code fence is not C++.")
        text = blocks[0].group(2).strip()
    if not text or not re.search(r"\b(?:int|auto|signed(?:\s+int)?)\s+main\s*\(", text):
        raise LabError("The answer is not a standalone C++ program with main().")
    return text + "\n"


def render_prompt(config, model, info, prompt, mode):
    """Render either the server-template request or the audited Qwen3 one-turn form."""
    prompt_format = config.get("prompt_format", "ollama-template")
    family = str(info.get("details", {}).get("family", "")).lower()
    if prompt_format == "qwen3-official-raw-v1":
        if family != "qwen3":
            raise LabError("qwen3-official-raw-v1 only supports model family qwen3.")
        for text in (prompt, SYSTEM_PROMPT):
            if re.search(r"<\|[^>]*\|>", text):
                raise LabError("Raw prompt source must not contain role/special-token markers.")
        template_path = ROOT / "configs/qwen3-official-chat-template.txt"
        try:
            official_template = template_path.read_bytes()
        except OSError as exc:
            raise LabError(f"Missing audited Qwen3 template: {template_path}") from exc
        rendered = (
            "<|im_start|>system\n" + SYSTEM_PROMPT + "<|im_end|>\n"
            "<|im_start|>user\n" + prompt + "<|im_end|>\n"
            "<|im_start|>assistant\n"
        )
        if mode == "cheap":
            rendered += "<think>\n\n</think>\n\n"
        return rendered, {"raw": True}, {
            "format": prompt_format,
            "server_template_bypassed": True,
            "qwen_prompt_suffix": None,
            "official_enable_thinking": mode == "think",
            "official_template_sha256": hashlib.sha256(official_template).hexdigest(),
            "official_template_file": str(template_path),
            "renderer_scope": "Exactly one system message and one user message, no tools",
            "hash_scope": "Complete raw API prompt including roles, system, and generation prefix",
            "control_note": (
                "Official one-turn Qwen3 rendering: cheap closes an empty think block; "
                "think leaves the assistant prefix open. Server template is bypassed."
            ),
        }
    if prompt_format != "ollama-template":
        raise LabError(f"Unsupported prompt_format: {prompt_format!r}")
    is_qwen3 = family == "qwen3" or model.lower().split("/")[-1].startswith("qwen3")
    suffix = ("/think" if mode == "think" else "/no_think") if is_qwen3 else ""
    rendered = prompt.rstrip() + ("\n\n" + suffix if suffix else "") + "\n"
    return rendered, {"system": SYSTEM_PROMPT}, {
        "format": prompt_format,
        "server_template_bypassed": False,
        "qwen_prompt_suffix": suffix or None,
        "hash_scope": "API prompt after mode suffix; not server chat-template expansion",
        "control_note": "Requested mode is not proof that hidden or unlabelled reasoning is absent.",
    }


def generate(args):
    if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]{0,79}", args.run_id):
        raise LabError("run-id must be 1-80 characters: letters, digits, _, -, or dots.")
    config = load_config(required=True)
    model = model_name(config)
    options = dict(DEFAULT_OPTIONS)
    extra_options = config.get("options", {})
    budgets = config.get("budgets", {})
    if not isinstance(extra_options, dict) or not isinstance(budgets, dict):
        raise LabError("options and budgets must be JSON objects.")
    options.update(extra_options)
    budget = budgets.get(args.mode, DEFAULT_BUDGETS[args.mode])
    if not isinstance(budget, int) or isinstance(budget, bool) or budget < 1:
        raise LabError("Each token budget must be a positive integer.")
    options.update({"seed": args.seed, "num_predict": budget})
    try:
        prompt = PROMPT.read_text(encoding="utf-8")
    except OSError as exc:
        raise LabError(f"Cannot read prompt: {PROMPT}") from exc
    if not prompt.strip():
        raise LabError("The prompt file is empty.")
    outdir = RUNS / args.run_id
    if outdir.exists():
        raise LabError(f"Run already exists; choose a new run-id: {outdir}")
    engine = server_start()
    info = model_info(model)
    lock_path = ROOT / "configs/model-lock.json"
    if lock_path.exists():
        expected = json.loads(lock_path.read_text(encoding="utf-8"))["model"]
        if expected.get("name") != model or expected.get("digest") != info.get("digest"):
            raise LabError("Configured model differs from model-lock.json; review and update the lock before a new experiment.")
    shown = api("/api/show", {"model": model})
    template = shown.get("template", "")
    if not isinstance(template, str):
        raise LabError("Ollama /api/show returned a non-text template.")
    rendered_prompt, rendering_fields, rendering = render_prompt(
        config, model, info, prompt, args.mode
    )
    # This is a conservative input allowance, not an exact tokenizer count.
    # The raw prompt already contains the system message.
    system_bytes = 0 if rendering["server_template_bypassed"] else len(SYSTEM_PROMPT.encode("utf-8"))
    prompt_allowance = max(
        1024, len(rendered_prompt.encode("utf-8")) + system_bytes + 512
    )
    num_ctx = options.get("num_ctx")
    if not isinstance(num_ctx, int) or isinstance(num_ctx, bool) or num_ctx <= 0:
        raise LabError("num_ctx must be a positive integer.")
    if num_ctx <= budget + prompt_allowance:
        raise LabError(
            f"num_ctx={num_ctx} must exceed output budget {budget} + conservative "
            f"prompt allowance {prompt_allowance}. Increase configs/model.json num_ctx."
        )
    think_requested = args.mode == "think"
    thinking_info = shown.get("thinking")
    supported = thinking_info.get("values") if isinstance(thinking_info, dict) else None
    advertised = (think_requested in supported) if isinstance(supported, list) else None
    mode_warning = None
    if advertised is False and not rendering["server_template_bypassed"]:
        mode_warning = (
            f"/api/show does not advertise think={think_requested}. "
            f"The Qwen mode suffix {rendering['qwen_prompt_suffix']!r} is a soft request; "
            "it does not guarantee that the model will avoid reasoning or separate "
            "it into the thinking field."
        )
        print("WARNING: " + mode_warning, file=sys.stderr)
    # mkdir is also an atomic refusal if another process chose the same run-id.
    outdir.mkdir()
    request = {"model": model, "prompt": rendered_prompt,
               "stream": False, "think": think_requested, "keep_alive": 0,
               "options": options, **rendering_fields}
    metadata = {
        "schema_version": 1, "run_id": args.run_id, "status": "running",
        "started_at": utc_now(), "mode": args.mode, "seed": args.seed,
        "model": model, "model_digest": info.get("digest"), "model_info": info,
        "engine": engine, "config": config,
        "model_show": {
            "capabilities": shown.get("capabilities"),
            "thinking": thinking_info,
            "template_source": shown.get("template_source"),
            "template_sha256": hashlib.sha256(template.encode()).hexdigest(),
            "scope": (
                "Server template metadata; template bypassed by raw prompt"
                if rendering["server_template_bypassed"] else "Active server template metadata"
            ),
        },
        "prompt_rendering": rendering,
        "mode_control": {
            "requested_api_think": think_requested,
            "api_value_advertised": advertised,
            "api_value_advertised_scope": "Ollama server template; see server_template_bypassed",
            "server_template_bypassed": rendering["server_template_bypassed"],
            "qwen_prompt_suffix": rendering["qwen_prompt_suffix"],
            "warning": mode_warning,
            "note": rendering["control_note"],
        },
        "prompt_sha256": hashlib.sha256(prompt.encode()).hexdigest(),
        "rendered_prompt_sha256": hashlib.sha256(rendered_prompt.encode()).hexdigest(),
        "rendered_prompt_hash_scope": rendering["hash_scope"],
        "system_sha256": hashlib.sha256(SYSTEM_PROMPT.encode()).hexdigest(),
        "context_validation": {
            "num_ctx": num_ctx, "output_token_budget": budget,
            "prompt_allowance": prompt_allowance,
            "allowance_method": "UTF-8 input bytes plus 512 template tokens, minimum 1024",
        },
        "python_version": sys.version, "executed_candidate": False,
        "token_note": (
            "eval_count is Ollama's reported output-token count; full response/thinking "
            "is retained. An absent thinking field does not imply no reasoning."
        ),
    }
    save_json(outdir / "request.json", request)
    save_json(outdir / "metadata.json", metadata)
    started = time.monotonic()
    try:
        response = api("/api/generate", request, timeout=args.timeout)
        save_json(outdir / "response.json", response)
        metadata.update({
            "done": response.get("done"), "done_reason": response.get("done_reason"),
            "thinking_field_present": "thinking" in response,
            "thinking_field_characters": len(response.get("thinking") or ""),
            "usage": {k: v for k, v in response.items()
                      if k.endswith("_count") or k.endswith("_duration")},
        })
        if response.get("done") is not True:
            raise LabError("Generation did not report completion.")
        if response.get("done_reason") == "length":
            raise LabError("Generation hit its token limit; candidate.cpp was not created.")
        candidate = extract_cpp(response.get("response", ""))
        (outdir / "candidate.cpp").write_text(candidate, encoding="utf-8")
        metadata["candidate_sha256"] = hashlib.sha256(candidate.encode()).hexdigest()
        metadata["status"] = "generated"
    except Exception as exc:
        metadata["status"] = "failed"
        metadata["error"] = str(exc)
        if not (outdir / "response.json").exists():
            save_json(outdir / "response.json", {"error": str(exc)})
        raise LabError(f"{exc}\nArtifacts retained in {outdir}") from exc
    finally:
        metadata["finished_at"] = utc_now()
        metadata["wall_seconds"] = time.monotonic() - started
        save_json(outdir / "metadata.json", metadata)
    return {"run_directory": str(outdir), "candidate": str(outdir / "candidate.cpp"),
            "mode": args.mode, "usage": metadata["usage"],
            "wall_seconds": metadata["wall_seconds"], "executed_candidate": False}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    for command in ("start", "status", "stop"):
        commands.add_parser(command)
    pull = commands.add_parser("pull")
    pull.add_argument("model", nargs="?", help="Default: model.json model, or qwen3:4b-q4_K_M")
    gen = commands.add_parser("generate")
    gen.add_argument("--mode", choices=("cheap", "think"), required=True)
    gen.add_argument("--seed", type=int, default=0)
    gen.add_argument("--run-id", required=True)
    gen.add_argument("--timeout", type=float, default=1800,
                     help="HTTP timeout in seconds (default: 1800)")
    args = parser.parse_args()
    try:
        if args.command == "start":
            result = server_start()
        elif args.command == "status":
            result = server_status()
        elif args.command == "stop":
            result = server_stop()
        elif args.command == "pull":
            result = pull_model(model_name(load_config(), args.model))
        else:
            if args.timeout <= 0:
                raise LabError("--timeout must be positive.")
            result = generate(args)
        print(json.dumps(result, ensure_ascii=False, indent=2))
        return 0
    except (LabError, OSError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
