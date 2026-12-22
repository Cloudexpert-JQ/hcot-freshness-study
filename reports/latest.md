# Daily report — 2026-12-22

Study day 17.3 · 61 images pinned 2026-12-05 04:52 UTC · columns are **trivy / grype**

## Run health (last 24 h)

- Rescans: 6 of 6 expected — OK
  - 2026-12-21T12:42:12Z: 77222 findings, 0 scan errors; trivy DB 2026-12-21T11:02, grype DB 2026-12-21T06:26
  - 2026-12-21T16:42:05Z: 78365 findings, 0 scan errors; trivy DB 2026-12-21T13:07, grype DB 2026-12-21T06:26
  - 2026-12-21T20:41:59Z: 78383 findings, 0 scan errors; trivy DB 2026-12-21T19:15, grype DB 2026-12-21T06:26
  - 2026-12-22T00:42:03Z: 78383 findings, 0 scan errors; trivy DB 2026-12-21T19:15, grype DB 2026-12-21T06:26
  - 2026-12-22T04:42:19Z: 78388 findings, 0 scan errors; trivy DB 2026-12-22T01:12, grype DB 2026-12-21T06:26
  - 2026-12-22T08:42:02Z: 78435 findings, 0 scan errors; trivy DB 2026-12-22T07:12, grype DB 2026-12-22T06:20

## Findings on unchanged images

| | day 0 | 24 h ago | now |
|---|---|---|---|
| all findings | 42060 / 24667 | 49945 / 27079 | 51118 / 27317 |
| critical/high with fix | 1927 / 1580 | 4289 / 2692 | 4258 / 2711 |
| in language packages | 776 / 1176 | 905 / 1403 | 907 / 1417 |

- New since day 0: 9184 / 3722 (critical/high with fix: 1158 / 526)
- New in last 24 h: 1179 / 273; no longer reported: 6 / 35

## Illustrative gate (no critical/high with a fix)

- trivy: passed at day 0 19/61, still passing 5; day-0 pass no longer true for 14 (amazonlinux-2023, chainguard-node, chainguard-python, node-exporter, oraclelinux-9, perl-5.40, python-3.12, rabbitmq-4-management, redis-8, temurin-17-jdk, temurin-21-jre, tomcat-10.1-jdk21)
- grype: passed at day 0 26/61, still passing 4; day-0 pass no longer true for 22 (amazonlinux-2023, chainguard-python, debian-13, haproxy-3.0, httpd-2.4, memcached-1.6, node-exporter, perl-5.40, php-8.3-fpm, php-8.4-apache, python-3.12, python-3.12-slim)

## New in the last 24 h (top 15 by severity)

| image | scanner | id | package | sev | fix |
|---|---|---|---|---|---|
| node-24 | grype | CVE-2026-8926 | curl 7.88.1-10+deb12u15 | CRITICAL | — |
| node-24 | grype | CVE-2026-8926 | libcurl3-gnutls 7.88.1-10+deb12u15 | CRITICAL | — |
| node-24 | grype | CVE-2026-8926 | libcurl4 7.88.1-10+deb12u15 | CRITICAL | — |
| node-24 | grype | CVE-2026-8926 | libcurl4-openssl-dev 7.88.1-10+deb12u15 | CRITICAL | — |
| tomcat-10.1-jdk21 | grype | CVE-2026-135281 | tomcat-coyote 10.1.62 | CRITICAL | 9.0.125,10.1.63,11.0.30 |
| tomcat-10.1-jdk21 | grype | CVE-2026-135329 | tomcat-coyote 10.1.62 | CRITICAL | 9.0.125,10.1.63,11.0.30 |
| tomcat-10.1-jdk21 | grype | CVE-2026-136767 | tomcat-coyote 10.1.62 | CRITICAL | 9.0.125,10.1.63,11.0.30 |
| tomcat-10.1-jdk21 | grype | CVE-2026-136989 | tomcat-coyote 10.1.62 | CRITICAL | 9.0.125,10.1.63,11.0.30 |
| tomcat-10.1-jdk21 | grype | CVE-2026-94232 | tomcat-coyote 10.1.62 | CRITICAL | 9.0.125,10.1.63,11.0.30 |
| almalinux-9 | grype | CVE-2026-144713 | krb5-libs 1.21.1-10.el9_8.1 | HIGH | — |
| almalinux-9 | grype | CVE-2026-146838 | glibc 2.34-290.el9_9 | HIGH | 0:2.34-290.el9_9.3 |
| almalinux-9 | grype | CVE-2026-146838 | glibc-common 2.34-290.el9_9 | HIGH | 0:2.34-290.el9_9.3 |
| almalinux-9 | grype | CVE-2026-146838 | glibc-minimal-langpack 2.34-290.el9_9 | HIGH | 0:2.34-290.el9_9.3 |
| chainguard-node | grype | GHSA-fc4x-77cm-c82f | promzard 4.0.0 | HIGH | — |
| memcached-1.6 | grype | CVE-2026-151645 | memcached 1.6.46 | HIGH | 1.6.47 |

## Upstream tags

- Tag now points to a newer image than the pinned one: 39/61 (ubuntu-24.04, ubuntu-22.04, debian-13, debian-12, debian-12-slim, amazonlinux-2023, oraclelinux-9, busybox-1.37, python-3.13-slim, python-3.12-slim, python-3.13-alpine, python-3.12, node-22-slim, node-22-alpine, node-24)
- Tag lookups failed: 0

_Automated report. Counts are computed by scripts/daily_report.py from the committed data._
