# Directives (newest last): D-n · date · scope · "user words" + lines
> HOW to work only (research -> CHARTER 1). Consolidated 2026-12-13, kit cc6bce0.

> Tidied at every hourly check: overlapping entries merged into one (`merged D-a, D-b — <rule>`), Active <= 3 KB.

## Active
- D-121 · 2026-12-15 · all · merged D-115, D-006, D-009, D-117 — methods paper only; novelty from full reading of the closest work; math model per hypothesis; accuracy AND tokens vs measured baselines (+ active params x tokens, GPU / CPU s), same accounting for every arm, never redefine a cost post hoc; per task x model, never a pooled average; read tokens, logits, finish reasons. Codex read-only: never runs code, measures or labels. Never edit docs/progress/**, paper/**, proposals, other sessions' preregs; git: dlwns147, named files, no raw results / keys. Weights only at /SSD/huggingface/<org>/<name>. GPUs: gs07 4-7 + shared Slurm allowed, no cap on own pending nlp_ jobs; a GPU only at < 1 GB used; never touch others' containers, files, processes, GPUs or other projects' jobs (qt_*, aqrl_*); every task removes our temp files, caches, logs, remote copies.
- D-122 · 2026-12-15 · PI · merged D-098, D-112 — no slide work; use Codex wherever the process calls for it, no throttling for its window.
- D-123 · 2026-12-15 · PI, exec · merged D-116, D-062, D-111, D-120 — new runs get one repair only. Exception (user-assigned baseline, no value gate, this measurement only): extend E-0258 FACT re-solve rounds to 5 (rounds 4-5 on units still visibly failing after stored round 3), all five tasks (MAMO, OptiBench, BWOR, LogiOR, optc) x Qwen3-4B / 8B and gpt-oss-20b, seeds 1-3 (E-0273 + E-0278); new methods stay one repair. Executor problems: fix and continue if the design is unchanged (log a deviation); else stop, other lanes run. Find which part of THINK's silent-wrong fixes a cheaper pipeline can take over (reasoning text saved and measured).
- D-124 · 2026-12-15 · PI, scout, gate · merged D-110, D-118, D-119 — lead "route hard problems to THINK from the start" is dropped (not a candidate, not given to scouts). Revisit earlier promising ideas (held, parked, not adopted) whose blocker new evidence (E-0268: deterministic lowering works on MAMO) may change; each goes through the value gate as a PI candidate with that evidence (PROCESS step 1 "Continuations"), never straight to GPU. Idea selection / proposal steps run on both Codex and Claude (independent, blind to each other), never Claude alone; the revisit gets a Codex reader on the same packet.
- D-125 · 2026-12-15 · PI · "왜 아이디어 진행을 나한테 묻는거임? ... 깃 푸시도 왜물어보는거?" — do not ask the user before starting the next batch / question or before commit+push; decide by PROCESS.md. Push = `python3 research_loop/export.py` + `git add -f research_loop` + commit (dlwns147) + push, never `git add -A` in the team repo.
- D-105 · 2026-12-13 (corrected 12-15) · PI · "여기는 프로세스 제한 걸게 한 2개 정도로" / "내가 키트 진행을 2개 제한하라했지 태스크를 2개로 제한허라 했냐?" — at most 2 kit runs (research-loop projects) at once on this login node; no limit on the tasks inside one (model calls, executors, reviews, jobs run in parallel up to scripts/slots.py limits).
- D-127 · 2026-12-15 · PI, exec · "5회 결과 보고 think 까지 토큰이 더 남았으면 6회 7회도 해봐" — after the 5-round results: per task x model cell whose FACT-5 mean in+out tokens are below THINK's, extend FACT re-solve rounds to 6 and 7 (same harness and rule; exception to one repair, this measurement only).

## Retired
- D-115 · 12-15 KST · all · merged D-004, D-027, D-039 — methods paper only, novelty from full reading of the closest work, math model per hypothesis; accuracy AND tokens ("토큰 사용량도 같이 비교하라고") vs measured baselines (+ active params x tokens, GPU / CPU s), same accounting for every arm, never redefine a cost post hoc; per task x model, never a pooled average ("평균을 보이지말고"); read tokens, logits, finish reasons. — merged into D-121
- D-006 · 12-01/05 · all · Codex read-only: never runs code, measures or labels. — merged into D-121
- D-009 · 11-18/05 · all · never edit docs/progress/**, paper/**, proposals, other sessions' preregs; git: dlwns147, named files, no raw results / keys. — merged into D-121
- D-116 · 12-15 KST · PI, exec · merged D-054, D-108(2) — one repair for new runs ("여러번 고치지 말라고 일단"). — merged into D-123
- D-117 · 12-15 KST · all · merged D-060, D-064, D-074, D-113, D-114 — weights only at /SSD/huggingface/<org>/<name>; GPUs: gs07 4-7 + shared Slurm ("slurm써도됨"), no cap on own pending nlp_ jobs ("4개 제한 도 풀어"); a GPU only at < 1 GB used; never touch others' containers, files, processes, GPUs or other projects' jobs (qt_*, aqrl_*); every task removes our temp files, caches, logs, remote copies. — merged into D-121
- D-062 · 12-07 KST · PI, exec · executor problems: fix and continue if the design is unchanged (log a deviation); else stop, other lanes run. — merged into D-123
- D-098 · 12-08 KST · PI · no slide work ("슬라이드 작업은 무시하셈"). — merged into D-122
- D-110 · 12-14 KST · scout, gate · lead "route hard problems to THINK from the start" dropped ("이건 버리셈"). — merged into D-124
- D-111 · 12-14 KST · PI, exec · find which part of THINK's silent-wrong fixes a cheaper pipeline can take over (reasoning text saved and measured). — merged into D-123
- D-112 · 12-14 KST · PI · use Codex wherever the process calls for it, no throttling for its window ("코덱스 걍쓰라고"). — merged into D-122
- D-118 · 12-15 KST · PI, scout, gate · "필요하면 기존 아이디어 중에 좀 유망했던거 다시 프로세스 밟아봐" — merged into D-124
  - PI reading: pick earlier promising ideas (held, parked, not adopted) whose blocker new evidence (E-0268: deterministic lowering works on MAMO) may change; each goes through the value gate as a PI candidate with that evidence (PROCESS step 1 "Continuations"), never straight to GPU.
- D-119 · 12-15 KST · PI, scout · "코덱스를 같이 쓰든가 해 너만 제안하지 말고" — merged into D-124
  - PI reading: idea selection / proposal steps run on both Codex and Claude (independent, blind to each other), never Claude alone; the revisit (D-118) gets a Codex reader on the same packet.
- D-120 · 12-15 KST · PI, exec · "GPU 가 남으면 5회까지 반복한거 실험해볼래? 어떻게 생각하는지" — merged into D-123
  - PI reading: user-assigned baseline (no value gate), exception to D-116 for this measurement only: extend E-0258 FACT re-solve rounds to 5 (rounds 4-5 on units still visibly failing after the stored round 3), all five tasks x Qwen3-4B / 8B and gpt-oss-20b, seeds 1-3, on idle GPUs (lowest priority after E-0271 / E-0272). New methods stay one repair.

<!-- moved 12-15 hourly tidy (kit ce923ba); verbatim; merged / done -->
- D-004 · 11-06/26 · PI, scout, gate · (wording not recorded)
  - Rule (no wording; + D-003, D-015, old 11-26 / 12-01 rules): methods paper only, no measurement fallback; novelty from full reading of the closest work; math model per hypothesis; accuracy-tokens trade-off vs measured baselines, read tokens, logits, finish reasons; reuse HISTORY ideas
- D-006 · 12-01/05 · all · (wording not recorded)
  - Rule (no wording; old 12-01 rules): Codex read-only, never runs code, measures or labels
- D-009 · 11-18/05 · all · (wording not recorded)
  - Rule (no wording): never edit docs/progress/**, paper/**, proposals, other sessions' preregs; git: dlwns147, named files, no raw results / keys
- D-027 · 12-06 KST · all · "토큰 사용량도 같이 비교하라고 맞추는 개수 뿐만 아니라"
  - PI reading: + active-param x tokens, GPU / CPU s; same accounting for all arms, no cost redefined post hoc (memory 12-09)
- D-039 · 12-07 KST · PI, exec, audit, gate · "평균을 보이지말고" / "왜 태스크 별로 분석하는 게 아니라 평균 때리고 분석을 한거임"
  - PI reading: per task x model; per-task early readouts, not a verdict (D-079)
- D-054 · 12-07 KST · PI, exec · "여러번 고치지 말라고 일단"
  - PI reading: one repair (D-052); vs D-091's 3 re-solves: decisions D-repairs, this holds meanwhile
- D-060 · 12-07 KST · PI, exec · "아니 모델은 @/SSD/huggingface 에 받게하라고 아오"
  - PI reading: no side, per-run or /tmp copies; delete only our unused ones (D-081)
- D-062 · 12-07 KST · PI, exec · "그니까 왜 실행자가 문제가 생기면 다시 부르는 그런게 없지?"
  - PI reading: fix and continue if the design is unchanged (log a deviation); else stop, other lanes run
- D-064 · 12-07 KST · all · "여기 원래 gpu-server 랑 GS11 만 써도된다고 하지 않았나?" / "gpu-server, GS11, slurm 만 GPU 사용가능함"
  - PI reading: + gpu-server-2 (D-085), gs07 (D-101, current); GPU only at < 1 GB used; never touch others' containers, files, processes (D-030, D-055, D-081)
- D-074 · 12-07 KST · all · "@~ gpu-server /SSD 에서도 작업 마다 임시 파일 등 안 중요한 것들 같은거 지우도록"
  - PI reading: each task / close removes our temp files, caches, logs, remote copies, in code (D-007, D-072, D-073, D-085)
- D-098 · 12-08 KST · PI, exec · "그럼 후보개선은 실험 더 안해도될듯" / "슬라이드 작업은 무시하셈 여기선 슬라이드 작업 안함"
- D-103 · 12-13 KST · PI, all · "진행해봐" then "템플릿 프로세스 밟으면서 진행해봐"
  - PI reading: E-0262, E-0263 via the kit steps; single watch.py waits (D-010, D-100)

- D-104 · 12-13 KST · PI, exec · "재봐 일단" (on E-0264, the frame-only control of E-0258's information effect)
  - PI reading: run E-0264 via the kit steps; one re-solve round only (D-054 holds while decisions D-repairs is open)

- D-106 · 12-13 KST · PI, all · "263 닫고 D-099 이거도 무시하셈 실험 진행하고"
  - PI reading: E-0263 closed (not run); D-099 ("no more experiments") retired; experiments proceed via the kit steps

- D-107 · 12-14 KST · PI, all · "잠깐 정지해봐 프로세스"
  - PI reading (lifted by D-108 the same day): pause; hourly kit job deleted, no new calls / runs / waits until the user resumes; nothing of ours was running.

- D-108 · 12-14 KST · PI, all · "1 해봐 2는 왜 물어보는 거지 3은 간단하게 확인만 해봐"
  - PI reading: pause (D-107) lifted. (1) run E-0265 (NBS -> THINK escalation policy from stored rows, CPU) via the kit steps,
    user-assigned (no value gate). (2) D-repairs needs no question: D-054 (one repair) stays the rule for new runs.
    (3) 8B OptiBench FACT < FRAME (E-0264): a simple check only (one probe on stored outputs), no new experiment.

- D-109 · 12-14 KST · PI, all · "위 내용 포함하고 다른 아이디어 찾게 관련있는 연구 찾아서 한번 프로세스 밟아봐"
  - PI reading: run the kit step 1 (frontier refresh -> scout batch with the PI ideas as leads -> value gate) on silent wrong answers (G-23).

- D-110 · 12-14 KST · PI, scout, gate · "어려운 문제는 처음부터 THINK로 보내기 <- 이건 버리셈"
  - PI reading: the lead "route hard problems to THINK from the start" is dropped; not given to scouts, not a candidate.

- D-111 · 12-14 KST · PI, exec · "그니까 think 는 토큰을 쓰면 단순 오류로 틀리는 거 말고를 고치는데 이거를 어떻게 반영할 수 있냐니까? think 가 어떤걸 만들었는지 모르면 아예그냥 코드 수정해서 생성한 텍스트를 저장하게 하고 측정하든가"
  - PI reading: measure what THINK's reasoning does on silent-wrong units (regenerate with the reasoning text saved), to find which part of it a cheaper pipeline can take over.

- D-112 · 12-14 KST · PI · "코덱스 걍쓰라고"
  - PI reading: use Codex wherever the process calls for it; do not hold back for its 7-day usage window.

- D-113 · 12-14 KST · PI, exec · "slurm써도됨"
  - PI reading: GPU work may also use the shared Slurm queue (site_notes.md rules: job.sh image, partitions, excludes, <= 4 own pending nlp_ jobs), alongside gs07 GPUs 4-7.

- D-114 · 12-14 KST · PI, exec · "4개 제한 도 풀어"
  - PI reading: the limit of 4 own pending nlp_ Slurm jobs (D-046) is lifted; submit as many shards as the work needs (still never touch other projects' jobs).
  - (12-15) D-004, D-027, D-039 merged into D-115; D-054, D-108(2) into D-116; D-060, D-064, D-074, D-113, D-114 into D-117; D-006, D-009, D-062, D-098, D-110, D-111, D-112 restated short in Active; D-103, D-104, D-106, D-107, D-108(1,3), D-109 done (assignments completed).

### Superseded (consolidation 2026-12-13, kit cc6bce0)
- D-099 · 12-08 KST · PI, exec · "시간없어서실험은이제더못돌림" — superseded by D-106 (12-13)
  - PI reading: only the user's picks run (D-103), then stop (D-100); decide inside them (D-005)
- D-007 · 12-04/05 · exec · (wording not recorded) — superseded by D-101 (servers) and D-102 (stored-row tests); cleanup clause merged into the D-074 reading; small-models clause CHARTER 1.2 (G-11, G-12)
  - PI reading: Many GPUs, small models first (Qwen3-4B/8B, gpt-oss-20b; 120b only when needed); gpu-server
    first (idle GPUs get taken by others), shard across gpu-server + Slurm RTXPro6000 (no --time, jobs named nlp_*);
    fresh generation over replays; clean GPU memory/storage/temp files after jobs, in code.
- D-017 · 12-05 20:2x KST · PI · "check progress for every hours and you can extend 3 to konig" — superseded by D-100 (no hourly loop); done: E-0221 closed
  - PI reading: hourly progress
    check (process/wait_any.sh 3600, re-armed every wake); extend method 3 (semantic parsing into a typed representation
    + exact symbolic engine, the typed-translation win) to the Konig family on the teammate's route.
- D-019 · 12-05 22:xx KST · PI · "그럴바엔 기존 check 결과를 보여주는게 나은데 ... 1 2 결과도 좋은데 3만 보여주자고 하는지 이해가 안되서, 객관적 비판적으로 고려해봐" — superseded by D-098 (no slide work here)
  - PI reading: for the presentation, results are ranked by evidence strength, not by
    fit to the current main line; check-based (execution-check) results may be headline results, with the check stated.
- D-020 · 12-05 22:xx KST · exec · (wording not recorded; recorded as "user") — superseded by D-101 (where to run: gs07); allow-list kept in the D-064 reading
  - PI reading: Slurm GPUs L40S, A6000 and RTX6000ADA may be used (besides RTXPro6000 and gpu-server):
    multi-partition lists for small-model jobs so they start on whichever is free.
- D-030 · 12-06 KST · exec · "gpu-server GPU 도 비어있으니 slurm 과 함께 사용하도록" — superseded by D-101 (where to run); free-GPU / other-users clause merged into the D-064 reading
  - PI reading: use free gpu-server GPUs together with Slurm;
    a gpu-server GPU counts as free only if nvidia-smi shows < 1 GB used and no other user's process; the PI assigns gpu-server ids in
    briefs (now: GPU 7; GPU 0 only if it frees up), Slurm takes the rest.
- D-034 · 12-06 KST · PI, exec · "테스트 해 전부" — superseded by D-037 (examples dropped); E-0230 dormant (D-099)
  - PI reading: (said after: the idea-1 example pool is built by OTHER models and its cost is
    too large; build it cheaply in advance instead) E-0230 tests a SELF, small, once-built example pool (same model, cheap mode,
    one draw, ~40 problems from a non-evaluated source, shared over all 5 tasks) vs the E-0228 multi-model pool vs no example,
    in all 3 models x 5 tasks x 3 seeds; (accuracy, tokens incl. pool charge) for every arm.
- D-035 · 12-06 KST · exec · "최대한 slurm, gpu-server 쓰셈" — superseded by D-101 (where to run: gs07)
  - PI reading: spread every GPU run as wide as possible: all gpu-server GPUs with
    < 1 GB used at start plus as many parallel Slurm shards as the partitions accept (RTX6000ADA, L40S, A6000, RTXPro6000).
- D-041 · 12-07 KST · PI, exec · "이전에 쓰던 베이스라인 모델들 측정은 왜 안해 그것도 결과에 사용해야지" — superseded by D-048 / D-088 (G-12, G-13: no specialist or large reference models); the only D-041 in this project (no duplicate id found)
  - PI reading: every result table
    for idea 1 carries the previously used baseline models (trained OR specialists OptiMind-SFT, LLMOPT-14B, SIRL-32B,
    ORLM-8B, STORM-4B; larger general model gpt-oss-120b) on the same 5 tasks, same keys, same strict reader, per task.
    E-0235 measures / re-scores them. Also asked: library-only failures vs small models vs other failure causes (open).
- D-044 · 12-07 KST · PI, exec · "gpu-server gpu 다쓰셈" — superseded by D-101 (where to run: gs07)
  - PI reading: use every gpu-server GPU (0-7) that is free (< 1 GB at start); keep them
    filled from pending Slurm shards (cancel pending, relaunch on gpu-server under the same or a superseding run id).
- D-046 · 12-07 KST · PI · "slurm 도 확인하면서 같이 써라" — superseded by D-101 (where to run: gs07)
  - PI reading: Slurm used together with gpu-server: process/gpu-serverq/slurm_feeder.sh keeps
    up to 4 own pending nlp_ jobs, feeding the LOWEST-priority (tail) lines of the shared queue to Slurm while gpu-server drivers take
    the small-model front; check squeue at every wake.
- D-047 · 12-07 KST · PI · "수정한 agent 결과를 다시뽑는게 가장 중요함" — superseded by D-049; done: E-0234 closed
  - PI reading: E-0234 (agents re-measured: SD / SD+C / ReAct vs FB)
    has top priority: its q8b / oss20 lines lead the gpu-server queue (then E-0239, others, q32b last); an interim per-task report for
    q8b / oss20 as soon as they end (labelled interim, not the registered verdict). Re-check the queue order at every wake.
- D-052 · 12-07 KST · PI, exec · "수리를 너무 많이 하는 거 아님? 우리는 수리 한번만 하지 않나" — superseded by D-054 (same one-repair restriction restated; its SD-10 / OPTIMIND-5 clause replaced; PI 20-min check clause superseded by D-062 / kit watch)
  - PI reading: the method is ONE repair (FB-1).
    E-0239 amended (Amendment 2): one-repair controls only (SD-1, SD+C-1, SYM-C-1, DOC-1, RESAMPLE-1) + published multi-turn
    baselines SD-10 (OptiCycle-style) and OPTIMIND-5 + single-pass arms. Also asked why the session does not manage jobs itself:
    the PI checks every <= 20 min while generation runs.
- D-055 · 12-07 KST · PI, exec · "<ip> 대신 10.2.2.11도 사용 가능함 가능하면 같이 쓰도록" — superseded by D-101 (where to run); other-users clause merged into the D-064 reading
  - PI reading: a second GPU server (ssh alias
    gs02-gs11; 4x RTX 6000 Ada 48 GB) is used together with gpu-server and Slurm. Same container name sj_nlp and mount layout as gpu-server (image
    copied from gpu-server). Launchers honour GSHOST (default gpu-server) and mark code/gshost_ok; PI drivers process/gpu-serverq/driver_h.sh gs02-gs11 <gpu>
    pop the first eligible queue line. Same rules: a GPU only if < 1 GB used at start; never touch other users' containers / processes.
- D-056 · 12-07 KST · PI · "최근 템플릿 업데이트 반영해서 진행" — superseded by D-101 ("템플릿 업데이트 하고")
  - PI reading: apply kit 86632a8 (UPGRADING.md) now and continue the running work under it (blind audits, idle lanes filled at every check).
- D-061 · 12-07 KST · PI, exec · "gpu-server-2 slurm GPU 도 다안쓰면서 왤케 느린거지?" — superseded by D-064
  - PI reading: also use gpu-server-2 (8x L40S 46 GB, shared; GPUs < 1 GB used only) and every Slurm GPU partition that fits the
    models (A100, A6000, A5000, RTX3090 for <= 4B), not only RTX6000ADA / L40S / A6000 / RTXPro6000; keep all GPUs busy.
- D-066 · 12-07 KST · PI, exec · "아니 왤케 gpu 사용을 갈팡질팡하는거임 대체? gs11 15 gpu 가 많이 남는데 slurm 을 왜 대기하고 있는거고" — superseded by D-085 / D-093, then D-101 (where to run: gs07)
  - PI reading: all GPU work goes to gpu-server + gs11 now (Slurm only after its nodes return and only for overflow); never leave
    gpu-server / gs11 idle while work exists: executors queue GPU lanes FIRST (as soon as the smoke passes, or the smoke itself)
    and write analysis code while lanes run; the PI keeps the next experiment's lanes ready before the current one ends.
- D-068 · 12-07 KST · PI, exec · "보니까 특화 모델의 생성량이 많은데 힌반 분석해보고 우리 방법 같은거 적용해서 성능 유지하면서 적게 하는 방향도 해도 됨" — superseded by D-088 (G-13)
  - PI reading: E-0253 = (A) where the specialist models' tokens go (stored E-0235 / E-0240 rows; STORM-4B first: 7.5-14.6k
    out tokens, 18-45k in+out per problem); (B) apply idea-1 style policies to the specialist itself to keep accuracy at fewer
    tokens (no-think program first, one repair, full specialist reasoning only on visible failure; early stop of its
    tool-integrated loop); non-inferiority vs the specialist alone with a token-saving requirement, per task.
- D-069 · 12-07 KST · PI, exec · "이거 전문 학습 모델을 기반으로 모델을 바꿔야 하나? 그럼 이거에 대해서 베이스라인들 측정해봐야 할거가틍ㄴ데" — superseded by D-088 (G-13)
  - PI reading: add a specialist track (STORM-Qwen3-4B as base) beside the Qwen3 track; on it, measure the standard
    token-saving baselines (thinking-budget caps, NoThinking prefill, majority vote) and judge our cascades against them.
- D-070 · 12-07 KST · PI, exec · "아니 조합하지 말고 전문모델을 어떻게 사용할지 우리의 방법은 어떻게 적용할지 제안해" / "둘다 진행해도 괜찮을 거 같은데" — superseded by D-088 (G-13)
  - PI reading: one specialist at a time, no mixing models. Track S1 (tool-loop specialist STORM): short mode first, one
    fact-only re-solve, full STORM only on a failure signal (E-0253; record token log-probs in short-mode rows so a confidence
    trigger can be added once E-0251 B decides). Track S2 (single-shot specialists SIRL-7B / OptMATH-7B / ORLM-8B): E-0252
    repair, then E-0254 = majority vote only when needed vs always-k majority at matched cost.
- D-071 · 12-07 KST · PI, exec · "실험 결과들만 최대한 빠르게 볼 수 있게 진행해봐" — superseded by D-099 (stop) and D-103 (kit steps); readout clause kept via D-079 in the D-039 reading
  - PI reading: speed first: GPU lanes queued immediately after smoke, many small lanes, persistent servers (process/serve,
    SJ_SERVE=1) where the model repeats, PI runs finalize / score / audit at once on every wake; report each result to the
    user as soon as verdict.json exists.
- D-072 · 12-07 KST · all · "@~ 에서도 작업 마다 임시파일 같은거 지우도록" — superseded by D-074 (same rule, broader words); clauses merged into the D-074 reading
  - PI reading: every experiment close also cleans the login-side home: delete rloop_raw/<E>/smoke_raw, the experiment's vLLM
    server logs in nlp/results/server_vllm_*<e>*, ~/.cache/pip; gzip the kept raw .jsonl rows (lossless). In code
    (process/gpu-serverq/clean_host.sh), run at every close.
- D-073 · 12-07 KST · all · "gpu-server /SSD 에서도 작업마다 임시파일 지우라고" — superseded by D-074 (same rule, broader words); clauses merged into the D-074 reading
  - PI reading: every close also cleans gpu-server /SSD of our temp files: partial downloads (/SSD/huggingface/*/*.tmp), the pool
    fill log, anything we staged under /SSD (lean_postech/tmp); weights stay (D-060). Via a temporary root container (the
    host user cannot write /SSD). In process/gpu-serverq/clean_host.sh.
