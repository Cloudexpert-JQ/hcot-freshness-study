# Daily report — 2026-12-11

Study day 6.4 · 61 images pinned 2026-12-05 04:52 UTC · columns are **trivy / grype**

## Run health (last 24 h)

- Rescans: 5 of 6 expected — OK
  - 2026-12-10T16:41:54Z: 70700 findings, 0 scan errors; trivy DB 2026-12-10T13:11, grype DB 2026-12-10T06:26
  - 2026-12-10T20:42:01Z: 70754 findings, 0 scan errors; trivy DB 2026-12-10T19:09, grype DB 2026-12-10T06:26
  - 2026-12-11T00:41:54Z: 70754 findings, 0 scan errors; trivy DB 2026-12-10T19:09, grype DB 2026-12-10T06:26
  - 2026-12-11T06:42:02Z: 70753 findings, 0 scan errors; trivy DB 2026-12-11T01:20, grype DB 2026-12-10T06:26
  - 2026-12-11T10:41:56Z: 71135 findings, 0 scan errors; trivy DB 2026-12-11T07:12, grype DB 2026-12-11T06:24

## Findings on unchanged images

| | day 0 | 24 h ago | now |
|---|---|---|---|
| all findings | 42060 / 24667 | 45786 / 24866 | 45944 / 25191 |
| critical/high with fix | 1927 / 1580 | 3454 / 2265 | 3573 / 2340 |
| in language packages | 776 / 1176 | 902 / 1197 | 904 / 1315 |

- New since day 0: 3934 / 1552 (critical/high with fix: 535 / 203)
- New in last 24 h: 161 / 338; no longer reported: 3 / 13

## Illustrative gate (no critical/high with a fix)

- trivy: passed at day 0 19/61, still passing 7; day-0 pass no longer true for 12 (amazonlinux-2023, chainguard-node, oraclelinux-9, perl-5.40, python-3.12, rabbitmq-4-management, redis-8, temurin-17-jdk, temurin-21-jre, tomcat-10.1-jdk21, ubuntu-22.04, ubuntu-24.04)
- grype: passed at day 0 26/61, still passing 6; day-0 pass no longer true for 20 (amazonlinux-2023, debian-13, haproxy-3.0, httpd-2.4, memcached-1.6, perl-5.40, php-8.3-fpm, php-8.4-apache, python-3.12, python-3.12-slim, python-3.13-slim, redis-8)

## New in the last 24 h (top 15 by severity)

| image | scanner | id | package | sev | fix |
|---|---|---|---|---|---|
| almalinux-9 | trivy | CVE-2026-107493 | openssl 1:3.5.9-1.el9_9 | HIGH | 1:3.5.10-1.el9_9 |
| almalinux-9 | trivy | CVE-2026-107493 | openssl-libs 1:3.5.9-1.el9_9 | HIGH | 1:3.5.10-1.el9_9 |
| almalinux-9 | trivy | CVE-2026-107494 | openssl 1:3.5.9-1.el9_9 | HIGH | 1:3.5.10-1.el9_9 |
| almalinux-9 | trivy | CVE-2026-107494 | openssl-libs 1:3.5.9-1.el9_9 | HIGH | 1:3.5.10-1.el9_9 |
| almalinux-9 | trivy | CVE-2026-107496 | openssl 1:3.5.9-1.el9_9 | HIGH | 1:3.5.10-1.el9_9 |
| almalinux-9 | trivy | CVE-2026-107496 | openssl-libs 1:3.5.9-1.el9_9 | HIGH | 1:3.5.10-1.el9_9 |
| almalinux-9 | trivy | CVE-2026-121482 | openssl 1:3.5.9-1.el9_9 | HIGH | 1:3.5.10-1.el9_9 |
| almalinux-9 | trivy | CVE-2026-121482 | openssl-libs 1:3.5.9-1.el9_9 | HIGH | 1:3.5.10-1.el9_9 |
| almalinux-9 | trivy | CVE-2026-124709 | openssl 1:3.5.9-1.el9_9 | HIGH | 1:3.5.10-1.el9_9 |
| almalinux-9 | trivy | CVE-2026-124709 | openssl-libs 1:3.5.9-1.el9_9 | HIGH | 1:3.5.10-1.el9_9 |
| almalinux-9 | grype | CVE-2026-136270 | glibc 2.34-290.el9_9 | HIGH | 0:2.34-290.el9_9.2 |
| almalinux-9 | grype | CVE-2026-136270 | glibc-common 2.34-290.el9_9 | HIGH | 0:2.34-290.el9_9.2 |
| almalinux-9 | grype | CVE-2026-136270 | glibc-minimal-langpack 2.34-290.el9_9 | HIGH | 0:2.34-290.el9_9.2 |
| almalinux-9 | grype | CVE-2026-143951 | dbus 1:1.12.20-10.el9 | HIGH | — |
| almalinux-9 | grype | CVE-2026-143951 | dbus-common 1:1.12.20-10.el9 | HIGH | — |

## Upstream tags

- Tag now points to a newer image than the pinned one: 19/61 (amazonlinux-2023, oraclelinux-9, python-3.13-alpine, node-22-slim, node-22-alpine, node-24, nginx-mainline-alpine, httpd-2.4, redis-8, postgres-16-alpine, mysql-8.4, mongo-8.0, rabbitmq-4-management, traefik-v3, wordpress-php8.3)
- Tag lookups failed: 0

_Automated report. Counts are computed by scripts/daily_report.py from the committed data._
