# Daily report — 2026-12-16

Study day 11.6 · 61 images pinned 2026-12-05 04:52 UTC · columns are **trivy / grype**

## Run health (last 24 h)

- Rescans: 4 of 6 expected — **MISSING RUNS**
  - 2026-12-15T22:18:33Z: 72797 findings, 0 scan errors; trivy DB 2026-12-15T19:06, grype DB 2026-12-15T06:25
  - 2026-12-16T02:42:09Z: 72824 findings, 0 scan errors; trivy DB 2026-12-16T01:11, grype DB 2026-12-15T06:25
  - 2026-12-16T08:04:11Z: 73563 findings, 0 scan errors; trivy DB 2026-12-16T01:11, grype DB 2026-12-16T06:19
  - 2026-12-16T18:56:50Z: 73595 findings, 0 scan errors; trivy DB 2026-12-16T13:30, grype DB 2026-12-16T06:19

## Findings on unchanged images

| | day 0 | 24 h ago | now |
|---|---|---|---|
| all findings | 42060 / 24667 | 47078 / 25667 | 47189 / 26406 |
| critical/high with fix | 1927 / 1580 | 3630 / 2358 | 3790 / 2497 |
| in language packages | 776 / 1176 | 903 / 1313 | 905 / 1315 |

- New since day 0: 5229 / 2772 (critical/high with fix: 760 / 351)
- New in last 24 h: 111 / 739; no longer reported: 0 / 0

## Illustrative gate (no critical/high with a fix)

- trivy: passed at day 0 19/61, still passing 6; day-0 pass no longer true for 13 (amazonlinux-2023, chainguard-node, node-exporter, oraclelinux-9, perl-5.40, python-3.12, rabbitmq-4-management, redis-8, temurin-17-jdk, temurin-21-jre, tomcat-10.1-jdk21, ubuntu-22.04)
- grype: passed at day 0 26/61, still passing 5; day-0 pass no longer true for 21 (amazonlinux-2023, debian-13, haproxy-3.0, httpd-2.4, memcached-1.6, node-exporter, perl-5.40, php-8.3-fpm, php-8.4-apache, python-3.12, python-3.12-slim, python-3.13-slim)

## New in the last 24 h (top 15 by severity)

| image | scanner | id | package | sev | fix |
|---|---|---|---|---|---|
| amazonlinux-2023 | trivy | CVE-2026-15806 | python3 3.9.25-1.amzn2023.0.11 | HIGH | 3.9.25-1.amzn2023.0.12 |
| amazonlinux-2023 | trivy | CVE-2026-15806 | python3-libs 3.9.25-1.amzn2023.0.11 | HIGH | 3.9.25-1.amzn2023.0.12 |
| amazonlinux-2023 | trivy | CVE-2026-17084 | python3 3.9.25-1.amzn2023.0.11 | HIGH | 3.9.25-1.amzn2023.0.12 |
| amazonlinux-2023 | trivy | CVE-2026-17084 | python3-libs 3.9.25-1.amzn2023.0.11 | HIGH | 3.9.25-1.amzn2023.0.12 |
| amazonlinux-2023 | trivy | CVE-2026-18503 | python3 3.9.25-1.amzn2023.0.11 | HIGH | 3.9.25-1.amzn2023.0.12 |
| amazonlinux-2023 | trivy | CVE-2026-18503 | python3-libs 3.9.25-1.amzn2023.0.11 | HIGH | 3.9.25-1.amzn2023.0.12 |
| amazonlinux-2023 | trivy | CVE-2026-19672 | python3 3.9.25-1.amzn2023.0.11 | HIGH | 3.9.25-1.amzn2023.0.12 |
| amazonlinux-2023 | trivy | CVE-2026-19672 | python3-libs 3.9.25-1.amzn2023.0.11 | HIGH | 3.9.25-1.amzn2023.0.12 |
| debian-12 | trivy | CVE-2026-150246 | login 1:4.13+dfsg1-1+deb12u2 | HIGH | 1:4.13.1+dfsg1-0+deb12u1 |
| debian-12 | trivy | CVE-2026-150246 | passwd 1:4.13+dfsg1-1+deb12u2 | HIGH | 1:4.13.1+dfsg1-0+deb12u1 |
| debian-12 | grype | CVE-2026-150246 | login 1:4.13+dfsg1-1+deb12u2 | HIGH | 1:4.13.1+dfsg1-0+deb12u1 |
| debian-12 | grype | CVE-2026-150246 | passwd 1:4.13+dfsg1-1+deb12u2 | HIGH | 1:4.13.1+dfsg1-0+deb12u1 |
| debian-12-slim | trivy | CVE-2026-150246 | login 1:4.13+dfsg1-1+deb12u2 | HIGH | 1:4.13.1+dfsg1-0+deb12u1 |
| debian-12-slim | trivy | CVE-2026-150246 | passwd 1:4.13+dfsg1-1+deb12u2 | HIGH | 1:4.13.1+dfsg1-0+deb12u1 |
| debian-12-slim | grype | CVE-2026-150246 | login 1:4.13+dfsg1-1+deb12u2 | HIGH | 1:4.13.1+dfsg1-0+deb12u1 |

## Upstream tags

- Tag now points to a newer image than the pinned one: 26/61 (ubuntu-24.04, ubuntu-22.04, amazonlinux-2023, oraclelinux-9, busybox-1.37, python-3.13-alpine, node-22-slim, node-22-alpine, node-24, nginx-mainline-alpine, httpd-2.4, tomcat-10.1-jdk21, redis-8, postgres-17, postgres-16-alpine)
- Tag lookups failed: 0

_Automated report. Counts are computed by scripts/daily_report.py from the committed data._