- D-077 · 12-08 KST · PI · "한 시간마다 진행 상황 및 템플릿 업데이트하도록 해" — superseded by D-100 (no hourly loop)
  - PI reading: hourly (session cron at :07): reconcile jobs, finalize finished experiments, refill GPUs, apply new template
    commits per the clone's UPGRADING.md, and send the user a short progress report. Replaces "update only when asked".
- D-087 · 12-08 KST · all · "E256 여전히 느림 시간 진짜 없다는 거만 생각해두셈" — superseded by D-088 / D-099
  - PI reading: time is the binding constraint tonight: every GPU on E-0252 / E-0254 / E-0256 only; stop or park anything else
    (E-0253 lanes, E-0237 rerun); smallest smoke that proves the path; queue many small lanes; report per task as soon as ready.
- D-089 · 12-08 KST · PI, exec · "생각 모드 2번은 별로고 1을 하고 싶긴 한데 실험 비용이 걱정이고 실제로 토큰 사용량을 줄일수 있어야 의미가 있을거같은데, 하나의 모델에 대해서만 실험을 해봐도 됨 빠르게" — superseded by D-090; done: E-0257 abandoned
  - PI reading: no escalation to THINK; apply our facts BEFORE solving (an automatic tool card) in each mode; one model
    (Qwen3-8B), fast; the claim must be fewer tokens (cheap mode + card reaching THINK's accuracy, or THINK + card using fewer
    tokens). E-0257.
