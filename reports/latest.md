# Daily report — 2026-12-23

Study day 18.4 · 61 images pinned 2026-12-05 04:52 UTC · columns are **trivy / grype**

## Run health (last 24 h)

- Rescans: 5 of 6 expected — OK
  - 2026-12-22T16:42:37Z: 78443 findings, 0 scan errors; trivy DB 2026-12-22T13:16, grype DB 2026-12-22T06:20
  - 2026-12-22T21:57:34Z: 81847 findings, 0 scan errors; trivy DB 2026-12-22T19:13, grype DB 2026-12-22T06:20
  - 2026-12-23T02:20:03Z: 81847 findings, 0 scan errors; trivy DB 2026-12-22T19:13, grype DB 2026-12-22T06:20
  - 2026-12-23T08:42:07Z: 82190 findings, 0 scan errors; trivy DB 2026-12-23T07:13, grype DB 2026-12-23T06:20
  - 2026-12-23T12:42:14Z: 82190 findings, 0 scan errors; trivy DB 2026-12-23T07:13, grype DB 2026-12-23T06:20

## Findings on unchanged images

| | day 0 | 24 h ago | now |
|---|---|---|---|
| all findings | 42060 / 24667 | 51118 / 27317 | 54691 / 27499 |
| critical/high with fix | 1927 / 1580 | 4258 / 2711 | 4289 / 2730 |
| in language packages | 776 / 1176 | 907 / 1417 | 910 / 1422 |

- New since day 0: 12757 / 3906 (critical/high with fix: 1188 / 545)
- New in last 24 h: 3573 / 184; no longer reported: 0 / 2

## Illustrative gate (no critical/high with a fix)

- trivy: passed at day 0 19/61, still passing 5; day-0 pass no longer true for 14 (amazonlinux-2023, chainguard-node, chainguard-python, node-exporter, oraclelinux-9, perl-5.40, python-3.12, rabbitmq-4-management, redis-8, temurin-17-jdk, temurin-21-jre, tomcat-10.1-jdk21)
- grype: passed at day 0 26/61, still passing 4; day-0 pass no longer true for 22 (amazonlinux-2023, chainguard-python, debian-13, haproxy-3.0, httpd-2.4, memcached-1.6, node-exporter, perl-5.40, php-8.3-fpm, php-8.4-apache, python-3.12, python-3.12-slim)

## New in the last 24 h (top 15 by severity)

| image | scanner | id | package | sev | fix |
|---|---|---|---|---|---|
| tomcat-10.1-jdk21 | grype | CVE-2026-136824 | tomcat-websocket 10.1.62 | CRITICAL | 9.0.125,10.1.63,11.0.30 |
| almalinux-9 | trivy | CVE-2026-146838 | glibc 2.34-290.el9_9 | HIGH | 2.34-290.el9_9.3 |
| almalinux-9 | trivy | CVE-2026-146838 | glibc-common 2.34-290.el9_9 | HIGH | 2.34-290.el9_9.3 |
| almalinux-9 | trivy | CVE-2026-146838 | glibc-minimal-langpack 2.34-290.el9_9 | HIGH | 2.34-290.el9_9.3 |
| almalinux-9 | trivy | CVE-2026-150246 | shadow-utils 2:4.9-17.el9 | HIGH | 2:4.9-17.el9_9.1 |
| almalinux-9 | trivy | CVE-2026-154739 | sqlite-libs 3.34.1-11.el9_8 | HIGH | 3.34.1-13.el9_9 |
| almalinux-9 | trivy | CVE-2026-154740 | sqlite-libs 3.34.1-11.el9_8 | HIGH | 3.34.1-13.el9_9 |
| almalinux-9 | trivy | CVE-2026-154741 | sqlite-libs 3.34.1-11.el9_8 | HIGH | 3.34.1-13.el9_9 |
| almalinux-9 | trivy | CVE-2026-154742 | sqlite-libs 3.34.1-11.el9_8 | HIGH | 3.34.1-13.el9_9 |
| chainguard-node | grype | CVE-2026-146837 | glibc-2.44-locale-posix 2.44-r32 | HIGH | 2.44-r38 |
| chainguard-node | grype | CVE-2026-146837 | ld-linux-2.44 2.44-r32 | HIGH | 2.44-r38 |
| chainguard-node | grype | CVE-2026-146837 | libcrypt1-2.44 2.44-r32 | HIGH | 2.44-r38 |
| chainguard-python | grype | CVE-2026-146837 | glibc-2.44-locale-posix 2.44-r32 | HIGH | 2.44-r38 |
| chainguard-python | grype | CVE-2026-146837 | ld-linux-2.44 2.44-r32 | HIGH | 2.44-r38 |
| debian-13 | grype | CVE-2026-120664 | libssl3t64 3.5.9-1~deb13u1 | HIGH | — |

## Upstream tags

- Tag now points to a newer image than the pinned one: 39/61 (ubuntu-24.04, ubuntu-22.04, debian-13, debian-12, debian-12-slim, amazonlinux-2023, oraclelinux-9, busybox-1.37, python-3.13-slim, python-3.12-slim, python-3.13-alpine, python-3.12, node-22-slim, node-22-alpine, node-24)
- Tag lookups failed: 0

_Automated report. Counts are computed by scripts/daily_report.py from the committed data._
