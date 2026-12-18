# Daily report — 2026-12-18

Study day 13.4 · 61 images pinned 2026-12-05 04:52 UTC · columns are **trivy / grype**

## Run health (last 24 h)

- Rescans: 5 of 6 expected — OK
  - 2026-12-17T15:04:49Z: 76076 findings, 0 scan errors; trivy DB 2026-12-17T13:12, grype DB 2026-12-17T06:19
  - 2026-12-17T19:44:52Z: 76076 findings, 0 scan errors; trivy DB 2026-12-17T13:12, grype DB 2026-12-17T06:19
  - 2026-12-17T23:38:08Z: 76076 findings, 0 scan errors; trivy DB 2026-12-17T19:10, grype DB 2026-12-17T06:19
  - 2026-12-18T05:22:25Z: 76216 findings, 0 scan errors; trivy DB 2026-12-18T01:19, grype DB 2026-12-17T06:19
  - 2026-12-18T12:45:01Z: 76287 findings, 0 scan errors; trivy DB 2026-12-18T07:06, grype DB 2026-12-18T06:20

## Findings on unchanged images

| | day 0 | 24 h ago | now |
|---|---|---|---|
| all findings | 42060 / 24667 | 49164 / 26406 | 49370 / 26917 |
| critical/high with fix | 1927 / 1580 | 3937 / 2497 | 4223 / 2623 |
| in language packages | 776 / 1176 | 905 / 1315 | 905 / 1373 |

- New since day 0: 7429 / 3297 (critical/high with fix: 1147 / 470)
- New in last 24 h: 229 / 525; no longer reported: 23 / 14

## Illustrative gate (no critical/high with a fix)

- trivy: passed at day 0 19/61, still passing 6; day-0 pass no longer true for 13 (amazonlinux-2023, chainguard-node, node-exporter, oraclelinux-9, perl-5.40, python-3.12, rabbitmq-4-management, redis-8, temurin-17-jdk, temurin-21-jre, tomcat-10.1-jdk21, ubuntu-22.04)
- grype: passed at day 0 26/61, still passing 5; day-0 pass no longer true for 21 (amazonlinux-2023, debian-13, haproxy-3.0, httpd-2.4, memcached-1.6, node-exporter, perl-5.40, php-8.3-fpm, php-8.4-apache, python-3.12, python-3.12-slim, python-3.13-slim)

## New in the last 24 h (top 15 by severity)

| image | scanner | id | package | sev | fix |
|---|---|---|---|---|---|
| almalinux-9 | grype | CVE-2026-136440 | python3-pip-wheel 21.3.1-2.el9_8 | HIGH | — |
| almalinux-9 | grype | CVE-2026-137717 | krb5-libs 1.21.1-10.el9_8.1 | HIGH | — |
| almalinux-9 | grype | CVE-2026-144715 | krb5-libs 1.21.1-10.el9_8.1 | HIGH | — |
| almalinux-9 | grype | CVE-2026-150246 | shadow-utils 2:4.9-17.el9 | HIGH | — |
| alpine-3.22 | trivy | CVE-2026-124747 | busybox 1.37.0-r20 | HIGH | 1.37.0-r24 |
| alpine-3.22 | trivy | CVE-2026-124747 | busybox-binsh 1.37.0-r20 | HIGH | 1.37.0-r24 |
| alpine-3.22 | trivy | CVE-2026-124747 | ssl_client 1.37.0-r20 | HIGH | 1.37.0-r24 |
| alpine-3.22 | grype | CVE-2026-124747 | busybox 1.37.0-r20 | HIGH | 1.37.0-r24 |
| alpine-3.22 | grype | CVE-2026-124747 | busybox-binsh 1.37.0-r20 | HIGH | 1.37.0-r24 |
| alpine-3.22 | grype | CVE-2026-124747 | ssl_client 1.37.0-r20 | HIGH | 1.37.0-r24 |
| alpine-3.22 | grype | CVE-2026-38753 | busybox 1.37.0-r20 | HIGH | 1.37.0-r23 |
| alpine-3.22 | grype | CVE-2026-38753 | busybox-binsh 1.37.0-r20 | HIGH | 1.37.0-r23 |
| alpine-3.22 | grype | CVE-2026-38753 | ssl_client 1.37.0-r20 | HIGH | 1.37.0-r23 |
| alpine-3.22 | trivy | CVE-2026-38754 | busybox 1.37.0-r20 | HIGH | 1.37.0-r22 |
| alpine-3.22 | trivy | CVE-2026-38754 | busybox-binsh 1.37.0-r20 | HIGH | 1.37.0-r22 |

## Upstream tags

- Tag now points to a newer image than the pinned one: 29/61 (ubuntu-24.04, ubuntu-22.04, amazonlinux-2023, oraclelinux-9, busybox-1.37, python-3.13-alpine, node-22-slim, node-22-alpine, node-24, php-8.3-fpm, php-8.4-apache, rust-1-slim, nginx-mainline-alpine, httpd-2.4, tomcat-10.1-jdk21)
- Tag lookups failed: 0

_Automated report. Counts are computed by scripts/daily_report.py from the committed data._