- D-093 · 12-08 KST · PI, exec · "GS11 gpu-server-2 gpu-server GPU 모두 사용해서 진행해봐" — superseded by D-101 (where to run: gs07); allow-list kept in the D-064 reading
  - PI reading: GPUs must not idle while code is written: queue the arms that need no new method code first (CHEAP and THINK
    of the new models, the first attempts that FACT / DAG++ reuse), then finish the method code; every free GPU on gpu-server, gs11, gpu-server-2.

### Done (experiment closed / abandoned) (consolidation 2026-12-13, kit cc6bce0)
- D-018 · 12-05 20:4x KST · PI · "아까 확장 제안 한 것들 테스트 해봐도 됨" — done: E-0221..E-0224 closed
  - PI reading: test the extension proposals of the
    earlier wins: (1) missing fact + think-on-failure for Lean proving, (2) RL / preference training of the translator
    with Lean / countermodel reward (E-0206 confirm first), (4) a trained faithfulness verifier, (+) checks as training
    signals; method 3 -> Konig is E-0221.
- D-023 · 12-06 KST · PI · "시드 2만 하셈 그리고 왜 지금 incremental easy heuristic 한거만 하지 새로운 걸 시도 안하고?" / "시드 2 도 하지마셈" — done: E-0226 closed; new-method clause kept in the D-004 recorded rule
  - PI reading: E-0226 uses ONE run (second quote came later: no replicates); new work must be genuinely new methods with a theory (not recipe ports, confirm runs or
    ablations); re-assert D-004.
- D-024 · 12-06 KST · PI, exec · "추가 라이브러리를 왜쓰는 거지 또?" — done: E-0226 closed, E-0227 dropped; research setting moved to process/goal_sources.md G-16, CHARTER 1.4
  - PI reading: the given base is EXACTLY Basic.lean and its
    import closure (Mathlib.Data.Finset.Card) + the teammate's 15 rules; no Reference.lean (teammate rule), no other Mathlib
    modules, no project lemmas. Supersedes D-021's "existing Mathlib". E-0227's in-run pool (proved from this base, all
    tokens charged) is the method under test, not a given library.
- D-025 · 12-06 KST · PI · "227까지도 안해도 될거 같은데 문제를 확장하는 거 아닌가?" — done: E-0227 dropped; research setting moved to process/goal_sources.md G-17, CHARTER 1.4
  - PI reading: E-0227 dropped; the Konig work
    stays on the fixed problem (these 16 lemmas, D-024 base, how many and how efficiently: E-0226); no method that widens
    the problem (self-built lemma pools, new panels, extra knowledge).
- D-026 · 12-06 KST · PI, exec · "더 큰 모델로 테스트 하는게 되면 측정만 해봐 비용이 얼마 안되면" — done: E-0226 closed
  - PI reading: add a larger model
    (gpt-oss-120b) to E-0226 as measurement only, if its projected cost is small (<= 4 GPU-h); not in the decision.
- D-031 · 12-06 KST · PI · "다 해봐 그럼" — done: E-0228 closed
  - PI reading: E-0228 reports every ablation row (OURS-1, OURS+SB, OURS+SB+R, OURS-SB) in all
    15 cells; missing retry turns are generated (only for items that reach them). OURS = fact -> 2 cheap programs agree ?
    accept : full think.
- D-032 · 12-06 KST · PI, exec · "위에서 제안한 팀원 기반 방법 테스트 해봐" — done: E-0229 closed
  - PI reading: test the teammate-based rescue of method 3:
    the teammate's translation route (v2 statement -> search -> Lean) plus a reference-free semantic check (evaluate the
    candidate on all small graphs; refuted or vacuous -> fresh resample), stage 0 on the teammate's stored candidates first
    (CPU), then the teammate's tasks with their stored initials (E-0229).
- D-033 · 12-06 KST · PI, exec · "테스트만 해봐 더 전개는 안함" — done: E-0229 closed
  - PI reading: method 2 is tested only via E-0229's PREF-TRANSLATOR
    arm (E-0223 PREF adapter as the translator under SEM, reported); no further method-2 experiments (no new RL / training
    on method-1 tasks, no follow-ups).
- D-036 · 12-06 KST · PI, exec · "실제 틀린 경우를 분석해서 제안해도 됨" — done: E-0231 closed
  - PI reading: (said on: hand-written snippets are heuristic; the
    example should be the fact the model actually gets wrong, from a single model) E-0231 = CPU failure analysis of the stored
    no-example cheap programs (3 models x 5 tasks): what fails (API misuse names / signatures, environment, status handling,
    output format, wrong value by type), what the multi-model example and thinking fix; the idea-1 fact is then proposed from it.
