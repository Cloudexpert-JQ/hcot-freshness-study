# Daily report — 2026-12-13

Study day 8.4 · 61 images pinned 2026-12-05 04:52 UTC · columns are **trivy / grype**

## Run health (last 24 h)

- Rescans: 6 of 6 expected — OK
  - 2026-12-12T14:41:57Z: 71788 findings, 0 scan errors; trivy DB 2026-12-12T13:08, grype DB 2026-12-12T06:22
  - 2026-12-12T18:41:55Z: 71788 findings, 0 scan errors; trivy DB 2026-12-12T13:08, grype DB 2026-12-12T06:22
  - 2026-12-12T22:41:56Z: 71788 findings, 0 scan errors; trivy DB 2026-12-12T19:19, grype DB 2026-12-12T06:22
  - 2026-12-13T02:42:18Z: 71788 findings, 0 scan errors; trivy DB 2026-12-13T01:11, grype DB 2026-12-12T06:22
  - 2026-12-13T06:42:20Z: 71788 findings, 0 scan errors; trivy DB 2026-12-13T01:11, grype DB 2026-12-12T06:22
  - 2026-12-13T10:41:59Z: 71861 findings, 0 scan errors; trivy DB 2026-12-13T07:11, grype DB 2026-12-13T06:22

## Findings on unchanged images

| | day 0 | 24 h ago | now |
|---|---|---|---|
| all findings | 42060 / 24667 | 46239 / 25479 | 46309 / 25552 |
| critical/high with fix | 1927 / 1580 | 3631 / 2344 | 3617 / 2344 |
| in language packages | 776 / 1176 | 903 / 1313 | 903 / 1313 |

- New since day 0: 4299 / 1914 (critical/high with fix: 595 / 207)
- New in last 24 h: 70 / 73; no longer reported: 0 / 0

## Illustrative gate (no critical/high with a fix)

- trivy: passed at day 0 19/61, still passing 7; day-0 pass no longer true for 12 (amazonlinux-2023, chainguard-node, oraclelinux-9, perl-5.40, python-3.12, rabbitmq-4-management, redis-8, temurin-17-jdk, temurin-21-jre, tomcat-10.1-jdk21, ubuntu-22.04, ubuntu-24.04)
- grype: passed at day 0 26/61, still passing 6; day-0 pass no longer true for 20 (amazonlinux-2023, debian-13, haproxy-3.0, httpd-2.4, memcached-1.6, perl-5.40, php-8.3-fpm, php-8.4-apache, python-3.12, python-3.12-slim, python-3.13-slim, redis-8)

## New in the last 24 h (top 15 by severity)

| image | scanner | id | package | sev | fix |
|---|---|---|---|---|---|
| almalinux-9 | grype | CVE-2026-124024 | glibc 2.34-290.el9_9 | MEDIUM | — |
| almalinux-9 | grype | CVE-2026-124024 | glibc-common 2.34-290.el9_9 | MEDIUM | — |
| almalinux-9 | grype | CVE-2026-124024 | glibc-minimal-langpack 2.34-290.el9_9 | MEDIUM | — |
| debian-12 | grype | CVE-2026-148716 | libc-bin 2.36-9+deb12u14 | LOW | — |
| debian-12 | grype | CVE-2026-148716 | libc6 2.36-9+deb12u14 | LOW | — |
| debian-12-slim | grype | CVE-2026-148716 | libc-bin 2.36-9+deb12u14 | LOW | — |
| debian-12-slim | grype | CVE-2026-148716 | libc6 2.36-9+deb12u14 | LOW | — |
| debian-13 | grype | CVE-2026-148716 | libc-bin 2.41-12+deb13u5 | LOW | — |
| debian-13 | grype | CVE-2026-148716 | libc6 2.41-12+deb13u5 | LOW | — |
| distroless-base | grype | CVE-2026-148716 | libc6 2.36-9+deb12u14 | LOW | — |
| distroless-java21 | grype | CVE-2026-148716 | libc6 2.36-9+deb12u13 | LOW | — |
| distroless-nodejs22 | grype | CVE-2026-148716 | libc6 2.36-9+deb12u13 | LOW | — |
| distroless-python3 | grype | CVE-2026-148716 | libc6 2.36-9+deb12u13 | LOW | — |
| dotnet-aspnet-8.0 | grype | CVE-2026-148716 | libc-bin 2.36-9+deb12u14 | LOW | — |
| dotnet-aspnet-8.0 | grype | CVE-2026-148716 | libc6 2.36-9+deb12u14 | LOW | — |

## Upstream tags

- Tag now points to a newer image than the pinned one: 20/61 (amazonlinux-2023, oraclelinux-9, python-3.13-alpine, node-22-slim, node-22-alpine, node-24, nginx-mainline-alpine, httpd-2.4, tomcat-10.1-jdk21, redis-8, postgres-16-alpine, mysql-8.4, mongo-8.0, rabbitmq-4-management, traefik-v3)
- Tag lookups failed: 0

_Automated report. Counts are computed by scripts/daily_report.py from the committed data._
