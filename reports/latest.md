# Daily report — 2026-12-09

Study day 4.4 · 61 images pinned 2026-12-05 04:52 UTC · columns are **trivy / grype**

## Run health (last 24 h)

- Rescans: 5 of 6 expected — OK
  - 2026-12-08T16:41:54Z: 68758 findings, 0 scan errors; trivy DB 2026-12-08T13:05, grype DB 2026-12-08T06:21
  - 2026-12-08T20:41:56Z: 69069 findings, 0 scan errors; trivy DB 2026-12-08T19:09, grype DB 2026-12-08T06:21
  - 2026-12-09T00:41:54Z: 69069 findings, 0 scan errors; trivy DB 2026-12-08T19:09, grype DB 2026-12-08T06:21
  - 2026-12-09T06:41:45Z: 69218 findings, 0 scan errors; trivy DB 2026-12-09T01:22, grype DB 2026-12-08T06:21
  - 2026-12-09T10:41:57Z: 69605 findings, 0 scan errors; trivy DB 2026-12-09T07:28, grype DB 2026-12-09T06:24

## Findings on unchanged images

| | day 0 | 24 h ago | now |
|---|---|---|---|
| all findings | 42060 / 24667 | 44688 / 24025 | 45241 / 24364 |
| critical/high with fix | 1927 / 1580 | 2839 / 1961 | 3434 / 2091 |
| in language packages | 776 / 1176 | 784 / 1197 | 902 / 1197 |

- New since day 0: 3224 / 686 (critical/high with fix: 405 / 103)
- New in last 24 h: 570 / 339; no longer reported: 17 / 0

## Illustrative gate (no critical/high with a fix)

- trivy: passed at day 0 19/61, still passing 7; day-0 pass no longer true for 12 (amazonlinux-2023, chainguard-node, oraclelinux-9, perl-5.40, python-3.12, rabbitmq-4-management, redis-8, temurin-17-jdk, temurin-21-jre, tomcat-10.1-jdk21, ubuntu-22.04, ubuntu-24.04)
- grype: passed at day 0 26/61, still passing 11; day-0 pass no longer true for 15 (amazonlinux-2023, debian-13, haproxy-3.0, httpd-2.4, memcached-1.6, perl-5.40, php-8.3-fpm, php-8.4-apache, python-3.12, python-3.12-slim, python-3.13-slim, redis-8)

## New in the last 24 h (top 15 by severity)

| image | scanner | id | package | sev | fix |
|---|---|---|---|---|---|
| chainguard-node | trivy | CVE-2026-140242 | node-gyp 13.1.0-r2 | HIGH | 13.1.0-r3 |
| chainguard-node | trivy | CVE-2026-140242 | npm-12 12.2.3-r2 | HIGH | 12.2.3-r5 |
| debian-12 | trivy | CVE-2026-136270 | libc-bin 2.36-9+deb12u14 | HIGH | 2.36-9+deb12u15 |
| debian-12 | trivy | CVE-2026-136270 | libc6 2.36-9+deb12u14 | HIGH | 2.36-9+deb12u15 |
| debian-12 | grype | CVE-2026-136270 | libc-bin 2.36-9+deb12u14 | HIGH | 2.36-9+deb12u15 |
| debian-12 | grype | CVE-2026-136270 | libc6 2.36-9+deb12u14 | HIGH | 2.36-9+deb12u15 |
| debian-12 | grype | CVE-2026-146837 | libc-bin 2.36-9+deb12u14 | HIGH | — |
| debian-12 | grype | CVE-2026-146837 | libc6 2.36-9+deb12u14 | HIGH | — |
| debian-12 | grype | CVE-2026-146838 | libc-bin 2.36-9+deb12u14 | HIGH | — |
| debian-12 | grype | CVE-2026-146838 | libc6 2.36-9+deb12u14 | HIGH | — |
| debian-12-slim | trivy | CVE-2026-136270 | libc-bin 2.36-9+deb12u14 | HIGH | 2.36-9+deb12u15 |
| debian-12-slim | trivy | CVE-2026-136270 | libc6 2.36-9+deb12u14 | HIGH | 2.36-9+deb12u15 |
| debian-12-slim | grype | CVE-2026-136270 | libc-bin 2.36-9+deb12u14 | HIGH | 2.36-9+deb12u15 |
| debian-12-slim | grype | CVE-2026-136270 | libc6 2.36-9+deb12u14 | HIGH | 2.36-9+deb12u15 |
| debian-12-slim | grype | CVE-2026-146837 | libc-bin 2.36-9+deb12u14 | HIGH | — |

## Upstream tags

- Tag now points to a newer image than the pinned one: 11/61 (oraclelinux-9, python-3.13-alpine, redis-8, postgres-16-alpine, mysql-8.4, mongo-8.0, traefik-v3, wordpress-php8.3, chainguard-static, chainguard-python, chainguard-node)
- Tag lookups failed: 0

_Automated report. Counts are computed by scripts/daily_report.py from the committed data._