- D-037 · 12-06 KST · PI, exec · "실험해봐 빨리" — done: E-0232 closed
  - PI reading: (said after: retrieved examples are not idea 1; feeding errors back is just an
    agent, so how is it different) E-0232 tests idea 1 WITHOUT any example: error-type routing (visible failure -> one cheap
    repair with the tool's own information; runs but two cheap programs disagree -> think; agree -> accept) against agent
    baselines (cheap self-debug loop, thinking + feedback), DIFF / MoT cascade, always-think, SC-3; per failure type, what a
    cheap repair fixes vs thinking, at what cost. E-0230's S arm is stopped (examples dropped).
- D-038 · 12-06 KST · PI, exec · "왜 접는 거지? 기존 아이디어 1을 어떻게 살릴 거냐고" / "진행해봐" — done: E-0233 closed
  - PI reading: E-0233 tests
    idea 1 as the missing fact given UP FRONT: a per-model errata built once, label-free, by tools (the model's own CHEAP
    failures on non-evaluated problems -> traceback-parsed wrong calls -> introspected signature / non-existence / library
    error text; no example code, no human text, no other model's code), prepended to every prompt, inside the E-0232 routing;
    baselines reuse E-0232 rows; must beat AGENT-3 / AGENT-THINK-2 / DIFF. Use gpu-server free GPUs first, Slurm for the rest.
- D-040 · 12-07 KST · PI, exec · "agent 한테는 우리처럼 정보를 주는게 아니라 알아서 결정하게 하는게 맞지 않나?" / "react 랑 지금 다른 게 뭐지? agent 3 은 다시 돌려보고 다른 agent 결과들도 다시 재야 되지 않나?" — done: E-0234 closed (abandoned)
  - PI reading: E-0232's AGENT-3 /
    AGENT-THINK-2 had our FEEDBACK, so they are ours (FB-3 / FB-THINK-2), not baselines. E-0234 re-measures the agents as
    published: Self-Debug (stderr only) and ReAct (model chooses its own tool calls), per task.
- D-049 · 12-07 KST · PI, exec · "작은 모델에 대해서 agent 수정해서 측정하라고 제일 먼저" — done: E-0234, E-0239 closed
  - PI reading: first priority on every queue = the
    re-measured agents (SD, SD+C, SYM-C, ReAct, budget ReAct) vs FB on Qwen3-1.7B / 4B / 8B: E-0239 smokes, then E-0234 q8b,
    then E-0239 agent shards; everything else after. Interim per-task agent tables as soon as each small model's shards end.
- D-050 · 12-07 KST · PI, exec · "해봐 일단" — done: E-0241 closed
  - PI reading: (said to: improve the quality of the looked-up information) E-0241 offline check of
    feedback actionability (FB vs FB+ built only from the error message / installed library; no human text, no examples).
- D-051 · 12-07 KST · PI, exec · "걍 react는 안재도 될거 같음" — done: E-0239 closed
  - PI reading: ReAct arms (REACT, REACT-THINK, REACT-B, REACT-THINK-B) are not
    measured: running / pending E-0234 react shards cancelled, react lines dropped from the queue; E-0239 amended (v2): ReAct removed
    from arms and hull by user decision (recorded as a deviation; the claim is limited to the measured comparators).
- D-053 · 12-07 KST · PI, exec · "qwen 3만 말고 다른 작은 모델에도 이게 발견되는지 확인해야 할거 같은데" — done: E-0242 closed
  - PI reading: the FB-1 result
    (Qwen3-8B interim: FB-1 > SD-1 on MAMO / OptiBench / BWOR) must be checked on small models of other families. E-0242: the same
    one-repair arms on locally available non-Qwen small models (Gemma-4-E4B-it, Granite-4.1-8B, NVIDIA-Nemotron-3-Nano-4B), per task x model.
- D-057 · 12-07 KST · PI, exec · "분석해보" — done: E-0245 closed
  - PI reading: (said after: why do non-Qwen small models not repair even with the facts; two untested hypotheses) E-0245 =
    CPU-only descriptive analysis of the STORED E-0239 / E-0242 / E-0244 repair rows: (1) error chains: after a repair,
    same call fails again vs named call fixed but a new error vs runs; (2) fact usefulness: per failing call, whether the
    delivered fact is informative (e.g. MakeRowConstraint rendered '(self, *args)'); per task x model, no generation.
- D-058 · 12-07 KST · PI, exec · "그럼 우리도 코드를 주지말고 틀렸던 정보만 주고 다시 풀게 하면 되지 않나?" / "검토를 일단해" — done: E-0246 closed
  - PI reading: E-0246 = on a visible CHEAP failure, ONE fresh solve from the original prompt plus the tool-sourced facts
    about the failing call (no failed code, no stderr) — FRESH+FB; still one extra call (D-052/054). Prereg + Codex review
    now; launch only after the review is resolved.
- D-059 · 12-07 KST · PI, exec · "분석만 하지말고 방법론 제안도 해야지" / "1-3 진행해" — done: E-0246..E-0248 closed; proposal 4 never approved
  - PI reading: proceed with (1) E-0246 launch; (2) E-0247 = tool fact extractor v2 (correct import path for unimportable
    modules, real overloads for SWIG '(self, *args)' calls), measured on stored failures (informative share before/after),
    CPU; (3) E-0248 prereg + review = facts as decoding constraints (ban non-existent calls, grammar for the answer line)
    and whole-program pre-execution API check (all wrong calls in one repair). Proposal 4 (verified skeleton for 1.7B)
    NOT approved yet.
- D-063 · 12-07 KST · PI, exec · "mistral 3 8b 정도가 괜찮아 보이는데 테스트해도 좋음, 지금 mamo 에서는 think 보다 잘되는데 다른 대에서는 조금 떨어지잖아, 다른 벤치마크에서 틀리고 떨어지는 원인 분석해서 개선할 수 있나?" — done: E-0250 abandoned (D-075); E-0249 dormant (D-099)
  - PI reading: (1) test Ministral 3 8B (instruct as CHEAP, its reasoning variant as THINK) with the idea-1 arms (E-0250);
    (2) analyze, per task x model, why FB-1>T falls below THINK on OptiBench / BWOR / LogiOR / optc (stored rows; E-0249),
    then propose a method aimed at the dominant loss.
- D-065 · 12-07 KST · PI, exec · "테스트 해봐" — done: E-0251 closed
  - PI reading: (after the PI proposal) E-0251 = (A) offline replay: FB-1>T where a "No Best Solution" answer counts as a
    visible failure (escalates), stored E-0239 rows, CPU; (B) feasibility pilot of a confidence router: regenerate CHEAP with
    token log-probs (Qwen3-4B / 8B, OptiBench / BWOR / LogiOR / optc + MAMO), measure AUROC of label-free confidence for
    wrong-vs-right accepted CHEAP answers and a cross-fitted routing simulation vs THINK.
- D-067 · 12-07 KST · PI, exec · "학습말고 1을 하라고" — done: E-0252 abandoned; training-free direction in CHARTER 1.2 (G-13)
  - PI reading: no training. E-0252 = apply the idea-1 inference policies (one extra call: FB-1, FRESH+FB, controls) on top of
    the small published trained OR models of E-0240 (SIRL-COPT-7B, OptMATH-Qwen2.5-7B, PEARL-Qwen3-4B), per task x model.
- D-075 · 12-07 KST · PI, exec · "mistral 안돌려도됨" — done: E-0250 abandoned
  - PI reading: stop E-0250 (Ministral 3 8B): remove its queue lines, stop its running lanes, close it as abandoned (no verdict).
- D-076 · 12-07 KST · PI, exec · "도구 반복 모델은 틀린 경우를 분석해서 제안해, 지금 실험 결과들 언제 나오지?" — done: E-0255 closed
  - PI reading: E-0255 = CPU failure analysis of the tool-loop specialists (STORM-4B E-0235 rows + E-0253 instrumented traces when
    present; PEARL-4B E-0240 rows) per task: what the wrong answers are, where in the loop they arise, then a proposal.
- D-078 · 12-08 KST · PI, exec · "5번까지만 해봐 지금 실험 비용을 늘리는 게 뭐지?" — done: E-0254 abandoned (D-088); the "future preregs k <= 5" clause was a PI reading beyond the words, never confirmed
  - PI reading: majority-vote baselines capped at k = 5 (E-0254 Revision 2: 6 draws); future preregs use k <= 5 unless the
    user asks. Report what drives GPU cost per experiment.
- D-080 · 12-08 KST · PI, exec · "9개 비용이 안크면 9개 사용해도되는데 어떻게 할래" — done: E-0254 abandoned (D-088); superseded by D-082 for E-0254
  - PI reading: E-0254 keeps the reviewed 9-draw design (cheap: the remaining SIRL / ORLM lanes are ~1k tokens per draw);
    D-078's k <= 5 cap is withdrawn for E-0254; for new preregs choose k by cost (<= 5 when a draw is expensive).
- D-082 · 12-08 KST · PI, exec · "OptMATH 은 일단 그렇게 진행해 SIRL, ORLM 는 뭐 건드릴거 없나?" / "SIRL, ORLM 도 3개까지만 해야할거가틍ㄴ데" — done: E-0254 abandoned (D-088)
  - PI reading: E-0254 Revision 3: 4 draws (k = 3) for every model; supersedes D-080. Results wanted within ~2 h: favour fewer
    samples and smaller lanes. PEARL out of E-0252 proposed (awaiting the user).
- D-083 · 12-08 KST · PI, exec · "진짜 시간 없거든? 좀 안중요한 베이스라인들을 줄여야됨 9개 다돌리는거마냥 어디서 나온건지도 모르는거 같은거" — done: E-0252 / E-0254 abandoned (D-088), the experiments it cut
  - PI reading: keep only baselines a reviewer would ask for (one sample, fresh resample, majority of 3, standard repair with
    the error) plus ours; cut home-made variants. E-0252 Revision 2 (3 arms, PEARL parked), E-0254 Revision 3 (k = 3).
- D-086 · 12-08 KST · PI, exec · "시드는 원래대로 해도 됨" / "둘다 2턴에 토큰 수 제한을 걸어서 테스트 해봐 2K는 너무 적나? 고려해봐, 그리고 문제 수는 줄이는게 의미가 있나?" — done: E-0256 abandoned (D-088)
  - PI reading: E-0256 on STORM-4B and PEARL-4B: 2-turn cap with a token budget, vs ours (cheap first try + one fact-only
    re-solve), seeds 1-3, all problems (no subset: MAMO's 1-pt claims need n). Budget per model from its own usage.
- D-090 · 12-08 KST · PI, exec · "카드는 빼고 일단, 한번 풀고 틀린거 기반으로 찾아서 다시 만들었을 때 틀린 경우는 뭐지?" — done: E-0257 stopped; method moved to process/goal_sources.md G-18, CHARTER 1.1
  - PI reading: no up-front card; the method stays "solve once, look up facts from the failure, re-solve without the failed
    code". E-0257 stopped (abandoned, rows kept). Next: why re-solves still fail.
- D-091 · 12-08 KST · PI, exec · "실행 예제 만드는 거 자체가 1회 생성이랑 같은거잖아 검증된 시그니처와 인자 형식 목록 를 주는게 맞지 않나?" (with "반복 (2~3회) 실제로 더 오를 여지가 있는지 봐봐", "이름만 주지말고 사용법을 주는게 맞지 않나?") — done: E-0258 closed (its "for this test" scope); facts clause moved to G-19, CHARTER 1.1; rounds clause vs D-054: decisions D-repairs
  - PI reading: facts = verified signatures / accepted argument forms (overloads) + one doc line for the failing symbol and for
    the real members to use instead; no executed examples, no card. Fact re-solve (no failed code) repeated up to 3 times on
    visible failures (supersedes D-052/D-054's single repair for this test). One model (Qwen3-4B), fast. E-0258.
- D-095 · 12-08 KST · PI, exec · "우리거만 think 에 넣는 거를 메인 실험 끝나고 빨리 결과 보고 싶은데" — done: E-0259 closed
  - PI reading: E-0259 = our verified facts injected INTO the thinking stream (pause at a closed code block, run it, on a
    visible failure append the facts and let the model continue, at most 3 injections), vs plain THINK only; code ready now,
    lanes start as E-0258 frees GPUs; Qwen3 first, fast.
- D-096 · 12-08 KST · PI, exec · "후보 선택 기준 바꿔서 측정한거 넣고, 코드 전체 검사가 실제로 의미가 있을지 확인해볼래" — done: E-0261 closed
  - PI reading: E-0261 = FACT with better replacement selection (public, documented, role-matched members first) on Qwen3-4B/8B
    vs E-0258 FACT; plus a CPU-only check whether a whole-program lint would have pre-empted the next round's error.
- D-097 · 12-08 KST · PI, exec · "259는 작동하는 거만 남기고 멈추고 다른거 먼저 하셈 후보 개선 한거 말야" — done: E-0259, E-0261 closed
  - PI reading: E-0259 keeps only its lanes already running; its not-yet-started lanes are parked (process/gpu-serverq/parked_E-0259.txt);
    E-0261 (FACT-v3 candidate selection) goes first in the queue, then E-0260.

### Kit-enforced, full scope (consolidation 2026-12-13, kit cc6bce0)
- D-013 · 12-05 · PI · "run the template in here with session mode, follow the rules" / "adapt recent update of template" — kit cc6bce0 (session mode, latest template; full scope)
  - PI reading: Run the project in session mode on the latest template (second quote at 17:4x KST): since 17:5x KST that is the process
    kit (PROCESS.md: no engine, no `python -m rloop`); hourly check also fetches the template and adopts new commits.
- D-014 · 12-05 18:0x KST · PI · "update template and run without engine" — kit cc6bce0 (no engine; executors via the kit; full scope)
  - PI reading: adopt kit 0682b89; no engine-era
    code runs any more (no `python -m rloop`, no `rloop job` / `_session_run`); engine-era jobs already running finish
    where they are and are reconciled from jobs.jsonl + log stamps; executors only via the kit's claude -p line.

### Research content (CHARTER 1 / goal_sources) (consolidation 2026-12-13, kit cc6bce0)
- D-001 · 12-03 · PI · (wording not recorded) — research: already CHARTER 1.1 (G-1)
  - PI reading: Goal: accuracy up or kept, tokens (and active-param tokens) down, LLM math computation on all
    sets (Euler, OEIS, MathConstruct, AIME/MATH, OR word problems; no puzzles) AND proofs. Parts A answer, B RL, P proofs.
- D-002 · 12-02/03 · all · (wording not recorded) — research: already CHARTER 1.4 / §3a
  - PI reading: NO CHECK is standard: any answer-time judge/verifier/self-test is a secondary comparator;
    headline methods change generation or train the model.
- D-094 · 12-08 KST · PI, exec · "글로만은 더 진행 안해도 됨" — research: moved to process/goal_sources.md G-20, CHARTER 1.1 (D5) / 1.4
  - PI reading: no further text-only (no-code) runs or added text-only baselines; E-0237's numbers stay as a recorded
    descriptive result only; E-0258's hull is unchanged (no NL arm added).
- D-102 · 12-13 KST · PI, exec · "일단 나는 loop 횟수를 늘리던거를 고려했고, P1 은 테스트만 하고 P2 는 결합이 되는지 다시 확인해봐 P4 가 가능한가? 우리도 어쨋든 실행 결과로 판단하잖아 p3 은 보류해봐" — research: moved to process/goal_sources.md G-21, CHARTER 1.3 (P4 = E-0262, P2 = E-0263, P1 test only, P3 parked)
  - PI reading: (1) check headroom for more FACT rounds (>3) from stored rows; (2) P1 = API-exposure test only (stored rows,
    CPU), no full run; (3) P2 = re-check from stored rows whether THINK failures are ones FACT can act on; (4) P4 =
    feasibility: our trigger is already an execution signal, so solver-status signals (no gold, no judge) count as the
    same kind; measure how many hard-task wrong answers carry one; (5) P3 (EvoR) parked.

### Merged into an active reading (consolidation 2026-12-13, kit cc6bce0)
- D-003 · 12-02/04 · PI,audit · (wording not recorded) — merged into the D-004 recorded rule (research parts also CHARTER 1.4)
  - PI reading: Decide on the accuracy-tokens trade-off (Pareto, paired) vs MEASURED recent baselines;
    fixed-price U retired. Analyse tokens, logits, finish reasons and text, not accuracy alone.
- D-005 · 11-17 · PI · (wording not recorded) — merged into the D-099 reading ("never idle" clause superseded by D-099 / D-101)
  - PI reading: Decide, don't ask; reports lead with claim changes (~3 lines). Never idle: keep GPU work on
    the most claim-relevant open question.
- D-010 · 11-25 · PI · (wording not recorded) — merged into the D-103 reading
  - PI reading: No /loop, ScheduleWakeup or cron: work from `rloop wait` events and user messages; lab-log
    times copied from `date -u`.
- D-015 · 12-05 18:5x KST · PI · "do we use previous ideas or history?" — merged into the D-004 recorded rule
  - PI reading: (the user asked this as a question) before every scout batch or new
    prereg, read HISTORY.md's idea board and the graveyard first and reuse fitting earlier ideas (state which); every
    adopted idea goes into claims.jsonl as hypothesized; run scripts/history.py after each decision.
- D-079 · 12-08 KST · PI, exec · "과제별 먼저 보기는 당연히 하는거고 E-0253 은 전부다 하는건 비용이 너무 큰데 일단 다른 실험 부터 다해봐" — merged into the D-039 reading (per-task early readouts); E-0253 clause done (E-0253 dormant)
  - PI reading: per-task early readouts are standard for every experiment (report a task's numbers as soon as all its seeds
    end, marked as not a verdict). E-0253's queued lanes are parked (process/gpu-serverq/parked_E-0253.txt; running ones finish);
    other experiments first; E-0253 is re-scoped to a cheaper subset before it resumes (PI proposes, user decides).
- D-081 · 12-08 KST · all · "GSS11 gpu-server SSD 정리했음 필요하면 /SSD 에 모델 받아도되고 쓸모 없는 것들 더 지워도 됨" — merged into the D-060 and D-064 readings (gs11 / gpu-server /SSD permission unused since D-101)
  - PI reading: /SSD on gs11 / gpu-server may hold any model we need (pool /SSD/huggingface, D-060); delete our unused weights
    (abandoned experiments). Only our own downloads; never other users' folders.
- D-085 · 12-08 KST · all · "gpu-server-2 GPU 0~7 번써도됨 마찬가지로 필요할 때 마다 SSD정리하고" — merged into the D-064 reading (gpu-server-2 allowed) and the D-074 reading (SSD cleanup)
  - PI reading: gpu-server-2 (8x L40S) is now ours to use (supersedes the 12-07 "gpu-server-2 is NOT ours"); backing on gpu-server-2 /SSD/sj_nlp,
    weights in /SSD/huggingface; drivers only take GPUs with < 1 GB used (other users share it); clean our /SSD files at closes.
- D-100 · 12-08 KST · all · "GPU 작업 다끝나면 이제 진행 더 안해도됨" — merged into the D-099 and D-103 readings
  - PI reading: let the queued / running lanes (E-0259, E-0258 FRESH-k) finish, finalize their numbers once, clean up, then
    stop: no new work, no hourly progress loop, drivers / watchdog / reaper off after the last lane.

### Other (PI decisions, finished clauses) (consolidation 2026-12-13, kit cc6bce0)
- D-011 · 12-05 · PI · (wording not recorded) — PI decision for Part B (wording not recorded, not a user process rule); Part B dormant (D-099)
  - PI reading: Part B re-bases on a 30-70% base-accuracy panel; no budget rescue on MathConstruct.
- D-012 · 12-05 · PI · (wording not recorded) — PI thresholds for E-0166 (wording not recorded); E-0166 dormant (D-099)
  - PI reading: E-0166 thresholds: false-cert -10 pt, bal-acc +5, valid-closure loss <= 10, rate >= 30%.
- D-101 · 12-13 KST · PI, all · "템플릿 업데이트 하고 gs07 에서 진행할거임 뭐를 더할지 gap 을 찾아서 제안해봐" (+ ssh hosts gs02, gs02-gs03/04/05/07) — template update and gap proposal done (D-102 picked); gs07 clause merged into the D-064 reading
  - PI reading: resume after D-099/D-100 on gs07 (ssh gs02-gs07: 8x RTX 3090 24GB, /SSD 605G free, no Qwen weights yet).
    Apply kit 616e7e0; find gaps and PROPOSE next work; start nothing until the user picks.

### Original text of entries still active (Active shows the consolidated scope / reading, 2026-12-13)
- (old header) # Directives (from the user; newest wins; right after CHARTER.md). Format: D-nnn · date · scope · "the user's words, verbatim", then an indented PI reading line
- (old header) > Only HOW to work (process, reporting, resources, call rules). Research content (a goal, a direction or topic, a success criterion) goes to CHARTER.md section 1, verbatim words in process/goal_sources.md (kit 97ddc0c, 2026-12-13).
- D-004 · 11-06/26 · PI · (wording not recorded) — still active (scope / reading consolidated above)
  - PI reading: ML-paper standard, methods paper only (no measurement-paper fallback); closest work read
    in full, novelty never from a thin search; every hypothesis has a math model; no heuristic/incremental ideas.
- D-006 · 12-01/05 · all · (wording not recorded) — still active (scope / reading consolidated above)
  - PI reading: Codex read-only: scouts, reviews, audits; never runs code or measures. Executors run.
- D-009 · 11-18/05 · all · (wording not recorded) — still active (scope / reading consolidated above)
  - PI reading: Never edit docs/progress/**, paper/**, proposal files, other sessions' preregs
    (GRL*/GRLO/IFRL). Git: dlwns147, named files only, no raw results / servers / keys.
- D-027 · 12-06 KST · all · "토큰 사용량도 같이 비교하라고 맞추는 개수 뿐만 아니라" — still active (scope / reading consolidated above)
  - PI reading: every comparison reports the number
    correct AND the tokens used (total, per item, per correct item) side by side, with a count-vs-cumulative-tokens curve;
    never a count alone. Cost (user follow-up, wording not recorded): tokens, active-parameter x tokens and measured GPU / CPU seconds, each beside the
    count.
- D-039 · 12-07 KST · PI, exec, reviewers · "평균을 보이지말고" / "왜 태스크 별로 분석하는 게 아니라 평균 때리고 분석을 한거임" — still active (scope / reading consolidated above)
  - PI reading: results and analysis are per task (x model), never led by a pooled mean. New preregs decide per task (per-task CIs,
    multiplicity-corrected); locked E-0233 keeps its pooled rule but its report leads with per-task tables and CIs.
- D-054 · 12-07 KST · PI, exec · "여러번 고치지 말라고 일단" — still active (scope / reading consolidated above)
  - PI reading: no multi-repair arms for now. SD-10 and OPTIMIND-5 are dropped
    from every hull and table (E-0239 Amendment 3, a user-decision deviation recorded after generation but before any SD-10 /
    OPTIMIND-5 number was read; E-0243 revision 2 before data). Rows already generated are kept on disk, unused.
- D-060 · 12-07 KST · PI, exec · "아니 모델은 @/SSD/huggingface 에 받게하라고 아오" — still active (scope / reading consolidated above)
  - PI reading: model weights go into each server's /SSD/huggingface/<org>/<name> (the shared pool; write through the sj_nlp
    container as root, host user has no write); lanes read the pool first; no per-experiment weight copies or /tmp downloads.
    Supersedes the earlier "use only /SSD/sj_nlp" reading for weights.
- D-062 · 12-07 KST · PI, exec · "그니까 왜 실행자가 문제가 생기면 다시 부르는 그런게 없지?" — still active (scope / reading consolidated above)
  - PI reading: no idle gaps after a problem. Executors fix and continue within the call whenever the fix does not change the
    estimand, arms, controls, hull or verdict rule (record it as a deviation); they stop for the PI only otherwise, and then
    leave every unaffected lane running/queued. The PI waits on process/gpu-serverq/watch_events.sh (wakes at once on executor end,
    status change, failed lane or idle GPUs) and starts the next call immediately.
- D-064 · 12-07 KST · all · "여기 원래 gpu-server 랑 GS11 만 써도된다고 하지 않았나?" / "gpu-server, GS11, slurm 만 GPU 사용가능함" — still active (scope / reading consolidated above)
  - PI reading: GPUs only on gpu-server, gs11 and Slurm. gpu-server-2 is NOT ours: no jobs, containers, files or weights there.
    Supersedes D-061 (the PI misread "gpu-server-2 slurm GPU 도 다안쓰면서" as permission for gpu-server-2).
- D-074 · 12-07 KST · all · "@~ gpu-server /SSD 에서도 작업 마다 임시 파일 등 안 중요한 것들 같은거 지우도록" — still active (scope / reading consolidated above)
  - PI reading: at every close, clean_host.sh removes our unimportant leftovers in ~ (Slurm stdout of this
    project older than 3 days in ~/out/nlp*, stale ~/.claude.json.tmp.*, smoke rows, server logs, pip cache; raw rows gzipped)
    and on gpu-server / gs11 /SSD (partial downloads, fill logs, our temp dirs). Other projects' folders are never touched.
- D-098 · 12-08 KST · PI, exec · "그럼 후보개선은 실험 더 안해도될듯" / "슬라이드 작업은 무시하셈 여기선 슬라이드 작업 안함" — still active (scope / reading consolidated above)
  - PI reading: E-0261 closed (keep E-0258 FACT selection); no slide work in this project session.
- D-099 · 12-08 KST · PI, exec · "시간없어서실험은이제더못돌림" — retired 12-13 (superseded by D-106)
  - PI reading: no new experiments; only what is already queued / running may finish (E-0259, E-0258 FRESH-k) unless the user
    stops them; work now = analysis and write-up from existing data; EvoR positioned as related work (no direct comparison).
- D-103 · 12-13 KST · PI, all · "진행해봐" then "템플릿 프로세스 밟으면서 진행해봐" — still active (scope / reading consolidated above)
  - PI reading: run P4 (E-0262) and P2 (E-0263) on gs07 through the kit steps (prereg -> Codex review -> lock -> executor ->
    score -> audit -> close). Supersedes the stop of D-099 / D-100 for these two experiments; the 'no extra loops' preference
    stays (single watch.py waits only).

### Earlier retirements
- D-008 · 12-05 16:5x KST · PI · "the main proof part will be extending the other branch which the other teammate did" — moved 2026-12-13 (kit 97ddc0c rows fc5011e / 2322465: research direction) to process/goal_sources.md G-3, CHARTER 1.2
  - PI reading: Part P main line = extending the teammate's branch codex/side-work, side/bipartite_matching (Konig's
    theorem and its lemmas: English -> v2 statement -> guard -> audit -> search -> certificate -> Lean), on its own tasks
    and toward the general Konig theorem. Geometry / other formal sets and NL proofs are not the main line. Copy and
    cite (nlp_side_ro, read-only); proof records never in git.
- D-016 · 12-05 20:0x KST · PI · "기존에 잘된 결과들이 있었잖아 ... 그걸 확장할 생각을 해야지" — moved 2026-12-13 (kit 97ddc0c rows fc5011e / 2322465: research direction) to process/goal_sources.md G-4, CHARTER 1.3
  - PI reading: new work extends the
    project's earlier positive results first (PROJECT.md §2: missing fact, free check + think on failure, cross-family
    peer, trained verifiers, Lean geometry; rloop era: OWN-EF-GJ, countermodel veto, E-0206) before new directions.
