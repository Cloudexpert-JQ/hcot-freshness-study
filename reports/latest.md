# Daily report — 2026-12-07

Study day 2.3 · 61 images pinned 2026-12-05 04:52 UTC · columns are **trivy / grype**

## Run health (last 24 h)

- Rescans: 5 of 6 expected — OK
  - 2026-12-06T13:29:26Z: 66872 findings, 0 scan errors; trivy DB 2026-12-06T07:04, grype DB 2026-12-06T06:20
  - 2026-12-06T17:57:35Z: 66986 findings, 0 scan errors; trivy DB 2026-12-06T13:05, grype DB 2026-12-06T06:20
  - 2026-12-06T22:00:51Z: 67000 findings, 0 scan errors; trivy DB 2026-12-06T18:54, grype DB 2026-12-06T06:20
  - 2026-12-07T04:16:21Z: 67006 findings, 0 scan errors; trivy DB 2026-12-07T01:06, grype DB 2026-12-06T06:20
  - 2026-12-07T12:42:05Z: 67044 findings, 0 scan errors; trivy DB 2026-12-07T07:04, grype DB 2026-12-07T06:29

## Findings on unchanged images

| | day 0 | 24 h ago | now |
|---|---|---|---|
| all findings | 42060 / 24667 | 42327 / 24503 | 42473 / 24571 |
| critical/high with fix | 1927 / 1580 | 1946 / 1938 | 1951 / 1948 |
| in language packages | 776 / 1176 | 776 / 1187 | 784 / 1187 |

- New since day 0: 429 / 176 (critical/high with fix: 24 / 16)
- New in last 24 h: 162 / 84; no longer reported: 16 / 16

## Illustrative gate (no critical/high with a fix)

- trivy: passed at day 0 19/61, still passing 18; day-0 pass no longer true for 1 (amazonlinux-2023)
- grype: passed at day 0 26/61, still passing 13; day-0 pass no longer true for 13 (amazonlinux-2023, debian-13, haproxy-3.0, httpd-2.4, perl-5.40, php-8.3-fpm, php-8.4-apache, python-3.12, python-3.12-slim, python-3.13-slim, ruby-3.4-slim, rust-1-slim)

## New in the last 24 h (top 15 by severity)

| image | scanner | id | package | sev | fix |
|---|---|---|---|---|---|
| almalinux-9 | grype | CVE-2026-107494 | openssl 1:3.5.9-1.el9_9 | HIGH | — |
| almalinux-9 | grype | CVE-2026-107494 | openssl-fips-provider 1:3.5.9-1.el9_9 | HIGH | — |
| almalinux-9 | grype | CVE-2026-107494 | openssl-libs 1:3.5.9-1.el9_9 | HIGH | — |
| almalinux-9 | grype | CVE-2026-124709 | openssl 1:3.5.9-1.el9_9 | HIGH | — |
| almalinux-9 | grype | CVE-2026-124709 | openssl-fips-provider 1:3.5.9-1.el9_9 | HIGH | — |
| almalinux-9 | grype | CVE-2026-124709 | openssl-libs 1:3.5.9-1.el9_9 | HIGH | — |
| node-22-alpine | trivy | CVE-2026-137197 | cross-spawn 7.0.6 | HIGH | 7.1.1, 6.0.8 |
| node-22-alpine | trivy | CVE-2026-140229 | tar 7.5.22 | HIGH | 8.0.0 |
| node-22-slim | trivy | CVE-2026-137197 | cross-spawn 7.0.6 | HIGH | 7.1.1, 6.0.8 |
| node-22-slim | trivy | CVE-2026-140229 | tar 7.5.22 | HIGH | 8.0.0 |
| node-24 | trivy | CVE-2026-139082 | linux-libc-dev 6.1.192-3 | HIGH | — |
| node-24 | trivy | CVE-2026-140229 | tar 7.5.22 | HIGH | 8.0.0 |
| almalinux-9 | grype | CVE-2026-121482 | openssl 1:3.5.9-1.el9_9 | MEDIUM | — |
| almalinux-9 | grype | CVE-2026-121482 | openssl-fips-provider 1:3.5.9-1.el9_9 | MEDIUM | — |
| almalinux-9 | grype | CVE-2026-121482 | openssl-libs 1:3.5.9-1.el9_9 | MEDIUM | — |

## Upstream tags

- Tag now points to a newer image than the pinned one: 2/61 (chainguard-python, chainguard-node)
- Tag lookups failed: 0

_Automated report. Counts are computed by scripts/daily_report.py from the committed data._
