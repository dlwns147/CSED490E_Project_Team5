**What changed.** The restart experiment's instrument check now says only what it can show: replay code is tested on a fake server, and the real server's behaviour is measured separately and never assumed.

**Question.** Can logs from the existing solver, cut at a smaller token cap, reproduce what the solver would have done at that cap, with every request and its cost recorded?

**Result.**
- A run at a smaller cap is the same run cut short, but only if the model's output at a smaller limit is a prefix of its longer output. A fake server assumes this, so it tests only our replay code.
- Attempts whose lost response may have crossed the cutoff are labelled unresolved. They keep their weight, and accuracy differences get a worst-case interval. Where that interval cannot decide a comparison, the cap is run directly.
- Logging now sits below the client's automatic retries and also saves tool outputs and submissions before the solver deletes them.

**Why we think so.** Reasoning from the solver's source code and the reviewer's reading of the client library. The check itself has not been run, and the real server's prefix behaviour is unknown.

**What would prove it wrong.** A mismatch between a cut log and a direct capped run on the fake server, a lost-response case labelled as reconstructable, or a request missing from the inventory.

**Disagreements.** None open; all three review objections were accepted. The reviewer has not yet seen this revision.

**Next.** Run the instrument check: 15 problems, at most 1 GPU-hour. Then design review of the full experiment (about 12 GPU-hours).

_Written by claude, checked by codex — not approved by the review (codex); read with care._