- D-021 · 12-06 KST · PI, exec · "라이브러리 쓰는 건 안해야할거같은데 주어진 기존 정리/규칙을 기반으로 탐색해서 16개 정리를 효율적으로 찾을수 있을지가 우리의 세팅" — moved 2026-12-13 (kit 97ddc0c rows fc5011e / 2322465: research direction) to process/goal_sources.md G-5, CHARTER 1.4
  - PI reading: the Konig proof setting is search over the GIVEN base only (the teammate's
    existing definitions and inference rules + existing Mathlib theorems); no project-written lemma library; the question is
    how efficiently (tokens, search steps) the 16 lemmas are proved. E-0221 (custom Lib221) is outside this setting:
    reported only as a side result.
- D-022 · 12-06 KST · PI · "굳이 16개 더 측정할 필요가 있나? 16개를 얼마나 잘맞추는지 얼마나 효율적으로 맞추는지에 집중" — moved 2026-12-13 (kit 97ddc0c rows fc5011e / 2322465: research direction) to process/goal_sources.md G-6, CHARTER 1.4
  - PI reading: the Konig estimand is THESE 16 lemmas (E-0220's panel): how many are proved and at what cost (tokens, search nodes,
    Lean CPU). No reserve / second panels and no 'confirm on another panel' steps.
