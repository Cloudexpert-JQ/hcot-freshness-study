# Daily report — 2026-12-21

Study day 16.4 · 61 images pinned 2026-12-05 04:52 UTC · columns are **trivy / grype**

## Run health (last 24 h)

- Rescans: 5 of 6 expected — OK
  - 2026-12-20T16:42:03Z: 76812 findings, 0 scan errors; trivy DB 2026-12-20T13:09, grype DB 2026-12-20T06:18
  - 2026-12-20T22:23:23Z: 76826 findings, 0 scan errors; trivy DB 2026-12-20T19:07, grype DB 2026-12-20T06:18
  - 2026-12-21T02:03:22Z: 77024 findings, 0 scan errors; trivy DB 2026-12-21T01:14, grype DB 2026-12-20T06:18
  - 2026-12-21T06:42:14Z: 77024 findings, 0 scan errors; trivy DB 2026-12-21T01:14, grype DB 2026-12-20T06:18
  - 2026-12-21T12:42:12Z: 77222 findings, 0 scan errors; trivy DB 2026-12-21T11:02, grype DB 2026-12-21T06:26

## Findings on unchanged images

| | day 0 | 24 h ago | now |
|---|---|---|---|
| all findings | 42060 / 24667 | 49733 / 27079 | 49945 / 27277 |
| critical/high with fix | 1927 / 1580 | 4263 / 2692 | 4248 / 2693 |
| in language packages | 776 / 1176 | 905 / 1403 | 905 / 1403 |

- New since day 0: 8008 / 3679 (critical/high with fix: 1148 / 508)
- New in last 24 h: 212 / 198; no longer reported: 0 / 0

## Illustrative gate (no critical/high with a fix)

- trivy: passed at day 0 19/61, still passing 5; day-0 pass no longer true for 14 (amazonlinux-2023, chainguard-node, chainguard-python, node-exporter, oraclelinux-9, perl-5.40, python-3.12, rabbitmq-4-management, redis-8, temurin-17-jdk, temurin-21-jre, tomcat-10.1-jdk21)
- grype: passed at day 0 26/61, still passing 4; day-0 pass no longer true for 22 (amazonlinux-2023, chainguard-python, debian-13, haproxy-3.0, httpd-2.4, memcached-1.6, node-exporter, perl-5.40, php-8.3-fpm, php-8.4-apache, python-3.12, python-3.12-slim)

## New in the last 24 h (top 15 by severity)

| image | scanner | id | package | sev | fix |
|---|---|---|---|---|---|
| debian-13 | trivy | CVE-2026-156327 | libsqlite3-0 3.46.1-7+deb13u2 | UNKNOWN | — |
| debian-13 | grype | CVE-2026-156327 | libsqlite3-0 3.46.1-7+deb13u2 | UNKNOWN | — |
| debian-13 | trivy | CVE-2026-156328 | libsqlite3-0 3.46.1-7+deb13u2 | UNKNOWN | — |
| debian-13 | grype | CVE-2026-156328 | libsqlite3-0 3.46.1-7+deb13u2 | UNKNOWN | — |
| debian-13 | trivy | CVE-2026-156329 | libsqlite3-0 3.46.1-7+deb13u2 | UNKNOWN | — |
| debian-13 | grype | CVE-2026-156329 | libsqlite3-0 3.46.1-7+deb13u2 | UNKNOWN | — |
| debian-13 | trivy | CVE-2026-156330 | libsqlite3-0 3.46.1-7+deb13u2 | UNKNOWN | — |
| debian-13 | grype | CVE-2026-156330 | libsqlite3-0 3.46.1-7+deb13u2 | UNKNOWN | — |
| debian-13 | trivy | CVE-2026-156331 | libsqlite3-0 3.46.1-7+deb13u2 | UNKNOWN | — |
| debian-13 | grype | CVE-2026-156331 | libsqlite3-0 3.46.1-7+deb13u2 | UNKNOWN | — |
| debian-13 | trivy | CVE-2026-156332 | libsqlite3-0 3.46.1-7+deb13u2 | UNKNOWN | — |
| debian-13 | grype | CVE-2026-156332 | libsqlite3-0 3.46.1-7+deb13u2 | UNKNOWN | — |
| debian-13 | trivy | CVE-2026-156333 | libsqlite3-0 3.46.1-7+deb13u2 | UNKNOWN | — |
| debian-13 | grype | CVE-2026-156333 | libsqlite3-0 3.46.1-7+deb13u2 | UNKNOWN | — |
| debian-13 | trivy | CVE-2026-156334 | libsqlite3-0 3.46.1-7+deb13u2 | UNKNOWN | — |

## Upstream tags

- Tag now points to a newer image than the pinned one: 39/61 (ubuntu-24.04, ubuntu-22.04, debian-13, debian-12, debian-12-slim, amazonlinux-2023, oraclelinux-9, busybox-1.37, python-3.13-slim, python-3.12-slim, python-3.13-alpine, python-3.12, node-22-slim, node-22-alpine, node-24)
- Tag lookups failed: 0

_Automated report. Counts are computed by scripts/daily_report.py from the committed data._
