# Daily report — 2026-12-26

Study day 21.4 · 61 images pinned 2026-12-05 04:52 UTC · columns are **trivy / grype**

## Run health (last 24 h)

- Rescans: 5 of 6 expected — OK
  - 2026-12-25T16:42:07Z: 82943 findings, 0 scan errors; trivy DB 2026-12-25T13:08, grype DB 2026-12-25T06:20
  - 2026-12-25T20:41:59Z: 82943 findings, 0 scan errors; trivy DB 2026-12-25T19:14, grype DB 2026-12-25T06:20
  - 2026-12-26T00:42:04Z: 82943 findings, 0 scan errors; trivy DB 2026-12-25T19:14, grype DB 2026-12-25T06:20
  - 2026-12-26T06:45:17Z: 82956 findings, 0 scan errors; trivy DB 2026-12-26T01:21, grype DB 2026-12-25T06:20
  - 2026-12-26T10:42:01Z: 83325 findings, 0 scan errors; trivy DB 2026-12-26T07:15, grype DB 2026-12-26T06:18

## Findings on unchanged images

| | day 0 | 24 h ago | now |
|---|---|---|---|
| all findings | 42060 / 24667 | 55161 / 27778 | 55178 / 28147 |
| critical/high with fix | 1927 / 1580 | 4292 / 2779 | 4295 / 2779 |
| in language packages | 776 / 1176 | 914 / 1512 | 914 / 1512 |

- New since day 0: 13274 / 4583 (critical/high with fix: 1196 / 594)
- New in last 24 h: 17 / 369; no longer reported: 0 / 0

## Illustrative gate (no critical/high with a fix)

- trivy: passed at day 0 19/61, still passing 5; day-0 pass no longer true for 14 (amazonlinux-2023, chainguard-node, chainguard-python, node-exporter, oraclelinux-9, perl-5.40, python-3.12, rabbitmq-4-management, redis-8, temurin-17-jdk, temurin-21-jre, tomcat-10.1-jdk21)
- grype: passed at day 0 26/61, still passing 4; day-0 pass no longer true for 22 (amazonlinux-2023, chainguard-python, debian-13, haproxy-3.0, httpd-2.4, memcached-1.6, node-exporter, perl-5.40, php-8.3-fpm, php-8.4-apache, python-3.12, python-3.12-slim)

## New in the last 24 h (top 15 by severity)

| image | scanner | id | package | sev | fix |
|---|---|---|---|---|---|
| debian-13 | grype | CVE-2026-159452 | libsqlite3-0 3.46.1-7+deb13u2 | HIGH | — |
| distroless-python3 | grype | CVE-2026-159452 | libsqlite3-0 3.40.1-2+deb12u2 | HIGH | — |
| dotnet-aspnet-8.0 | grype | CVE-2026-137326 | libicu72 72.1-3+deb12u1 | HIGH | — |
| dotnet-runtime-9.0 | grype | CVE-2026-137326 | libicu72 72.1-3+deb12u1 | HIGH | — |
| golang-1.24 | grype | CVE-2026-159452 | libsqlite3-0 3.46.1-7 | HIGH | — |
| haproxy-3.0 | grype | CVE-2026-159452 | libsqlite3-0 3.46.1-7+deb13u2 | HIGH | — |
| httpd-2.4 | grype | CVE-2026-159452 | libsqlite3-0 3.46.1-7+deb13u2 | HIGH | — |
| memcached-1.6 | grype | CVE-2026-159452 | libsqlite3-0 3.46.1-7+deb13u2 | HIGH | — |
| nginx-1.28 | grype | CVE-2026-159452 | libsqlite3-0 3.46.1-7+deb13u1 | HIGH | — |
| node-24 | grype | CVE-2026-137326 | icu-devtools 72.1-3+deb12u1 | HIGH | — |
| node-24 | grype | CVE-2026-137326 | libicu-dev 72.1-3+deb12u1 | HIGH | — |
| node-24 | grype | CVE-2026-137326 | libicu72 72.1-3+deb12u1 | HIGH | — |
| node-24 | grype | CVE-2026-159452 | libsqlite3-0 3.40.1-2+deb12u2 | HIGH | — |
| node-24 | grype | CVE-2026-159452 | libsqlite3-dev 3.40.1-2+deb12u2 | HIGH | — |
| perl-5.40 | grype | CVE-2026-137326 | icu-devtools 76.1-4 | HIGH | — |

## Upstream tags

- Tag now points to a newer image than the pinned one: 39/61 (ubuntu-24.04, ubuntu-22.04, debian-13, debian-12, debian-12-slim, amazonlinux-2023, oraclelinux-9, busybox-1.37, python-3.13-slim, python-3.12-slim, python-3.13-alpine, python-3.12, node-22-slim, node-22-alpine, node-24)
- Tag lookups failed: 0

_Automated report. Counts are computed by scripts/daily_report.py from the committed data._