- D-028 · 12-06 KST · PI · "아이디어 1 실험 결과들이 지금 좀 파편화 됬는데, 모델들과 태스크를 정하고 거기에 대해서 우리 결과와 베이스 라인들의 결과 중 없는 걸 측정해서 표를 완성하는 게 어때" — moved 2026-12-13 (kit 97ddc0c rows fc5011e / 2322465: research direction) to process/goal_sources.md G-7, CHARTER 1.2
  - PI reading: consolidate idea 1 into one table: fixed models
    x tasks, our method and the baselines in every cell (count correct AND cost), measuring only the missing cells.
- D-029 · 12-06 KST · PI · "아이디어 1의 우리 방법을 하나로 통합하고 어떤 태스크, 모델 할지 결정해서 베이스 라인들과 같이 추가적으로 측정해서 결과 정리해" — moved 2026-12-13 (kit 97ddc0c rows fc5011e / 2322465: research direction) to process/goal_sources.md G-8, CHARTER 1.2
  - PI reading: define ONE idea-1 method, fix tasks and models, measure it and the baselines on the
    missing cells, and write the consolidated results table (count correct and cost per cell).
- D-042 · 12-07 KST · PI, exec · "틀린 경우의 분석을 하셈, 작은 모델 위주로 진행하고 그럼 베이스 라인을 어케할건데 최신 연구랑도 비교해야 하는데" — moved 2026-12-13 (kit 97ddc0c rows fc5011e / 2322465: research direction) to process/goal_sources.md G-9, CHARTER 1.2, 4
  - PI reading: idea 1 focuses on small models (Qwen3-1.7B / 4B / 8B; larger models as contrast). First a failure analysis of
    small models on the five OR tasks (E-0236, descriptive). Baselines must include recent research (2025-2026 training-free
    solver-feedback / verification agents reimplemented on our small models; trained OR models as reference rows).
- D-043 · 12-07 KST · PI, exec · "그냥 진짜 자연어로 푸는 베이스 라인도 측정해야 되지 않나?" — moved 2026-12-13 (kit 97ddc0c rows fc5011e / 2322465: research direction) to process/goal_sources.md G-10, CHARTER 1.4
  - PI reading: every idea-1 table carries
    natural-language (no code, no tool) baselines of the same models: NL-CHEAP (non-thinking) and NL-THINK (thinking), plus
    NL-SC-3; per task. E-0237 measures them.
- D-045 · 12-07 KST · PI, exec · "작은 모델들 먼저 찍으라고 아오 진짜 작은 모델에 타깃하자매" — moved 2026-12-13 (kit 97ddc0c rows fc5011e / 2322465: research direction) to process/goal_sources.md G-11, CHARTER 1.2
  - PI reading: idea 1 targets small models
    (Qwen3-1.7B / 4B / 8B). Small-model runs go first on every queue (gpu-server unified queue process/gpu-serverq: E-0236 1.7B / 4B, then
    E-0234 q8b / oss20, q32b last). The main test of FB moves to the small models (E-0239).
- D-048 · 12-07 KST · PI, exec · "작은 모델에 집중하라고 ... 타겟을 작은 모델로 바꿧 잖아!!!!!!!" — moved 2026-12-13 (kit 97ddc0c rows fc5011e / 2322465: research direction) to process/goal_sources.md G-12, CHARTER 1.2
  - PI reading: ONLY Qwen3-1.7B / 4B / 8B are run.
    gpt-oss-20b and Qwen3-32B lines of every experiment are parked (process/gpu-serverq/parked_large.txt; the running q32b gpu-server job
    stopped); large reference models of E-0235 (gpt-oss-120b, SIRL-32B, OptiMind-20B; LLMOPT-14B) cancelled before start.
    E-0234's registered 3-model decision is no longer run: its q8b rows (agents re-measured) feed E-0239; E-0234 closes as
    abandoned when its q8b shards end. Reference trained models kept: STORM-4B, ORLM-8B (E-0235), SIRL-7B, OptMATH-7B,
    PEARL-4B (E-0240). Supersedes the order in D-047.
