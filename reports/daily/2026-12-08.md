# Daily report — 2026-12-08

Study day 3.4 · 61 images pinned 2026-12-05 04:52 UTC · columns are **trivy / grype**

## Run health (last 24 h)

- Rescans: 5 of 6 expected — OK
  - 2026-12-07T18:42:01Z: 69259 findings, 0 scan errors; trivy DB 2026-12-07T13:03, grype DB 2026-12-07T06:29
  - 2026-12-08T00:14:04Z: 69259 findings, 0 scan errors; trivy DB 2026-12-07T13:03, grype DB 2026-12-07T06:29
  - 2026-12-08T04:42:15Z: 69259 findings, 0 scan errors; trivy DB 2026-12-07T13:03, grype DB 2026-12-07T06:29
  - 2026-12-08T08:41:52Z: 68713 findings, 0 scan errors; trivy DB 2026-12-07T13:03, grype DB 2026-12-08T06:21
  - 2026-12-08T12:42:07Z: 68713 findings, 0 scan errors; trivy DB 2026-12-07T13:03, grype DB 2026-12-08T06:21

## Findings on unchanged images

| | day 0 | 24 h ago | now |
|---|---|---|---|
| all findings | 42060 / 24667 | 42473 / 24571 | 44688 / 24025 |
| critical/high with fix | 1927 / 1580 | 1951 / 1948 | 2839 / 1961 |
| in language packages | 776 / 1176 | 784 / 1187 | 784 / 1197 |

- New since day 0: 2659 / 348 (critical/high with fix: 38 / 28)
- New in last 24 h: 2230 / 184; no longer reported: 15 / 730

## Illustrative gate (no critical/high with a fix)

- trivy: passed at day 0 19/61, still passing 16; day-0 pass no longer true for 3 (amazonlinux-2023, perl-5.40, python-3.12)
- grype: passed at day 0 26/61, still passing 13; day-0 pass no longer true for 13 (amazonlinux-2023, debian-13, haproxy-3.0, httpd-2.4, perl-5.40, php-8.3-fpm, php-8.4-apache, python-3.12, python-3.12-slim, python-3.13-slim, ruby-3.4-slim, rust-1-slim)

## New in the last 24 h (top 15 by severity)

| image | scanner | id | package | sev | fix |
|---|---|---|---|---|---|
| chainguard-node | grype | CVE-2026-140242 | node-gyp 13.1.0-r2 | HIGH | 13.1.0-r3 |
| chainguard-node | grype | CVE-2026-140242 | npm-12 12.2.3-r2 | HIGH | 12.2.3-r5 |
| chainguard-node | grype | GHSA-343g-5v7x-x325 | tar 7.5.21 | HIGH | 8.0.0 |
| chainguard-node | grype | GHSA-343g-5v7x-x325 | tar 7.5.23 | HIGH | 8.0.0 |
| chainguard-node | grype | GHSA-5qxq-cgm8-6j7r | tar 7.5.21 | HIGH | 8.0.0 |
| chainguard-node | grype | GHSA-5qxq-cgm8-6j7r | tar 7.5.23 | HIGH | 8.0.0 |
| node-22-alpine | grype | GHSA-343g-5v7x-x325 | tar 7.5.22 | HIGH | 8.0.0 |
| node-22-alpine | grype | GHSA-5qxq-cgm8-6j7r | tar 7.5.22 | HIGH | 8.0.0 |
| node-22-slim | grype | GHSA-343g-5v7x-x325 | tar 7.5.22 | HIGH | 8.0.0 |
| node-22-slim | grype | GHSA-5qxq-cgm8-6j7r | tar 7.5.22 | HIGH | 8.0.0 |
| node-24 | grype | GHSA-343g-5v7x-x325 | tar 7.5.22 | HIGH | 8.0.0 |
| node-24 | grype | GHSA-5qxq-cgm8-6j7r | tar 7.5.22 | HIGH | 8.0.0 |
| almalinux-9 | grype | CVE-2026-43954 | cracklib 2.9.6-28.el9 | MEDIUM | — |
| almalinux-9 | grype | CVE-2026-43954 | cracklib-dicts 2.9.6-28.el9 | MEDIUM | — |
| chainguard-node | grype | CVE-2026-140006 | npm-12 12.2.3-r2 | MEDIUM | 12.2.3-r5 |

## Upstream tags

- Tag now points to a newer image than the pinned one: 8/61 (oraclelinux-9, python-3.13-alpine, postgres-16-alpine, mysql-8.4, traefik-v3, chainguard-static, chainguard-python, chainguard-node)
- Tag lookups failed: 0

_Automated report. Counts are computed by scripts/daily_report.py from the committed data._
