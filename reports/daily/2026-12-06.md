# Daily report — 2026-12-06

Study day 1.5 · 61 images pinned 2026-12-05 04:52 UTC · columns are **trivy / grype**

## Run health (last 24 h)

- Rescans: 4 of 6 expected — **MISSING RUNS**
  - 2026-12-05T16:04:27Z: 66830 findings, 0 scan errors; trivy DB 2026-12-05T13:13, grype DB 2026-12-05T06:20
  - 2026-12-05T17:13:57Z: 66830 findings, 0 scan errors; trivy DB 2026-12-05T13:13, grype DB 2026-12-05T06:20
  - 2026-12-06T01:41:26Z: 66830 findings, 0 scan errors; trivy DB 2026-12-05T19:07, grype DB 2026-12-05T06:20
  - 2026-12-06T13:29:26Z: 66872 findings, 0 scan errors; trivy DB 2026-12-06T07:04, grype DB 2026-12-06T06:20

## Findings on unchanged images

| | day 0 | 24 h ago | now |
|---|---|---|---|
| all findings | 42060 / 24667 | 42060 / 24667 | 42339 / 24533 |
| critical/high with fix | 1927 / 1580 | 1927 / 1580 | 1951 / 1944 |
| in language packages | 776 / 1176 | 776 / 1176 | 784 / 1187 |

- New since day 0: 279 / 122 (critical/high with fix: 24 / 16)
- New in last 24 h: 279 / 122; no longer reported: 0 / 256

## Illustrative gate (no critical/high with a fix)

- trivy: passed at day 0 19/61, still passing 18; day-0 pass no longer true for 1 (amazonlinux-2023)
- grype: passed at day 0 26/61, still passing 15; day-0 pass no longer true for 11 (amazonlinux-2023, debian-13, haproxy-3.0, httpd-2.4, php-8.3-fpm, php-8.4-apache, python-3.12-slim, python-3.13-slim, ruby-3.4-slim, rust-1-slim, wordpress-php8.3)

## New in the last 24 h (top 15 by severity)

| image | scanner | id | package | sev | fix |
|---|---|---|---|---|---|
| almalinux-9 | grype | CVE-2026-107494 | openssl 1:3.5.9-1.el9_9 | HIGH | — |
| almalinux-9 | grype | CVE-2026-107494 | openssl-fips-provider 1:3.5.9-1.el9_9 | HIGH | — |
| almalinux-9 | grype | CVE-2026-107494 | openssl-libs 1:3.5.9-1.el9_9 | HIGH | — |
| almalinux-9 | grype | CVE-2026-124709 | openssl 1:3.5.9-1.el9_9 | HIGH | — |
| almalinux-9 | grype | CVE-2026-124709 | openssl-fips-provider 1:3.5.9-1.el9_9 | HIGH | — |
| almalinux-9 | grype | CVE-2026-124709 | openssl-libs 1:3.5.9-1.el9_9 | HIGH | — |
| almalinux-9 | grype | CVE-2026-144304 | python3-pip-wheel 21.3.1-2.el9_8 | HIGH | — |
| amazonlinux-2023 | grype | ALAS2023-2026-3525 | krb5-libs 1.21.3-8.amzn2023.0.2 | HIGH | 1.21.3-8.amzn2023.0.3 |
| amazonlinux-2023 | grype | ALAS2023-2026-3527 | gpgme 1.23.2-182.amzn2023.0.1 | HIGH | 1.23.2-183.amzn2023 |
| amazonlinux-2023 | grype | ALAS2023-2026-3527 | python3-gpg 1.23.2-182.amzn2023.0.1 | HIGH | 1.23.2-183.amzn2023 |
| amazonlinux-2023 | grype | ALAS2023-2026-3530 | python3 3.9.25-1.amzn2023.0.11 | HIGH | 3.9.25-1.amzn2023.0.12 |
| amazonlinux-2023 | grype | ALAS2023-2026-3530 | python3-libs 3.9.25-1.amzn2023.0.11 | HIGH | 3.9.25-1.amzn2023.0.12 |
| amazonlinux-2023 | grype | ALAS2023-2026-3571 | glibc 2.34-231.amzn2023.0.6 | HIGH | 2.34-231.amzn2023.0.7 |
| amazonlinux-2023 | grype | ALAS2023-2026-3571 | glibc-common 2.34-231.amzn2023.0.6 | HIGH | 2.34-231.amzn2023.0.7 |
| amazonlinux-2023 | grype | ALAS2023-2026-3571 | glibc-minimal-langpack 2.34-231.amzn2023.0.6 | HIGH | 2.34-231.amzn2023.0.7 |

## Upstream tags

- Tag now points to a newer image than the pinned one: 1/61 (chainguard-python)
- Tag lookups failed: 0

_Automated report. Counts are computed by scripts/daily_report.py from the committed data._
