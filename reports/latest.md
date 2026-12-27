# Daily report — 2026-12-27

Study day 22.4 · 61 images pinned 2026-12-05 04:52 UTC · columns are **trivy / grype**

## Run health (last 24 h)

- Rescans: 6 of 6 expected — OK
  - 2026-12-26T14:42:16Z: 83325 findings, 0 scan errors; trivy DB 2026-12-26T13:10, grype DB 2026-12-26T06:18
  - 2026-12-26T20:42:18Z: 83325 findings, 0 scan errors; trivy DB 2026-12-26T19:10, grype DB 2026-12-26T06:18
  - 2026-12-27T00:42:25Z: 83325 findings, 0 scan errors; trivy DB 2026-12-26T19:10, grype DB 2026-12-26T06:18
  - 2026-12-27T04:42:09Z: 83325 findings, 0 scan errors; trivy DB 2026-12-27T01:17, grype DB 2026-12-26T06:18
  - 2026-12-27T08:42:38Z: 83326 findings, 0 scan errors; trivy DB 2026-12-27T07:16, grype DB 2026-12-27T06:18
  - 2026-12-27T12:42:23Z: 83326 findings, 0 scan errors; trivy DB 2026-12-27T07:16, grype DB 2026-12-27T06:18

## Findings on unchanged images

| | day 0 | 24 h ago | now |
|---|---|---|---|
| all findings | 42060 / 24667 | 55178 / 28147 | 55178 / 28148 |
| critical/high with fix | 1927 / 1580 | 4295 / 2779 | 4295 / 2779 |
| in language packages | 776 / 1176 | 914 / 1512 | 914 / 1512 |

- New since day 0: 13274 / 4584 (critical/high with fix: 1196 / 594)
- New in last 24 h: 0 / 1; no longer reported: 0 / 0

## Illustrative gate (no critical/high with a fix)

- trivy: passed at day 0 19/61, still passing 5; day-0 pass no longer true for 14 (amazonlinux-2023, chainguard-node, chainguard-python, node-exporter, oraclelinux-9, perl-5.40, python-3.12, rabbitmq-4-management, redis-8, temurin-17-jdk, temurin-21-jre, tomcat-10.1-jdk21)
- grype: passed at day 0 26/61, still passing 4; day-0 pass no longer true for 22 (amazonlinux-2023, chainguard-python, debian-13, haproxy-3.0, httpd-2.4, memcached-1.6, node-exporter, perl-5.40, php-8.3-fpm, php-8.4-apache, python-3.12, python-3.12-slim)

## New in the last 24 h (top 15 by severity)

| image | scanner | id | package | sev | fix |
|---|---|---|---|---|---|
| almalinux-9 | grype | CVE-2026-155333 | vim-minimal 2:8.2.2637-43.el9_9 | HIGH | — |

## Upstream tags

- Tag now points to a newer image than the pinned one: 39/61 (ubuntu-24.04, ubuntu-22.04, debian-13, debian-12, debian-12-slim, amazonlinux-2023, oraclelinux-9, busybox-1.37, python-3.13-slim, python-3.12-slim, python-3.13-alpine, python-3.12, node-22-slim, node-22-alpine, node-24)
- Tag lookups failed: 0

_Automated report. Counts are computed by scripts/daily_report.py from the committed data._
