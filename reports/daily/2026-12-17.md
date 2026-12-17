# Daily report — 2026-12-17

Study day 12.4 · 61 images pinned 2026-12-05 04:52 UTC · columns are **trivy / grype**

## Run health (last 24 h)

- Rescans: 4 of 6 expected — **MISSING RUNS**
  - 2026-12-16T18:56:50Z: 73595 findings, 0 scan errors; trivy DB 2026-12-16T13:30, grype DB 2026-12-16T06:19
  - 2026-12-17T00:57:05Z: 75544 findings, 0 scan errors; trivy DB 2026-12-16T19:08, grype DB 2026-12-16T06:19
  - 2026-12-17T07:18:29Z: 75570 findings, 0 scan errors; trivy DB 2026-12-17T01:08, grype DB 2026-12-16T06:19
  - 2026-12-17T15:04:49Z: 76076 findings, 0 scan errors; trivy DB 2026-12-17T13:12, grype DB 2026-12-17T06:19

## Findings on unchanged images

| | day 0 | 24 h ago | now |
|---|---|---|---|
| all findings | 42060 / 24667 | 47157 / 26406 | 49206 / 26870 |
| critical/high with fix | 1927 / 1580 | 3630 / 2497 | 4104 / 2559 |
| in language packages | 776 / 1176 | 905 / 1315 | 905 / 1373 |

- New since day 0: 7246 / 3239 (critical/high with fix: 1020 / 409)
- New in last 24 h: 2049 / 467; no longer reported: 0 / 3

## Illustrative gate (no critical/high with a fix)

- trivy: passed at day 0 19/61, still passing 6; day-0 pass no longer true for 13 (amazonlinux-2023, chainguard-node, node-exporter, oraclelinux-9, perl-5.40, python-3.12, rabbitmq-4-management, redis-8, temurin-17-jdk, temurin-21-jre, tomcat-10.1-jdk21, ubuntu-22.04)
- grype: passed at day 0 26/61, still passing 5; day-0 pass no longer true for 21 (amazonlinux-2023, debian-13, haproxy-3.0, httpd-2.4, memcached-1.6, node-exporter, perl-5.40, php-8.3-fpm, php-8.4-apache, python-3.12, python-3.12-slim, python-3.13-slim)

## New in the last 24 h (top 15 by severity)

| image | scanner | id | package | sev | fix |
|---|---|---|---|---|---|
| golang-1.24 | trivy | CVE-2026-146213 | linux-libc-dev 6.12.63-1 | CRITICAL | 6.12.122-1 |
| node-24 | trivy | CVE-2026-146213 | linux-libc-dev 6.1.192-3 | CRITICAL | 6.1.195-1 |
| perl-5.40 | trivy | CVE-2026-146213 | linux-libc-dev 6.12.118-1 | CRITICAL | 6.12.122-1 |
| php-8.3-fpm | trivy | CVE-2026-146213 | linux-libc-dev 6.12.118-1 | CRITICAL | 6.12.122-1 |
| php-8.4-apache | trivy | CVE-2026-146213 | linux-libc-dev 6.12.118-1 | CRITICAL | 6.12.122-1 |
| python-3.12 | trivy | CVE-2026-146213 | linux-libc-dev 6.12.118-1 | CRITICAL | 6.12.122-1 |
| rust-1-slim | trivy | CVE-2026-146213 | linux-libc-dev 6.12.118-1 | CRITICAL | 6.12.122-1 |
| wordpress-php8.3 | trivy | CVE-2026-146213 | linux-libc-dev 6.12.118-1 | CRITICAL | 6.12.122-1 |
| almalinux-9 | trivy | CVE-2026-128241 | expat 2.5.0-9.el9_9.4 | HIGH | 2.5.0-9.el9_9.11 |
| almalinux-9 | grype | CVE-2026-136440 | python3-pip-wheel 21.3.1-2.el9_8 | HIGH | — |
| almalinux-9 | grype | CVE-2026-137717 | krb5-libs 1.21.1-10.el9_8.1 | HIGH | — |
| almalinux-9 | trivy | CVE-2026-137992 | expat 2.5.0-9.el9_9.4 | HIGH | 2.5.0-9.el9_9.11 |
| almalinux-9 | grype | CVE-2026-150246 | shadow-utils 2:4.9-17.el9 | HIGH | — |
| alpine-3.22 | grype | CVE-2026-38753 | busybox 1.37.0-r20 | HIGH | 1.37.0-r23 |
| alpine-3.22 | grype | CVE-2026-38753 | busybox-binsh 1.37.0-r20 | HIGH | 1.37.0-r23 |

## Upstream tags

- Tag now points to a newer image than the pinned one: 26/61 (ubuntu-24.04, ubuntu-22.04, amazonlinux-2023, oraclelinux-9, busybox-1.37, python-3.13-alpine, node-22-slim, node-22-alpine, node-24, nginx-mainline-alpine, httpd-2.4, tomcat-10.1-jdk21, redis-8, postgres-17, postgres-16-alpine)
- Tag lookups failed: 0

_Automated report. Counts are computed by scripts/daily_report.py from the committed data._
