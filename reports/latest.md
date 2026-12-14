# Daily report — 2026-12-14

Study day 9.4 · 61 images pinned 2026-12-05 04:52 UTC · columns are **trivy / grype**

## Run health (last 24 h)

- Rescans: 6 of 6 expected — OK
  - 2026-12-13T16:41:52Z: 71861 findings, 0 scan errors; trivy DB 2026-12-13T13:00, grype DB 2026-12-13T06:22
  - 2026-12-13T20:41:53Z: 71861 findings, 0 scan errors; trivy DB 2026-12-13T19:11, grype DB 2026-12-13T06:22
  - 2026-12-14T00:41:50Z: 71861 findings, 0 scan errors; trivy DB 2026-12-13T19:11, grype DB 2026-12-13T06:22
  - 2026-12-14T04:41:57Z: 71864 findings, 0 scan errors; trivy DB 2026-12-14T01:16, grype DB 2026-12-13T06:22
  - 2026-12-14T08:41:59Z: 71867 findings, 0 scan errors; trivy DB 2026-12-14T07:10, grype DB 2026-12-14T06:33
  - 2026-12-14T12:41:56Z: 71867 findings, 0 scan errors; trivy DB 2026-12-14T07:10, grype DB 2026-12-14T06:33

## Findings on unchanged images

| | day 0 | 24 h ago | now |
|---|---|---|---|
| all findings | 42060 / 24667 | 46309 / 25552 | 46312 / 25555 |
| critical/high with fix | 1927 / 1580 | 3617 / 2344 | 3625 / 2344 |
| in language packages | 776 / 1176 | 903 / 1313 | 903 / 1313 |

- New since day 0: 4302 / 1917 (critical/high with fix: 595 / 207)
- New in last 24 h: 3 / 3; no longer reported: 0 / 0

## Illustrative gate (no critical/high with a fix)

- trivy: passed at day 0 19/61, still passing 7; day-0 pass no longer true for 12 (amazonlinux-2023, chainguard-node, oraclelinux-9, perl-5.40, python-3.12, rabbitmq-4-management, redis-8, temurin-17-jdk, temurin-21-jre, tomcat-10.1-jdk21, ubuntu-22.04, ubuntu-24.04)
- grype: passed at day 0 26/61, still passing 6; day-0 pass no longer true for 20 (amazonlinux-2023, debian-13, haproxy-3.0, httpd-2.4, memcached-1.6, perl-5.40, php-8.3-fpm, php-8.4-apache, python-3.12, python-3.12-slim, python-3.13-slim, redis-8)

## New in the last 24 h (top 15 by severity)

| image | scanner | id | package | sev | fix |
|---|---|---|---|---|---|
| perl-5.40 | grype | CVE-2026-150718 | libraw23t64 0.21.4-2+deb13u1 | MEDIUM | — |
| python-3.12 | grype | CVE-2026-150718 | libraw23t64 0.21.4-2+deb13u1 | MEDIUM | — |
| wordpress-php8.3 | grype | CVE-2026-150718 | libraw23t64 0.21.4-2+deb13u1 | MEDIUM | — |
| perl-5.40 | trivy | CVE-2026-150718 | libraw23t64 0.21.4-2+deb13u1 | UNKNOWN | — |
| python-3.12 | trivy | CVE-2026-150718 | libraw23t64 0.21.4-2+deb13u1 | UNKNOWN | — |
| wordpress-php8.3 | trivy | CVE-2026-150718 | libraw23t64 0.21.4-2+deb13u1 | UNKNOWN | — |

## Upstream tags

- Tag now points to a newer image than the pinned one: 20/61 (amazonlinux-2023, oraclelinux-9, python-3.13-alpine, node-22-slim, node-22-alpine, node-24, nginx-mainline-alpine, httpd-2.4, tomcat-10.1-jdk21, redis-8, postgres-16-alpine, mysql-8.4, mongo-8.0, rabbitmq-4-management, traefik-v3)
- Tag lookups failed: 0

_Automated report. Counts are computed by scripts/daily_report.py from the committed data._
