No crash occurred in E-0106. The flagged job row is a gpu-server lane whose local ssh session ended with exit code 255: in one case the connection dropped, in the other a hung session after the lane had finished was killed by its exact PID. The lane itself ran to completion inside the container: `results/lane_events.log` (text copy in `results/logs_txt/lane_events.txt`) shows every phase with exit 0 and a "lane end" line, and all outputs are present and analysed. The fix was to correct the job record. `rc` is now the lane's exit status (0), with `rc_transport: 255` and a note; GPU-hours are taken from the lane's own start and end events. Nothing was rerun; the method and prereg are unchanged. The full results and deviations are in experiments/E-0106/exec_report.md.

```exec-report
status: done
gpu_h_used: 2.034
results_dir: experiments/E-0106/results
sanity_test_passed: true
infeasible: false
deviations: ["job row rc corrected from 255 (local ssh transport) to the lane's exit status 0, with rc_transport kept; no rerun", "all earlier deviations as listed in exec_report.md"]
changed_files_outside_experiment: []
summary: "No crash: the rc 255 row was the local ssh transport of a gpu-server lane that completed (every phase exit 0); job record corrected; results unchanged (see exec_report.md)"
```

~~~brief
**What changed.** Nothing in the results. The run was flagged as crashed only because the remote connection to the GPU server closed with an error code, after or while the experiment finished normally on the server.
**What was run.** No new runs. The experiment's own event log shows every step finished with exit code 0; the job record was corrected to say so.
**Result.** Unchanged from the main report of E-0106.
**Checks.** Every phase in the server-side event log ended with exit 0, and all result files are present and analysed.
**Caveats.** None beyond those in the main report.
~~~
