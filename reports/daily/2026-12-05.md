# Daily report — 2026-12-05

Study day 0.7 · 61 images pinned 2026-12-05 04:52 UTC · columns are **trivy / grype**

## Run health (last 24 h)

- Rescans: 3 of 4 expected — OK
  - 2026-12-05T05:12:54Z: 66727 findings, 0 scan errors; trivy DB 2026-12-05T01:01, grype DB 2026-12-04T06:21
  - 2026-12-05T16:04:27Z: 66830 findings, 0 scan errors; trivy DB 2026-12-05T13:13, grype DB 2026-12-05T06:20
  - 2026-12-05T17:13:57Z: 66830 findings, 0 scan errors; trivy DB 2026-12-05T13:13, grype DB 2026-12-05T06:20

## Findings on unchanged images

| | day 0 | 24 h ago | now |
|---|---|---|---|
| all findings | 42060 / 24667 | 42060 / 24667 | 42327 / 24503 |
| critical/high with fix | 1927 / 1580 | 1927 / 1580 | 1946 / 1938 |
| in language packages | 776 / 1176 | 776 / 1176 | 776 / 1187 |

- New since day 0: 267 / 92 (critical/high with fix: 19 / 16)
- New in last 24 h: 267 / 92; no longer reported: 0 / 256

## Illustrative gate (no critical/high with a fix)

- trivy: passed at day 0 19/61, still passing 18; day-0 pass no longer true for 1 (amazonlinux-2023)
- grype: passed at day 0 26/61, still passing 15; day-0 pass no longer true for 11 (amazonlinux-2023, debian-13, haproxy-3.0, httpd-2.4, php-8.3-fpm, php-8.4-apache, python-3.12-slim, python-3.13-slim, ruby-3.4-slim, rust-1-slim, wordpress-php8.3)

## New in the last 24 h (top 15 by severity)

| image | scanner | id | package | sev | fix |
|---|---|---|---|---|---|
| almalinux-9 | grype | CVE-2026-144304 | python3-pip-wheel 21.3.1-2.el9_8 | HIGH | — |
| amazonlinux-2023 | grype | ALAS2023-2026-3525 | krb5-libs 1.21.3-8.amzn2023.0.2 | HIGH | 1.21.3-8.amzn2023.0.3 |
| amazonlinux-2023 | grype | ALAS2023-2026-3527 | gpgme 1.23.2-182.amzn2023.0.1 | HIGH | 1.23.2-183.amzn2023 |
| amazonlinux-2023 | grype | ALAS2023-2026-3527 | python3-gpg 1.23.2-182.amzn2023.0.1 | HIGH | 1.23.2-183.amzn2023 |
| amazonlinux-2023 | grype | ALAS2023-2026-3530 | python3 3.9.25-1.amzn2023.0.11 | HIGH | 3.9.25-1.amzn2023.0.12 |
| amazonlinux-2023 | grype | ALAS2023-2026-3530 | python3-libs 3.9.25-1.amzn2023.0.11 | HIGH | 3.9.25-1.amzn2023.0.12 |
| amazonlinux-2023 | grype | ALAS2023-2026-3571 | glibc 2.34-231.amzn2023.0.6 | HIGH | 2.34-231.amzn2023.0.7 |
| amazonlinux-2023 | grype | ALAS2023-2026-3571 | glibc-common 2.34-231.amzn2023.0.6 | HIGH | 2.34-231.amzn2023.0.7 |
| amazonlinux-2023 | grype | ALAS2023-2026-3571 | glibc-minimal-langpack 2.34-231.amzn2023.0.6 | HIGH | 2.34-231.amzn2023.0.7 |
| amazonlinux-2023 | grype | ALAS2023-2026-3573 | sqlite-libs 3.40.0-1.amzn2023.0.9 | HIGH | 3.40.0-1.amzn2023.0.10 |
| amazonlinux-2023 | trivy | CVE-2026-107364 | krb5-libs 1.21.3-8.amzn2023.0.2 | HIGH | 1.21.3-8.amzn2023.0.3 |
| amazonlinux-2023 | trivy | CVE-2026-112319 | krb5-libs 1.21.3-8.amzn2023.0.2 | HIGH | 1.21.3-8.amzn2023.0.3 |
| amazonlinux-2023 | trivy | CVE-2026-112320 | krb5-libs 1.21.3-8.amzn2023.0.2 | HIGH | 1.21.3-8.amzn2023.0.3 |
| amazonlinux-2023 | trivy | CVE-2026-112321 | krb5-libs 1.21.3-8.amzn2023.0.2 | HIGH | 1.21.3-8.amzn2023.0.3 |
| amazonlinux-2023 | trivy | CVE-2026-112322 | krb5-libs 1.21.3-8.amzn2023.0.2 | HIGH | 1.21.3-8.amzn2023.0.3 |

## Upstream tags

- Tag now points to a newer image than the pinned one: 0/61
- Tag lookups failed: 0

_Automated report. Counts are computed by scripts/daily_report.py from the committed data._
