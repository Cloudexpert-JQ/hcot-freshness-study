# Daily report — 2026-12-20

Study day 15.4 · 61 images pinned 2026-12-05 04:52 UTC · columns are **trivy / grype**

## Run health (last 24 h)

- Rescans: 5 of 6 expected — OK
  - 2026-12-19T17:40:10Z: 76827 findings, 0 scan errors; trivy DB 2026-12-19T13:11, grype DB 2026-12-19T06:18
  - 2026-12-19T22:42:15Z: 76817 findings, 0 scan errors; trivy DB 2026-12-19T19:08, grype DB 2026-12-19T06:18
  - 2026-12-20T02:42:04Z: 76814 findings, 0 scan errors; trivy DB 2026-12-20T01:19, grype DB 2026-12-19T06:18
  - 2026-12-20T06:42:14Z: 76814 findings, 0 scan errors; trivy DB 2026-12-20T01:19, grype DB 2026-12-19T06:18
  - 2026-12-20T12:42:32Z: 76812 findings, 0 scan errors; trivy DB 2026-12-20T07:12, grype DB 2026-12-20T06:18

## Findings on unchanged images

| | day 0 | 24 h ago | now |
|---|---|---|---|
| all findings | 42060 / 24667 | 49746 / 27081 | 49733 / 27079 |
| critical/high with fix | 1927 / 1580 | 4251 / 2660 | 4263 / 2692 |
| in language packages | 776 / 1176 | 905 / 1403 | 905 / 1403 |

- New since day 0: 7796 / 3481 (critical/high with fix: 1172 / 507)
- New in last 24 h: 1 / 2; no longer reported: 14 / 4

## Illustrative gate (no critical/high with a fix)

- trivy: passed at day 0 19/61, still passing 5; day-0 pass no longer true for 14 (amazonlinux-2023, chainguard-node, chainguard-python, node-exporter, oraclelinux-9, perl-5.40, python-3.12, rabbitmq-4-management, redis-8, temurin-17-jdk, temurin-21-jre, tomcat-10.1-jdk21)
- grype: passed at day 0 26/61, still passing 4; day-0 pass no longer true for 22 (amazonlinux-2023, chainguard-python, debian-13, haproxy-3.0, httpd-2.4, memcached-1.6, node-exporter, perl-5.40, php-8.3-fpm, php-8.4-apache, python-3.12, python-3.12-slim)

## New in the last 24 h (top 15 by severity)

| image | scanner | id | package | sev | fix |
|---|---|---|---|---|---|
| amazonlinux-2023 | grype | ALAS2023-2026-3657 | expat 2.8.3-1.amzn2023.0.1 | MEDIUM | 2.11.0-1.amzn2023.0.2 |
| postgres-16-alpine | trivy | CVE-2026-155441 | krb5-libs 1.22.3-r0 | UNKNOWN | 1.22.5-r0 |
| postgres-16-alpine | grype | CVE-2026-155441 | krb5-libs 1.22.3-r0 | UNKNOWN | 1.22.5-r0 |

## Upstream tags

- Tag now points to a newer image than the pinned one: 39/61 (ubuntu-24.04, ubuntu-22.04, debian-13, debian-12, debian-12-slim, amazonlinux-2023, oraclelinux-9, busybox-1.37, python-3.13-slim, python-3.12-slim, python-3.13-alpine, python-3.12, node-22-slim, node-22-alpine, node-24)
- Tag lookups failed: 0

_Automated report. Counts are computed by scripts/daily_report.py from the committed data._
