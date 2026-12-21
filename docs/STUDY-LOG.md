# Study log

Operational events that affect the data, recorded as they happen (UTC).
The commit history of this file shows when each entry was written.

| Time (UTC) | Event | Effect on data |
|---|---|---|
| 2026-12-05 04:51 | Code and workflows pushed; Tests green. | — |
| 2026-12-05 04:52–05:12 | Bootstrap (day 0): 61/61 images pinned to linux/amd64 digests, 0 failures. Trivy DB 2026-12-05 01:01; Grype DB 2026-12-04 06:21. | Day-0 baseline = `data/day0/sbom-scan.json.gz`. |
| 2026-12-05 05:12 | First rescan (manual), to test the full cycle. | Extra run, same DBs as day 0. |
| 2026-12-05 05:19 | First daily report (manual). 6 of 61 upstream-tag lookups failed with HTTP 429 from ECR Public. | Tag-drift data for 2026-12-05 05:19 incomplete. |
| 2026-12-05 05:20 | Fix: registry client retries 429/502/503 with backoff; tag checks throttled to 1/s; day-0 report scales expected run count. Report re-run: 0 lookup failures. Issue #1 has two comments for this date. | Drift for 2026-12-05 complete after re-run. |
| 2026-12-05 08:17, 12:17 | Scheduled rescans did not start; Daily report 12:47 did not start. All workflows showed state "active". Likely initial delay in GitHub registering new schedules (cause not confirmed). | Two 4-hour slots and one daily report missing. |
| 2026-12-05 16:04 | Manual rescan to cover the gap. | Extra run. |
| 2026-12-05 17:13 | First scheduled rescan (16:17 slot, started ~56 min late). Scheduler working from here. | Run times in the data are actual start times, not slot times. |
| 2026-12-05 20:17 → 2026-12-06 12:17 | GitHub started only 2 of 5 scheduled rescan slots (01:41 and 13:29, each over an hour late); 2026-12-05 daily report started 20:56 (8 h late); 2026-12-06 12:47 report had not started by 15:46. | Missing rescan slots 20:17, 04:17, 08:17. Gaps are left as gaps. |
| 2026-12-06 15:50 | Fix: rescan and daily workflows now triggered hourly; `scripts/due.py` lets a rescan proceed only if ≥3 h 40 min since the last one, and the daily report once per UTC day from 12:00 UTC (with catch-up of a missed day). | Intended cadence unchanged (4 h / daily); fewer dropped slots. |
| 2026-12-06 15:50–17:57 | None of the hourly scheduled triggers (16:17–17:47) started. Rescan dispatched by hand at 17:57. | Confirms GitHub's schedule cannot be relied on for this repo. |
| 2026-12-06 18:30 | Workflows take a `force` input; dispatches without it follow the same due rules as scheduled runs, so an outside hourly scheduler can trigger them safely. | Outside trigger added (see next entry when live). |
| 2026-12-06 17:57, 22:00 | Rescans dispatched by hand (no scheduled or outside trigger had started one). Both succeeded. | Manual runs, at the intended 4-hour spacing. |
| 2026-12-06 22:47 → 2026-12-07 04:16 | GitHub's hourly schedule ran at 22:47 and 22:57 (no work due), then started nothing until 04:16 UTC, when it ran the rescan. Claude backup scheduled task (checks every 4 h at :41 UTC, dispatches if the last rescan is >4.5 h old) ran at 00:41 and 04:41; neither time was a rescan overdue, so it dispatched nothing. | Rescan interval 22:00 → 04:16 = 6 h 16 min (one 4-hour slot missed). |
| 2026-12-07 04:16 → 12:42 | GitHub's schedule started no rescan after 04:16. The Claude backup task ran at 08:41 (last rescan 4 h 25 min old, under its 4.5 h threshold, so no dispatch) and at 12:41 dispatched a rescan (ran 12:42, success): first confirmed dispatch by the backup. | Rescan interval 8 h 26 min (one slot missed). |
| 2026-12-07 13:13 | 2026-12-07 daily report dispatched by hand (scheduled trigger had not started it). | — |
| 2026-12-07 14:18 | Claude backup task changed to check every 2 h (at :41 UTC) and dispatch a rescan when the last one is >4 h 15 min old. | Worst-case rescan interval about 6 h (was about 8.5 h). |
| 2026-12-07 12:42 → 2026-12-08 00:14 | Backup checks at 2 h and 4 h after its own dispatch saw 1 h 59 min and 3 h 59 min, under its 4 h 15 min threshold, so it waited for the 6 h check; GitHub's schedule started no rescan. Result: 6 h intervals (12:42 → 18:42) and a manual rescan at 00:14 (5 h 32 min). | Two intervals longer than 4 h. |
| 2026-12-08 00:15 | Backup threshold lowered to 3 h 45 min, so it dispatches at its 4-hour check. | Expected steady ~4 h intervals when GitHub's schedule does not fire. |
| 2026-12-08 00:14 → 12:42 | Rescans at 00:14 (manual), 04:42, 08:41, 12:42 (backup) plus a GitHub-started run at 05:01 that found no work due: steady ~4 h intervals since the threshold change. 2026-12-08 report started by the backup at 14:41. | — |
| 2026-12-09 00:41 → 06:41 | No rescan at the 04:41 backup check although one was due (4 h 00 min, over the 3 h 45 min threshold); cause not visible from the repo (the backup run either did not fire or did not dispatch). GitHub's 02:37 scheduled run found no work due. | One interval of 6 h. |
| 2026-12-09 18:41 → 2026-12-10 00:42 | Again no rescan at a backup check that should have dispatched (22:41, 4 h 00 min). Second such miss (also 2026-12-09 04:41). | One interval of 6 h. |
| 2026-12-11 00:41 → 06:42 | Third time a backup check that should have dispatched (04:41) did not; GitHub's schedule also started nothing in that window. Other checks Dec 10–11 dispatched on time. | One interval of 6 h. |
| 2026-12-15 16:42 → 2026-12-21 20:41 | 28 rescans in 6.2 days (about 37 expected at 4 h). 17 intervals longer than 4.6 h (most 5–8 h; longest 10.9 h, 2026-12-16 08:04 → 18:56). All runs that started succeeded. Cause: the backup task's own overdue judgement is unreliable at the threshold, and GitHub's schedule fires irregularly. | Effective cadence about 5.3 h for this period. |
