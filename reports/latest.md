# Daily report — 2026-12-15

Study day 10.4 · 61 images pinned 2026-12-05 04:52 UTC · columns are **trivy / grype**

## Run health (last 24 h)

- Rescans: 5 of 6 expected — OK
  - 2026-12-14T16:42:05Z: 71912 findings, 0 scan errors; trivy DB 2026-12-14T13:06, grype DB 2026-12-14T06:33
  - 2026-12-14T22:39:27Z: 71897 findings, 0 scan errors; trivy DB 2026-12-14T19:30, grype DB 2026-12-14T06:33
  - 2026-12-15T04:42:10Z: 71996 findings, 0 scan errors; trivy DB 2026-12-15T01:13, grype DB 2026-12-14T06:33
  - 2026-12-15T08:41:56Z: 72112 findings, 0 scan errors; trivy DB 2026-12-15T07:15, grype DB 2026-12-15T06:25
  - 2026-12-15T12:41:51Z: 72112 findings, 0 scan errors; trivy DB 2026-12-15T07:15, grype DB 2026-12-15T06:25

## Findings on unchanged images

| | day 0 | 24 h ago | now |
|---|---|---|---|
| all findings | 42060 / 24667 | 46312 / 25555 | 46445 / 25667 |
| critical/high with fix | 1927 / 1580 | 3625 / 2344 | 3630 / 2358 |
| in language packages | 776 / 1176 | 903 / 1313 | 903 / 1313 |

- New since day 0: 4485 / 2033 (critical/high with fix: 600 / 221)
- New in last 24 h: 191 / 228; no longer reported: 58 / 116

## Illustrative gate (no critical/high with a fix)

- trivy: passed at day 0 19/61, still passing 7; day-0 pass no longer true for 12 (amazonlinux-2023, chainguard-node, oraclelinux-9, perl-5.40, python-3.12, rabbitmq-4-management, redis-8, temurin-17-jdk, temurin-21-jre, tomcat-10.1-jdk21, ubuntu-22.04, ubuntu-24.04)
- grype: passed at day 0 26/61, still passing 6; day-0 pass no longer true for 20 (amazonlinux-2023, debian-13, haproxy-3.0, httpd-2.4, memcached-1.6, perl-5.40, php-8.3-fpm, php-8.4-apache, python-3.12, python-3.12-slim, python-3.13-slim, redis-8)

## New in the last 24 h (top 15 by severity)

| image | scanner | id | package | sev | fix |
|---|---|---|---|---|---|
| almalinux-9 | trivy | CVE-2026-143951 | dbus 1:1.12.20-10.el9 | HIGH | 1:1.12.20-10.el9_9.1 |
| almalinux-9 | trivy | CVE-2026-143951 | dbus-common 1:1.12.20-10.el9 | HIGH | 1:1.12.20-10.el9_9.1 |
| almalinux-9 | trivy | CVE-2026-143951 | dbus-libs 1:1.12.20-10.el9 | HIGH | 1:1.12.20-10.el9_9.1 |
| node-24 | grype | CVE-2026-151153 | imagemagick 8:6.9.11.60+dfsg-1.6+deb12u16 | HIGH | — |
| node-24 | grype | CVE-2026-151153 | imagemagick-6-common 8:6.9.11.60+dfsg-1.6+deb12u16 | HIGH | — |
| node-24 | grype | CVE-2026-151153 | imagemagick-6.q16 8:6.9.11.60+dfsg-1.6+deb12u16 | HIGH | — |
| node-24 | grype | CVE-2026-151153 | libmagickcore-6-arch-config 8:6.9.11.60+dfsg-1.6+deb12u16 | HIGH | — |
| node-24 | grype | CVE-2026-151153 | libmagickcore-6-headers 8:6.9.11.60+dfsg-1.6+deb12u16 | HIGH | — |
| node-24 | grype | CVE-2026-151153 | libmagickcore-6.q16-6 8:6.9.11.60+dfsg-1.6+deb12u16 | HIGH | — |
| node-24 | grype | CVE-2026-151153 | libmagickcore-6.q16-6-extra 8:6.9.11.60+dfsg-1.6+deb12u16 | HIGH | — |
| node-24 | grype | CVE-2026-151153 | libmagickcore-6.q16-dev 8:6.9.11.60+dfsg-1.6+deb12u16 | HIGH | — |
| node-24 | grype | CVE-2026-151153 | libmagickcore-dev 8:6.9.11.60+dfsg-1.6+deb12u16 | HIGH | — |
| node-24 | grype | CVE-2026-151153 | libmagickwand-6-headers 8:6.9.11.60+dfsg-1.6+deb12u16 | HIGH | — |
| node-24 | grype | CVE-2026-151153 | libmagickwand-6.q16-6 8:6.9.11.60+dfsg-1.6+deb12u16 | HIGH | — |
| node-24 | grype | CVE-2026-151153 | libmagickwand-6.q16-dev 8:6.9.11.60+dfsg-1.6+deb12u16 | HIGH | — |

## Upstream tags

- Tag now points to a newer image than the pinned one: 22/61 (amazonlinux-2023, oraclelinux-9, busybox-1.37, python-3.13-alpine, node-22-slim, node-22-alpine, node-24, nginx-mainline-alpine, httpd-2.4, tomcat-10.1-jdk21, redis-8, postgres-16-alpine, mysql-8.4, mongo-8.0, rabbitmq-4-management)
- Tag lookups failed: 0

_Automated report. Counts are computed by scripts/daily_report.py from the committed data._
