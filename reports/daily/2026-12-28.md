# Daily report — 2026-12-28

Study day 23.3 · 61 images pinned 2026-12-05 04:52 UTC · columns are **trivy / grype**

## Run health (last 24 h)

- Rescans: 6 of 6 expected — OK
  - 2026-12-27T12:42:23Z: 83326 findings, 0 scan errors; trivy DB 2026-12-27T07:16, grype DB 2026-12-27T06:18
  - 2026-12-27T16:42:16Z: 83393 findings, 0 scan errors; trivy DB 2026-12-27T13:24, grype DB 2026-12-27T06:18
  - 2026-12-27T22:42:02Z: 83380 findings, 0 scan errors; trivy DB 2026-12-27T19:05, grype DB 2026-12-27T06:18
  - 2026-12-28T02:42:07Z: 83355 findings, 0 scan errors; trivy DB 2026-12-28T01:20, grype DB 2026-12-27T06:18
  - 2026-12-28T06:30:53Z: 83355 findings, 0 scan errors; trivy DB 2026-12-28T01:20, grype DB 2026-12-27T06:18
  - 2026-12-28T10:42:07Z: 83317 findings, 0 scan errors; trivy DB 2026-12-28T07:15, grype DB 2026-12-28T06:27

## Findings on unchanged images

| | day 0 | 24 h ago | now |
|---|---|---|---|
| all findings | 42060 / 24667 | 55178 / 28148 | 55207 / 28110 |
| critical/high with fix | 1927 / 1580 | 4295 / 2779 | 4292 / 2779 |
| in language packages | 776 / 1176 | 914 / 1512 | 914 / 1512 |

- New since day 0: 13342 / 4585 (critical/high with fix: 1201 / 594)
- New in last 24 h: 68 / 1; no longer reported: 39 / 39

## Illustrative gate (no critical/high with a fix)

- trivy: passed at day 0 19/61, still passing 5; day-0 pass no longer true for 14 (amazonlinux-2023, chainguard-node, chainguard-python, node-exporter, oraclelinux-9, perl-5.40, python-3.12, rabbitmq-4-management, redis-8, temurin-17-jdk, temurin-21-jre, tomcat-10.1-jdk21)
- grype: passed at day 0 26/61, still passing 4; day-0 pass no longer true for 22 (amazonlinux-2023, chainguard-python, debian-13, haproxy-3.0, httpd-2.4, memcached-1.6, node-exporter, perl-5.40, php-8.3-fpm, php-8.4-apache, python-3.12, python-3.12-slim)

## New in the last 24 h (top 15 by severity)

| image | scanner | id | package | sev | fix |
|---|---|---|---|---|---|
| node-24 | trivy | CVE-2025-39862 | linux-libc-dev 6.1.192-3 | HIGH | — |
| node-24 | trivy | CVE-2026-72463 | linux-libc-dev 6.1.192-3 | HIGH | — |
| node-24 | trivy | CVE-2026-74753 | linux-libc-dev 6.1.192-3 | HIGH | — |
| golang-1.24 | trivy | CVE-2026-43188 | linux-libc-dev 6.12.63-1 | MEDIUM | — |
| golang-1.24 | trivy | CVE-2026-52960 | linux-libc-dev 6.12.63-1 | MEDIUM | — |
| golang-1.24 | trivy | CVE-2026-72345 | linux-libc-dev 6.12.63-1 | MEDIUM | — |
| golang-1.24 | trivy | CVE-2026-80543 | linux-libc-dev 6.12.63-1 | MEDIUM | — |
| golang-1.24 | trivy | CVE-2026-80544 | linux-libc-dev 6.12.63-1 | MEDIUM | — |
| golang-1.24 | trivy | CVE-2026-80545 | linux-libc-dev 6.12.63-1 | MEDIUM | — |
| golang-1.24 | trivy | CVE-2026-80546 | linux-libc-dev 6.12.63-1 | MEDIUM | — |
| node-24 | trivy | CVE-2024-27080 | linux-libc-dev 6.1.192-3 | MEDIUM | — |
| node-24 | trivy | CVE-2024-53177 | linux-libc-dev 6.1.192-3 | MEDIUM | — |
| node-24 | trivy | CVE-2025-39775 | linux-libc-dev 6.1.192-3 | MEDIUM | — |
| node-24 | trivy | CVE-2025-39965 | linux-libc-dev 6.1.192-3 | MEDIUM | — |
| node-24 | trivy | CVE-2026-23355 | linux-libc-dev 6.1.192-3 | MEDIUM | — |

## Upstream tags

- Tag now points to a newer image than the pinned one: 39/61 (ubuntu-24.04, ubuntu-22.04, debian-13, debian-12, debian-12-slim, amazonlinux-2023, oraclelinux-9, busybox-1.37, python-3.13-slim, python-3.12-slim, python-3.13-alpine, python-3.12, node-22-slim, node-22-alpine, node-24)
- Tag lookups failed: 0

_Automated report. Counts are computed by scripts/daily_report.py from the committed data._
