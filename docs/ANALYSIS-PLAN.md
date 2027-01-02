# Analysis plan (written 2026-12-05, before any change in findings was examined)

Committed early so the analysis can be checked against what was planned.
Changes to this plan after data collection will be listed at the end with reasons.

## Data
- 61 images pinned on 2026-12-05; day-0 SBOMs; rescans every 4 hours (actual times
  vary); daily upstream-tag checks. Collection ends 2027-01-05 (planned).
- Finding identity: (image, scanner, vulnerability ID, package, installed version).
- Operational gaps and fixes: `docs/STUDY-LOG.md`. Missing slots are reported, not filled.

## Primary measures
1. **Staleness of a day-0 pass.** For each scanner, images passing the illustrative
   gate (no CRITICAL/HIGH with a fix available) at day 0; for each, time until the
   first rescan where that is no longer true (Kaplan–Meier style: images still
   passing at the end are censored).
2. **New findings over time** on unchanged images, per scanner, by severity and by
   whether a fix is available; cumulative curve by day.
3. **Detection delay by recheck policy**, using the 4-hourly series as ground truth:
   (a) scan once at approval; (b) fixed interval: daily, weekly; (c) rescan when the
   scanner's database timestamp changes. Delay = first time a policy would have
   seen a finding minus first time it appears in the series. Also count scans per policy.
4. **Scope:** share of findings (all, and CRITICAL/HIGH with fix) in language
   packages, i.e. missed by an OS-packages-only scan, per scanner, day 0 and end.
5. **Scanner agreement:** overlap of findings and of gate decisions between Trivy and
   Grype at day 0 and end (matching on vulnerability ID + package + version; alias
   mapping, e.g. GHSA↔CVE↔GO, reported separately and described).
6. **Upstream rebuilds:** days until each tag points to a new digest; whether the
   new digest has fewer CRITICAL/HIGH findings (requires scanning the new digest;
   optional, done once at the end).

## Secondary / validity checks
- SBOM scan vs direct image scan at day 0 (`data/day0/equivalence.json`): explain
  the 902 SBOM-only findings by type before using SBOM results as ground truth.
- Findings that disappear between runs (database withdrawals or rematches) are
  counted and reported, not dropped.
- Database update times per scanner, to show how much the 4-hour cadence adds over daily.

## Limits to state in any write-up
Public images only, not production; linux/amd64; two scanners; about one month;
scanner findings are scanner claims, not confirmed exploitability; GitHub
scheduling delays.

## Changes after data collection started

- **2026-12-08 (added after seeing data).** Between the 2026-12-07 12:42 and
  2026-12-08 12:42 rescans, Trivy reported 2,222 new findings (severity UNKNOWN) and
  a newly available fix on 6,601 existing findings, all on the Debian package
  `linux-libc-dev` (Linux kernel headers) in Debian-based images. Kernel
  vulnerabilities generally do not apply inside a container, which uses the host's
  kernel. Every measure will therefore be reported twice: with all findings, and
  excluding kernel packages (`linux-libc-dev`, `linux-headers-*`, `kernel-headers`).
  Reason: one package's data update should not dominate the freshness result.

- **2026-12-26 (added after seeing pilot results): advisory-history replay.** This adds a
  second data source. It does not change the primary measures above. Results from it are
  **exploratory**, except the part on 2023-2024 start dates, which had not been examined
  when this entry was written.

  **Question.** When a package version has no known advisory on a given date, how long
  does that stay true, and what ends it?

  **Data.** Git history of `github/advisory-database`, GitHub-reviewed advisories only,
  frozen at the last commit on or before 2027-01-05 23:59 UTC (hash to be recorded).
  Release dates come from PyPI and npm.

  **Packages.** The 2,000 most-downloaded PyPI packages (hugovk/top-pypi-packages) and
  the first 2,000 entries of the npm-high-impact top list. For each start date, the
  highest stable version released before that date. Both lists date from 2026, so they
  favor packages that stayed popular. If lists published at or before a start date can
  be found, the analysis is repeated with them.

  **Start dates.**
  - Already seen in the pilot: 2025-01-01, 2025-04-01, 2025-07-01, 2025-10-01, 2026-01-01.
  - Not yet examined: 2023-01-01, 2023-07-01, 2024-01-01, 2024-07-01.

  **Definitions.**
  - *Clean:* no live (not withdrawn) reviewed advisory affects the version at that commit.
  - *First flag:* the first later commit at which one does.
  - *Cause of the first flag:* **new** (the advisory entered the reviewed set within 7 days
    of its stated publication date), **late entry** (more than 7 days after), or **edit**
    (the advisory was already in the reviewed set and a later change made it apply).
  - Commit time is when the public record changed, not when any scanner's database did.

  **Measures.**
  1. Share of clean versions flagged within 30, 90, 180 and 365 days, by ecosystem and
     start date, with Kaplan-Meier curves (still clean at the freeze = censored).
  2. Share of first flags by cause.
  3. First-flag date from the full history compared with the date obtained from the final
     snapshot plus stated publication dates; share differing by more than 7 days.
  4. First flags later reversed by an edit or withdrawal.

  Confidence intervals: bootstrap over packages, 2,000 resamples, 95%.

  **Expectations for the unexamined start dates**, written before looking:
  (a) edits cause fewer than 5% of first flags; (b) late entries cause more than edits;
  (c) at least 5% of snapshot-based first-flag dates are wrong by more than 7 days;
  (d) the 365-day flagged share is lower for 2023 start dates than for 2025 start dates.
  Each will be reported whether or not it holds.

  **Pilot results already seen** (4,000 packages, five start dates, history to 2026-12-23):
  1,156 distinct first flags: 86.9% new, 11.8% late entry, 1.3% edit. Snapshot-based dates
  off by more than 7 days in 10.2% to 11.9% of cases, by start date. Flagged within 356 days,
  2025-01-01 and 2026-01-01 start dates: PyPI 3.9% and 9.8%; npm 2.2% and 5.7%.

  **Check of the matching code.** For the 10,140 package versions in the pilot, matches were
  compared with OSV-Scanner 2.8.1 run offline on the same advisories at three database
  states (2025-07-01, 2026-01-01, 2026-12-26). The two gave identical results: 118, 498
  and 6,433 package-version and advisory pairs. The check will be repeated for the 2023
  and 2024 start dates.

  **Limits.** Two ecosystems; popular packages; single package versions, not whole
  applications; GitHub-reviewed advisories only.

  Reason for adding it: the 61-image series covers one month and cannot show why results
  change over longer periods. This entry was drafted with Claude (AI) at the author's
  direction.

- **2026-12-29 (decided before the cutoff).** Primary analysis window: day 0
  (2026-12-05 04:52 UTC) to **2027-01-05 23:59 UTC**. Collection keeps running
  after the cutoff. Data after 2027-01-05 may be used only as a stated sensitivity
  check (the same measures recomputed on the longer window, reported beside the
  primary numbers), never to replace primary numbers. Reason: fix the window
  before seeing the results, while the paper is drafted.

- **2027-01-02 (added before the cutoff; results by group not yet examined).**
  Per-group comparison. Each image belongs to one of the five groups marked in
  `images.txt`: operating-system bases (12), language runtimes (16), servers and
  applications (19), minimal/distroless (8), platform components (6). For each
  group and scanner, report: day-0 passes, passes still true at the cutoff, time
  until a day-0 pass stops being true, new findings per image, and the share in
  language packages. Descriptive only: groups are small (6–19 images) and were
  not sampled randomly, so no significance tests and no claims beyond these
  images. Reason: the Methods text describes the image set by group, so results
  should be reported the same way.
