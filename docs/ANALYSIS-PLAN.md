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
