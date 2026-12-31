# Daily report — 2026-12-31

Study day 26.4 · 61 images pinned 2026-12-05 04:52 UTC · columns are **trivy / grype**

## Run health (last 24 h)

- Rescans: 4 of 6 expected — **MISSING RUNS**
  - 2026-12-30T18:42:26Z: 86694 findings, 0 scan errors; trivy DB 2026-12-30T13:14, grype DB 2026-12-30T06:20
  - 2026-12-31T00:42:24Z: 86696 findings, 0 scan errors; trivy DB 2026-12-30T19:15, grype DB 2026-12-30T06:20
  - 2026-12-31T04:42:11Z: 86749 findings, 0 scan errors; trivy DB 2026-12-31T01:11, grype DB 2026-12-30T06:20
  - 2026-12-31T10:42:29Z: 87230 findings, 0 scan errors; trivy DB 2026-12-31T07:08, grype DB 2026-12-31T06:20

## Findings on unchanged images

| | day 0 | 24 h ago | now |
|---|---|---|---|
| all findings | 42060 / 24667 | 57876 / 28818 | 57937 / 29293 |
| critical/high with fix | 1927 / 1580 | 4401 / 2882 | 4987 / 3090 |
| in language packages | 776 / 1176 | 992 / 1617 | 1001 / 1634 |

- New since day 0: 16072 / 5770 (critical/high with fix: 1582 / 601)
- New in last 24 h: 61 / 476; no longer reported: 0 / 1

## Illustrative gate (no critical/high with a fix)

- trivy: passed at day 0 19/61, still passing 5; day-0 pass no longer true for 14 (amazonlinux-2023, chainguard-node, chainguard-python, node-exporter, oraclelinux-9, perl-5.40, python-3.12, rabbitmq-4-management, redis-8, temurin-17-jdk, temurin-21-jre, tomcat-10.1-jdk21)
- grype: passed at day 0 26/61, still passing 4; day-0 pass no longer true for 22 (amazonlinux-2023, chainguard-python, debian-13, haproxy-3.0, httpd-2.4, memcached-1.6, node-exporter, perl-5.40, php-8.3-fpm, php-8.4-apache, python-3.12, python-3.12-slim)

## New in the last 24 h (top 15 by severity)

| image | scanner | id | package | sev | fix |
|---|---|---|---|---|---|
| ruby-3.4-slim | trivy | CVE-2026-162279 | debug 1.11.0 | CRITICAL | 1.11.2 |
| ruby-3.4-slim | trivy | CVE-2026-162280 | debug 1.11.0 | CRITICAL | 1.11.2 |
| ruby-3.4-slim | grype | GHSA-7r39-x8rp-x2hf | debug 1.11.0 | CRITICAL | 1.11.2 |
| ruby-3.4-slim | grype | GHSA-wg5r-4h8f-3w25 | debug 1.11.0 | CRITICAL | 1.11.2 |
| almalinux-9 | grype | CVE-2026-159452 | sqlite-libs 3.34.1-11.el9_8 | HIGH | — |
| debian-13 | grype | CVE-2026-72896 | libssl3t64 3.5.9-1~deb13u1 | HIGH | — |
| debian-13 | grype | CVE-2026-72896 | openssl-provider-legacy 3.5.9-1~deb13u1 | HIGH | — |
| distroless-base | grype | CVE-2026-72896 | libssl3 3.0.20-1~deb12u2 | HIGH | — |
| distroless-nodejs22 | grype | CVE-2026-72896 | libssl3 3.0.18-1~deb12u2 | HIGH | — |
| distroless-python3 | grype | CVE-2026-72896 | libssl3 3.0.19-1~deb12u2 | HIGH | — |
| dotnet-aspnet-8.0 | grype | CVE-2026-72896 | libssl3 3.0.22-1~deb12u2 | HIGH | — |
| dotnet-aspnet-8.0 | grype | CVE-2026-72896 | openssl 3.0.22-1~deb12u2 | HIGH | — |
| dotnet-runtime-9.0 | grype | CVE-2026-72896 | libssl3 3.0.22-1~deb12u2 | HIGH | — |
| dotnet-runtime-9.0 | grype | CVE-2026-72896 | openssl 3.0.22-1~deb12u2 | HIGH | — |
| golang-1.24 | grype | CVE-2026-72896 | libssl3t64 3.5.4-1~deb13u2 | HIGH | — |

## Upstream tags

- Tag now points to a newer image than the pinned one: 39/61 (ubuntu-24.04, ubuntu-22.04, debian-13, debian-12, debian-12-slim, amazonlinux-2023, oraclelinux-9, busybox-1.37, python-3.13-slim, python-3.12-slim, python-3.13-alpine, python-3.12, node-22-slim, node-22-alpine, node-24)
- Tag lookups failed: 0

_Automated report. Counts are computed by scripts/daily_report.py from the committed data._
