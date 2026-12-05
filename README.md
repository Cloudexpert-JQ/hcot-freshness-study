# HCoT freshness study: how fast does a passing container scan go stale?

A container image that passes a vulnerability scan on the day it is approved
keeps the same bytes afterwards, but the vulnerability knowledge it is checked
against keeps changing. This repository measures that gap on public images:

- 61 public container images (OS bases, language runtimes, servers,
  distroless/minimal images), each **pinned by its linux/amd64 digest** on day 0;
- the day-0 **SBOM** of each image, generated once;
- a **rescan every 4 hours** of those fixed SBOMs with two open-source scanners
  (Trivy and Grype) using their current vulnerability databases;
- a **daily report**, committed to `reports/daily/` and posted as a comment on
  the "Daily study report" issue.

Planned length: one month of data collection (December 2026 – January 2027).

## Questions

1. **Freshness.** How long does a day-0 "pass" stay true for an image whose bytes
   never change? How many new findings appear, and when?
2. **Recheck policy.** Using the 4-hourly series as ground truth, how much later
   would each policy have detected the same findings: scan once at approval;
   rescan at a fixed interval (daily, weekly); rescan when the vulnerability
   database changes for a package in the image's SBOM?
3. **Scope.** What share of findings is in language packages, which an
   OS-packages-only scan would not report?
4. **Scanner agreement.** How often do two scanners, given the same image, disagree?
5. **Upstream rebuilds.** How often does the publisher's tag move to a rebuilt
   image while the pinned digest (what a team approved) stays the same?

## Method

| Step | Workflow | What it does |
|---|---|---|
| Day 0 (once, manual) | `Bootstrap (day 0)` | Resolves each tag in `images.txt` to its linux/amd64 digest; writes `data/images.lock.json`; generates a CycloneDX SBOM (Trivy) and a Syft SBOM per image (`data/sbom/`); scans each image directly **and** via its SBOM with the same databases, and records the difference (`data/day0/equivalence.json`). |
| Every 4 h | `Rescan (every 4 hours)` | Downloads current Trivy and Grype databases, scans every day-0 SBOM, records database versions and timestamps, and commits `data/runs/<date>/<HHMM>Z.json.gz`. |
| Daily, 12:47 UTC | `Daily report` | Checks whether each upstream tag still points to the pinned digest (`data/drift/`), builds the report, commits it and posts it to the issue. |

Scanning the fixed SBOM instead of pulling the image each time keeps the input
constant, so only the vulnerability data changes. The day-0 equivalence check
shows how closely SBOM scans match direct image scans; differences are
reported, not hidden.

**Illustrative gate.** Reports use one simple pass rule: *no CRITICAL or HIGH
finding with a fixed version available*. It is an example for measurement,
not a recommendation; the raw data supports any other rule.

**Finding identity.** A finding is (image, scanner, vulnerability ID, package,
installed version). Severity and fix status are recorded per run, since they
can change for the same finding.

## Integrity of the tooling

- Scanner binaries are pinned by version and verified against a recorded
  SHA-256 before use (`scripts/install_tools.sh`): Trivy 0.76.2, Grype 0.122.1,
  Syft 1.57.2.
- The workflows use **no third-party GitHub Actions**, only `git`, `gh` and
  Python's standard library. In March 2026 the `trivy-action` and `setup-trivy`
  version tags were force-pushed to credential-stealing code
  ([GHSA-69fq-xp46-6x23](https://github.com/aquasecurity/trivy/security/advisories/GHSA-69fq-xp46-6x23)),
  which is the failure this study is about.
- Every result file is committed, so the history of the repository is the
  record of when each result was observed.

## Limits

- Public images only; no production or employer data. Results describe these
  images, not any particular organization's fleet.
- One platform (linux/amd64), two scanners, about one month.
- GitHub may start scheduled runs late or skip them under load; each run
  records its actual start time, and the daily report flags missing runs.
- Vulnerability databases update on their own schedules (often less often than
  every 4 hours), so consecutive runs may see the same data. The recorded
  database timestamps make this visible.
- Scanner output reflects each scanner's matching rules and data sources;
  a finding is a scanner's claim, not confirmed exploitability.

## Layout

```
images.txt                 images and tags (input)
data/images.lock.json      day-0 pinned digests, tool versions, failures
data/sbom/                 day-0 SBOMs (gzip)
data/day0/                 day-0 direct and SBOM scans, equivalence check
data/runs/<date>/          one compact result file per rescan (gzip JSON)
data/drift/<date>.json     whether each tag moved to a new digest
reports/daily/<date>.md    daily reports; reports/latest.md is the newest
scripts/                   all code (Python standard library + bash)
tests/                     offline tests with stub scanners
```

## Results

_To be written by the author after data collection._

## AI assistance

Scripts, workflows and tests were drafted with Claude (Anthropic) and reviewed
by the author. Results and any write-up are the author's.

## License

Code: MIT. Data in `data/` and `reports/`: CC BY 4.0. Scanner output contains
vulnerability identifiers and metadata from the scanners' public data sources.
