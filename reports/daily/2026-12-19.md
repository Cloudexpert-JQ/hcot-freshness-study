# Daily report — 2026-12-19

Study day 14.4 · 61 images pinned 2026-12-05 04:52 UTC · columns are **trivy / grype**

## Run health (last 24 h)

- Rescans: 4 of 6 expected — **MISSING RUNS**
  - 2026-12-18T18:07:44Z: 76391 findings, 0 scan errors; trivy DB 2026-12-18T13:11, grype DB 2026-12-18T06:20
  - 2026-12-18T21:58:54Z: 76520 findings, 0 scan errors; trivy DB 2026-12-18T19:11, grype DB 2026-12-18T06:20
  - 2026-12-19T06:26:22Z: 76520 findings, 0 scan errors; trivy DB 2026-12-18T19:11, grype DB 2026-12-18T06:20
  - 2026-12-19T13:14:38Z: 76827 findings, 0 scan errors; trivy DB 2026-12-19T07:05, grype DB 2026-12-19T06:18

## Findings on unchanged images

| | day 0 | 24 h ago | now |
|---|---|---|---|
| all findings | 42060 / 24667 | 49370 / 26917 | 49746 / 27081 |
| critical/high with fix | 1927 / 1580 | 4223 / 2623 | 4251 / 2660 |
| in language packages | 776 / 1176 | 905 / 1373 | 905 / 1403 |

- New since day 0: 7805 / 3479 (critical/high with fix: 1171 / 507)
- New in last 24 h: 376 / 186; no longer reported: 0 / 22

## Illustrative gate (no critical/high with a fix)

- trivy: passed at day 0 19/61, still passing 5; day-0 pass no longer true for 14 (amazonlinux-2023, chainguard-node, chainguard-python, node-exporter, oraclelinux-9, perl-5.40, python-3.12, rabbitmq-4-management, redis-8, temurin-17-jdk, temurin-21-jre, tomcat-10.1-jdk21)
- grype: passed at day 0 26/61, still passing 4; day-0 pass no longer true for 22 (amazonlinux-2023, chainguard-python, debian-13, haproxy-3.0, httpd-2.4, memcached-1.6, node-exporter, perl-5.40, php-8.3-fpm, php-8.4-apache, python-3.12, python-3.12-slim)

## New in the last 24 h (top 15 by severity)

| image | scanner | id | package | sev | fix |
|---|---|---|---|---|---|
| chainguard-node | grype | CVE-2026-143945 | nodejs-26 26.14.0-r0 | CRITICAL | 26.15.1-r0 |
| httpd-2.4 | grype | CVE-2026-130807 | httpd 2.4.71 | CRITICAL | 2.4.72 |
| httpd-2.4 | grype | CVE-2026-137827 | httpd 2.4.71 | CRITICAL | 2.4.72 |
| rabbitmq-4-management | grype | CVE-2026-128875 | erlang 29.1.3 | CRITICAL | 15.0,15.2.7.16,16.4.0.9,17.1.3,27.0,27.3.4.21,28.5.0.10,29.2 |
| almalinux-9 | grype | CVE-2026-154739 | sqlite-libs 3.34.1-11.el9_8 | HIGH | — |
| almalinux-9 | grype | CVE-2026-154740 | sqlite-libs 3.34.1-11.el9_8 | HIGH | — |
| chainguard-node | trivy | CVE-2026-136270 | glibc-2.44 2.44-r32 | HIGH | 2.44-r34 |
| chainguard-node | trivy | CVE-2026-136270 | glibc-2.44-locale-posix 2.44-r32 | HIGH | 2.44-r34 |
| chainguard-node | trivy | CVE-2026-136270 | ld-linux-2.44 2.44-r32 | HIGH | 2.44-r34 |
| chainguard-node | trivy | CVE-2026-136270 | libcrypt1-2.44 2.44-r32 | HIGH | 2.44-r34 |
| chainguard-node | grype | CVE-2026-136270 | glibc-2.44-locale-posix 2.44-r32 | HIGH | 2.44-r34 |
| chainguard-node | grype | CVE-2026-136270 | ld-linux-2.44 2.44-r32 | HIGH | 2.44-r34 |
| chainguard-node | grype | CVE-2026-136270 | libcrypt1-2.44 2.44-r32 | HIGH | 2.44-r34 |
| chainguard-node | trivy | CVE-2026-143945 | nodejs-26 26.14.0-r0 | HIGH | 26.15.1-r0 |
| chainguard-node | grype | CVE-2026-146838 | glibc-2.44-locale-posix 2.44-r32 | HIGH | 2.44-r34 |

## Upstream tags

- Tag now points to a newer image than the pinned one: 39/61 (ubuntu-24.04, ubuntu-22.04, debian-13, debian-12, debian-12-slim, amazonlinux-2023, oraclelinux-9, busybox-1.37, python-3.13-slim, python-3.12-slim, python-3.13-alpine, python-3.12, node-22-slim, node-22-alpine, node-24)
- Tag lookups failed: 0

_Automated report. Counts are computed by scripts/daily_report.py from the committed data._