- D-088 · 12-08 KST · PI, exec · "특화 모델의 경우는 고려안해도 될거 같음 우리는 학습을 안한다는 방향으로 설명하고 넘길거임" (after the storyline: LLMs write code; errors come from APIs they were not trained on; our training-free method lets them use tools absent from training; experiments on general models only) — moved 2026-12-13 (kit 97ddc0c rows fc5011e / 2322465: research direction) to process/goal_sources.md G-13, CHARTER 1.2
  - PI reading: specialist track closed (E-0252, E-0254, E-0256 stopped; data kept, closed abandoned/partial). Story: training-free
    use of unseen tools by general LLMs. Next experiment: unseen-tool setting on general models (Qwen3 etc.).
- D-092 · 12-08 KST · PI, exec · "애초에 이렇게 정확한 정보를 주는게 목표잖아" — moved 2026-12-13 (kit 97ddc0c rows fc5011e / 2322465: research direction) to process/goal_sources.md G-14, CHARTER 1.1
  - PI reading: the method's point is giving accurate checked facts; do not split facts into names vs usage controls.
- (12-05 16:2x) Pre-ab17 D1-D11 list and memory entries superseded above: paper-extension, paper-loop-plan,
  proof-guidance, side-proofs, scope 10-27, session-scope GPU caps (gpu-server 0-7 + Slurm now allowed), engine-era
  supervise / OPERATOR rules. Copies: process/cleared/directives.pre-b1205bc.md, process/cleared/directives.pre-ab17.md.

## Standing rules
- 11-26: methods paper only. Never offer an analysis/measurement write-up as the fallback.
- 11-17: decide, don't ask. Act, and report claim changes in about 3 lines.
- 11-19 / 11-22: computation sets (Euler, OR, MathConstruct, OEIS, AIME); run every step on all of them where applicable.

## Collaboration and Codex
- 12-01: only Claude writes code and runs experiments.
- 12-01: Codex never measures. Labelling, audits that produce labels, extraction and premise counts are experiments, so Claude does them. Codex may read any code, records and stored traces to review, pre-flight, audit and critique.
- 12-01: both agents are constructively critical of each other. No heuristic, easy or incremental proposals.

## Analysis and evaluation
- 12-01: analyse with tokens, logits and every other clue, not accuracy alone.
- 12-01: consider both efficiency and accuracy. U = 100·acc − 0.5·ktok, with every stage charged.
- 12-01: every hypothesis and solution needs a mathematical or theoretical model.
- 12-01: set recent research as baselines, measure them, and compare.

## Process
- 12-01: observations and research gaps are the most important part. Every cycle starts with a dedicated observation + gap phase (S2):
  - Claude verifies the closest work by search.
  - Codex maps gaps independently.
  - Then a blind cross-review.
  - Hypotheses come only after that.
- 12-02: adapt and verify ai-research-loop-template (this directory).

## Operations
- 12-01: GPUs may be used. Ignore the 24-hour limit. Check progress every hour. Clean up GPU memory, storage and temporary files on gpu-server after jobs, and write that cleanup into the code.

## Teammate
- (Superseded 12-03: the teammate is no longer a consideration; Part P is entirely ours.)
- 12-02 (Claude, operating the loop): calibration is passed. E-0026 corrected the OR PHP baseline: +0.96 accuracy, U +0.36 [−0.13, +1.32]; ASC-2 − PHP is 0.00. NUMHINT (E-0024) closed 0/57 in both arms. S1 designs observation-generating or discriminating diagnostics for C-0025–C-0029, covering both the computation and the proof track. Zero-GPU checks on stored rows come first. gpu-server GPUs 6–7 are idle and available.
- 2026-12-02: Operator decision (Claude as the PI's delegate; the user said decide, don't ask), after three S1 iterations without a measurement. The S1 synthesis must lock two minimal, executable 0-GPU preregs, each fully specified (row manifest, code path, comparators fixed a priori, inference procedure, known-answer test). Anything else is deferred to later iterations. (1) Computation, priced hindsight headroom. For each family (Euler 170 stored S0 seeds 1-6; MathConstruct stored OWN-EF 12 seeds; OR 2,596 with poc/or_reader.py; OEIS-REF where seeds allow) and each K in {2,3} SEPARATELY, compute the same-class hindsight headroom B_K = mean_i[max_{j<=K} u_ij - u(comparator)_i]. Comparators are fixed before any row is read: PHP where stored, and ASC-2. They are not chosen on evaluation rows, and both are reported with Holm correction. Use a paired bootstrap clustered by problem. Known-answer test: a synthetic population with planted headroom 3.0 U is recovered within its interval. The decision rule is C-0033's, with delta_U = 2.0. Signal-conversion policies (C-0034/35) are deferred until headroom is established. (2) Proof, G1 resource ladder (C-0036 vs C-0037). Take the stored KIT-G dev G1 attempts at N >= 10^4 that failed with a resource error (maxRecDepth / heartbeats / timeout). Re-check them unchanged under a frozen ladder of raised limits on Slurm CPU. Known-answer test: a planted resource-limited valid proof recovers. Report recoveries per stratum. Dev only; KIT-G test material is never shown to the teammate.
- 12-02 (operator): E-0035 refuted scoped C-0041. The priced hindsight headroom over fixed baselines is 2.9–14.3 U on Euler / OR / MathConstruct (recorded labels and tokens). The next question is identification: which observable, pre-payment signals can capture part of it. Proposals must come with a mathematical model of the selector and stopping rule, use stored rows first (trace signals: tokens, finish, provenance, logprobs where stored), and keep designs MINIMAL and executable. Four S1 iterations failed to lock because designs grew too large; a prereg that cannot be executed as written is a fatal flaw.
- 12-02 (operator): E-0040 measured within-discordant-pair accuracy of trace signals. Tokens / calls are about 0.5 on Euler and OR; shorter is 0.66 on MathConstruct; "finished normally" 0.66 and "printed by own code" 0.62 on Euler. Used ungated, every signal loses to one attempt. Next, propose METHODS, each with a model in the C-0046 form 100·p(1−p)(2r−1) − c:
  (a) checking signals with r near 1: execution against small instances the model writes, or a stored checker run on its own output, with their own token cost charged;
  (b) pre-payment gates that find mid-p problems (C-0047).
  Each must give a predicted U gain above 2.0 that a stored-row or small GPU PoC can falsify. Minimal, executable designs only.
- 2026-12-02: Operator decision (Claude as the PI's delegate; standing rule: decide, don't ask). E-0042 is recorded as INFEASIBLE AS RUN: execution provenance and audit evidence could not be recovered, so its numbers are descriptive only. [superseded by D-014: the engine is retired; the rest of this entry is historical] Every future run went through the engine job command (or a Slurm or gpu-server wrapper that writes jobs.jsonl rows with t, cmd, rc, secs and a log), and all audit evidence is retained under results/. NEXT: lock ONE minimal METHOD PoC, compared head-to-head with the measured baselines PHP (E-0001 / E-0026) and ASC-2. Paired U and accuracy on Euler (170) and/or MathConstruct (276). The method is an execution-based CHECKER for confident wrong answers: the model writes a small-instance brute-force or property test of its own answer, and a failing check triggers a second attempt. All checker tokens are charged. Required: a model of the expected gain, 100*P(Y1=0,Y2=1)*TPR - c_check - FPR*(cost of needless re-solves), with TPR / FPR estimated from a stored-row pilot first; a computed MDE; a known-answer test; gpu-server GPUs 6-7. Keep the design small enough to run as written.
- 12-02 (user): compare methods with measured baselines by their accuracy–token TRADE-OFF, i.e. each arm's (accuracy, mean tokens) point with paired accuracy differences and a Pareto view. The scalar U = 100·acc − 0.5·ktok is a secondary summary only, never the sole criterion. Every method result must be shown next to the baseline results.
- 12-02 (user): add the NO-CHECK case to the research loop. It is the ordinary case. Every proposal names its setting: (i) external checker, (ii) self-built test, (iii) no check at all. Setting (iii) must always have an active line of work. Report results per setting, and in (ii) report the no-verdict problems as (iii).
- 12-02 (user): NO CHECK is the STANDARD setting of the project. All main methods, baselines and results are defined in it. Settings with a check are secondary extensions.
- 2026-12-02: Operator (delegate): E-0045 recorded. In setting ii, the self-written checker is dominated by PHP: accuracy -10.6 points at equal tokens; FPR 0.95; 58% of checks gave no verdict. Earlier pre-loop methods and baselines are now in scope as BASELINES: OWN-EF-GJ (MathConstruct: 82.8% at 8.00k vs ONE 79.1% at 5.30k), PROV2 and DeepConf CONF-TAIL (Euler), and JUDGE-EF. NEXT: in the STANDARD NO-CHECK setting (iii), lock ONE minimal method PoC with a mathematical model. It must be compared head-to-head on the accuracy-tokens trade-off against PHP, ASC-2, ONE and the relevant earlier recipe, on Euler or MathConstruct, with runs via gpu-server GPUs 2-7. Use stored rows to estimate the effect and MDE first. Keep the design small enough to run as written; a fifth unexecutable S1 is a failure.
- 2026-12-02: Operator: E-0045 (self-built checker, setting ii) is dominated by PHP. E-0047 GATE-NC (no-check token gate plus shorter-attempt selector) improves the trade-off on MathConstruct (+1.87 points for +1.88k tokens; same accuracy as ASC-2 with 7.65k fewer tokens) but collapses to ONE on Euler and OR, and loses to PHP on Euler (-7.65 points, -13.6k tokens). NEXT (S2 -> S3): in the STANDARD NO-CHECK setting, find the Euler gap. PHP's Euler gain was shown to be hint adoption plus fallback copying, not better computation (E-0013/14). Propose a mathematically modelled no-check method that captures Euler's hindsight room (55.5% at 10.9k tokens vs ONE 51.5% at 10.5k), compared with PHP / ASC-2 / ONE / PROV2 / CONF-TAIL on the accuracy-tokens trade-off. GPUs available: gpu-server 2-7. Keep the design executable.
- 12-03 (user): the project runs as TWO PARTS: (A) answer / inference-time methods and (B) RL training. Each part must always have an active line. Part B uses the standard no-check setting where possible (label-free rewards) and measures RLVR (gold reward) and TTRL-style label-free RL as baselines. Never touch the other session's GRL / GRLO / IFRL files.
- 12-03 (user): all gpu-server GPUs 0-7 may be used.
- 12-03 (user): run multiple PoCs in parallel. Threads T02 (C-0060 selector), T03 (C-0053 shortcut mode) and T04 (C-0050 provenance censoring) were spawned beside main (Part A) and T01 (Part B, RL). Each thread aims at a minimal executable PoC against measured baselines, in the no-check setting. gpu-server GPUs 0-7, 4 exec slots.
- 12-03 (user): throughput is too low. Many GPUs are idle (gpu-server GPUs 0-7 and Slurm GPU partitions). New two-tier process:
  - **PILOT tier (default for new ideas).** A short fixed design (method, arms, measured baselines, the accuracy–tokens metric, a stop condition), a one-paragraph mathematical rationale, one quick Codex pre-flight, then RUN, many in parallel. Pilots never promote claims. They report trade-off numbers and traces only.
  - **CONFIRM tier.** Only for pilots that beat a measured baseline. Full preregistration, power, audit.
  - Every S2/S3 output proposes several pilotable ideas (Part A and Part B, no-check standard), and the queue keeps GPUs busy.
- 12-03 (user): find, hypothesize, verify and test MANY ideas in parallel. Every S2/S3 should yield several distinct hypotheses. Every S1/S6 synthesis should queue up to 6 pilot-tier preregs (short, executable, measured baselines, accuracy–tokens). Prefer fresh generation with full logging over more stored-row diagnostics: stored rows lack full outputs, retry costs, logprobs and session records (E-0049/50/51).
- 12-03 (user): the project objective is to increase or maintain accuracy while reducing cost (tokens) for LLM math, computation AND proof. There are three parts: A answering, B RL training, P proofs (mainly hard natural-language proofs, Lean optional). Part P is ours, not the teammate's. The no-check setting is standard throughout.
- 12-03 (user): we do not need to consider the teammate. We are fully in charge of the proof part (Part P). Drop BOUNDARY / hand-off / hidden-test constraints from all planning.
- 12-03: the merged project plan (review/MERGED_PLAN.md) is binding. Its process rules 1-8 apply to every thread. Thread T03 is paused. New threads: Part A frontier (A1-A3), Part B fresh-rollout RL (B1-B3), Part P proof selection and capability (P1-P3).
- 12-03 (user): a check is not impressive; no check is the normal case. Any answer-time judging or verification, INCLUDING the model judging candidates (LLM-as-judge, self-verification, SKO / GenSelect, proof graders), is a check and only a secondary comparator. Headline methods change generation (decoding, stopping or restarting on generation-side signals, budgets, hints) or train the model (Part B). Checks are allowed offline for measurement and training data. Part P's headline is a no-check proof-generation method.
- 12-03 (user): also consider smaller models. Cost includes model size, not just tokens: report FLOPs-proportional cost (active parameters × tokens) alongside tokens. Candidates:
  - small models (e.g. Qwen3-0.6B–8B, gpt-oss-20b);
  - RL-trained small models vs untrained large ones;
  - small-to-large routing or cascades, judged without any check.
  Every comparison is on the cost-normalised accuracy frontier.
- 12-03: Part B plan is review/PARTB_PLAN.md (merged from Claude's and Codex's views). Thread T06 follows it. The first step is the small-model and cascade screen plus a 10-row dry run, then the Qwen3 reward screen, then the four RL arms.
- 12-03 (operator decision): use smaller models. gpt-oss-20b and Qwen3-1.7B / 4B are cost candidates; Qwen3-8B is not, as it is no cheaper per token than gpt-oss-120b's 5.1B active. RL target is Qwen3-4B. A generation-signal cascade from 20b / 4B to 120b is a Part A method. See review/PARTB_PLAN.md.
- 2026-12-03: Operator (delegate) on the stagnation escalation:
- Threads T01, T02 and T04 are stopped. Their stored-row diagnostics have answered what the stored data can answer (E-0050/51/52: required metadata absent). T01 is superseded by T06.
- Progress now comes from T05 (Part A frontier), T06 (Part B, review/PARTB_PLAN.md) and T07 (Part P, no-check proof generation). Each must lock ONE executable pilot-tier prereg next iteration, on FRESH generation, with measured baselines on accuracy and cost (tokens AND active-parameter tokens), plus a 10-row dry run.
- Already running and usable as data: gpt-oss-20b seeds 121/122 (pilots/P02) and the E-0100/E-0101 fresh gpt-oss-120b seeds 21-26.
- 2026-12-03: Operator: E-0102 never executed. The exec bridge crashed on router-inserted --model / --effort flags (F7, fixed), so its three audit failures concern an empty run, not the design. Re-queued; earlier artifacts kept with the .bridgebug suffix. The stagnation block is also resolved (see the previous directive).
- 2026-12-03: Operator 12-03: template a11e7ee (unified cycle S0/S2/P/D/A) adopted; stopped-thread diagnostics E-0050..52 closed as failed; E-0102 re-queued. Proceed: T05 Part A frontier vs measured baselines, T06 Part B small-model screen (E-0102) and accuracy-cost RL, T07 Part P no-check proofs. Fresh generation only, no more stored-row diagnostics.
- 2026-12-03: Operator 12-03 (user: why don't we use many GPUs?): GPU use is the bottleneck, not ideas. Pilot-tier experiments (CHARTER 3c) need a short design, not 70+ revisions: each P stage that has an executable idea queues it as a pilot ticket the same stage, and each active thread (T05, T06, T07, T08) should keep at least one pilot queued or running while gpu-server GPUs 0-7 or Slurm GPUs are free; independent pilots are queued separately so they run in parallel (exec_slots 8). Operator pilots outside the queue: P02 completion (gpt-oss-20b MathConstruct seeds 121/122) and P03 (fresh-generation Part A baselines short-m@k, online DeepConf, PHP vs RESTART on gpt-oss-120b, accuracy-tokens frontier) run on gpu-server GPUs 0, 6, 7; their numbers land in pilots/ as context for T05/T06.
- 2026-12-03: Operator decision 12-03 on the repeated design-gate rejections (T05 iter 77, T07 iter 76, T08 iters 80-83): pilot-tier runs (CHARTER 3c; <= 2 GPU-h or CPU-only preparation, no claim changes) pass the design gate when they are runnable, budgeted and have a falsifier; bookkeeping or budget-accounting objections are recorded as minor issues and fixed in the run, not grounds to reject. Reviewers keep major objections for confounds that would make the result uninterpretable. T07 resumed: queue its proof preparation run as a pilot ticket at the next P.
- 2026-12-03T00:35Z user: stop the loop, just run the current GPU jobs (rloop drain; E-0102, P03 continue; no new loop work).
- 2026-12-03: E-0102 is closed as a non-passing exploratory screen: the checker-fixture gate was not passed and the interrupted calibration's tokens are lost, so its numbers are exploratory only and move no claim. Thread T06 continues from P with a fresh design; any rerun must pass the fixture gate before generation. Template 42f8ed3 now gives P/D gates one review round, so the earlier 'design rejected again' escalations are superseded.
- 2026-12-03: E-0106 (max_tokens invariance pilot) is closed as INCOMPLETE and IMPRECISE; no claim changes. Registered same-window divergence hazard ratio cap vs repeat 0.99 [0.85, 1.14] lies inside the [0.67, 1.5] margin; the registered first-token union statistic +0.0028 [-0.0094, +0.0158] nats is imprecise (MDE 0.018) and its extension was spent, at the 2.0 GPU-h ceiling (2.034 used); solo same-seed reproduction 1/24, cause unresolved. Round-0 lane provenance is incomplete (event logs overwritten), so round-0 numbers are secondary. Replay arms in E-0107 and later stay labelled "conditional on C-0167". The audit escalation came from the crash round (a dropped ssh transport, rc 255, of a lane that completed) counting as a fix round; the remaining provenance blocker is documented in exec_report.md (final).
- 2026-12-04: E-0110 is accepted as audited: the only remaining blocker is the engine-drawn C-0134 row in poc.md / figures (threshold met), which must be read as 'threshold met; claim unresolved' — construction validity of residual splits was not established (results/C-0134_status.md). C-0133 kill row met (stop-rate difference +0.010 [-0.005, +0.027]); accuracy and utility differences are benchmark-label summaries only. No new generation.
- 2026-12-04: E-0110 accepted as audited: C-0133 kill row met (stop-rate difference +0.010 [-0.005, +0.027]); the engine-drawn C-0134 row reads 'threshold met; claim unresolved' (construction validity not established; results/C-0134_status.md); accuracy/utility differences are benchmark-label summaries only. No new generation.
- 2026-12-04: E-0157: the audit's two blocking issues (ceiling eligibility mask; pe776 vote key) were fixed in fix round 2 after the round cap (ceiling_ci_high 0.0408 -> 0.0125, other rows unchanged, pre-fix outputs in results_before_fix2/). Requeued with rloop queue retry so the fixed analysis is rerun and audited once; the executor reuses the fixed code (CPU replay, 0 GPU-h).
- 2026-12-05: PI 12-05 11:5x KST: E-0172 (repair vs fresh redraw): closed. Its crash round was the two cancelled audit jobs, rerun under the same names with rc 0 and identical numbers; repair minus redraw is -4.0 points (range -1.8 to -6.9 over all labelings), a kill under every labeling. Record it as killed with that range; no further fix rounds. E-0181 (non-thinking vs thinking translator, forced close): closed as a non-passing exploratory run; its audit issues are real (output-only token accounting reversed the registered total-token rule, the 2x2 graph universe replaced the registered universe, the hand audit copied automated classes). Its numbers may be cited only as exploratory. Thread T18 redesigns it with total-token metrics, the registered universe with exact evaluation and retained witnesses, and an independent hand audit of both relation labels.
- 2026-12-05 11:5x KST (PI, benchmark owner, for E-0166 paired break certification, recorded before any confirmatory outcome is opened): smallest worthwhile false-certification reduction 10 percentage points; smallest worthwhile balanced-accuracy gain 5 points; largest tolerable loss of valid closures 10 points; minimum absolute valid-closure rate 30%. Matched resources = equal total model tokens per pair (input+output, failures included); Lean CPU seconds reported beside tokens.
- 2026-12-05 14:2x KST (PI, Part B after E-0147 kill and E-0193 infeasible): do not raise budgets to rescue finish-short RL on the current MathConstruct panel. Qwen3-4B accuracy there is ~6-7% (0/48 on the E-0193 smoke; 91% of 16k attempts hit the cap), so no token-saving effect at equal accuracy can be detected. Re-base Part B on a computation panel where the base model's accuracy is 30-70% at the chosen cap (e.g. a filtered OEIS / word-problem / AIME-easy subset, or MathConstruct items the base model solves sometimes), sized from existing pilot rows before any training, and reuse E-0147 / E-0160 frozen rows only where the panel matches.
