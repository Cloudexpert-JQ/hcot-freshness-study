# Daily report — 2026-12-30

Study day 25.4 · 61 images pinned 2026-12-05 04:52 UTC · columns are **trivy / grype**

## Run health (last 24 h)

- Rescans: 5 of 6 expected — OK
  - 2026-12-29T16:42:28Z: 83967 findings, 0 scan errors; trivy DB 2026-12-29T13:11, grype DB 2026-12-29T06:20
  - 2026-12-29T22:42:11Z: 85856 findings, 0 scan errors; trivy DB 2026-12-29T19:07, grype DB 2026-12-29T06:20
  - 2026-12-30T02:42:22Z: 85949 findings, 0 scan errors; trivy DB 2026-12-30T01:16, grype DB 2026-12-29T06:20
  - 2026-12-30T06:24:36Z: 85949 findings, 0 scan errors; trivy DB 2026-12-30T01:16, grype DB 2026-12-29T06:20
  - 2026-12-30T10:42:22Z: 86606 findings, 0 scan errors; trivy DB 2026-12-30T07:18, grype DB 2026-12-30T06:20

## Findings on unchanged images

| | day 0 | 24 h ago | now |
|---|---|---|---|
| all findings | 42060 / 24667 | 55387 / 28408 | 57788 / 28818 |
| critical/high with fix | 1927 / 1580 | 4397 / 2881 | 4405 / 2882 |
| in language packages | 776 / 1176 | 914 / 1515 | 992 / 1617 |

- New since day 0: 15923 / 5294 (critical/high with fix: 1204 / 595)
- New in last 24 h: 2405 / 414; no longer reported: 4 / 4

## Illustrative gate (no critical/high with a fix)

- trivy: passed at day 0 19/61, still passing 5; day-0 pass no longer true for 14 (amazonlinux-2023, chainguard-node, chainguard-python, node-exporter, oraclelinux-9, perl-5.40, python-3.12, rabbitmq-4-management, redis-8, temurin-17-jdk, temurin-21-jre, tomcat-10.1-jdk21)
- grype: passed at day 0 26/61, still passing 4; day-0 pass no longer true for 22 (amazonlinux-2023, chainguard-python, debian-13, haproxy-3.0, httpd-2.4, memcached-1.6, node-exporter, perl-5.40, php-8.3-fpm, php-8.4-apache, python-3.12, python-3.12-slim)

## New in the last 24 h (top 15 by severity)

| image | scanner | id | package | sev | fix |
|---|---|---|---|---|---|
| alpine-3.21 | grype | CVE-2026-157324 | busybox 1.37.0-r14 | HIGH | — |
| alpine-3.21 | grype | CVE-2026-157324 | busybox-binsh 1.37.0-r14 | HIGH | — |
| alpine-3.21 | grype | CVE-2026-157324 | ssl_client 1.37.0-r14 | HIGH | — |
| alpine-3.22 | grype | CVE-2026-120664 | libcrypto3 3.5.9-r0 | HIGH | — |
| alpine-3.22 | grype | CVE-2026-120664 | libssl3 3.5.9-r0 | HIGH | — |
| alpine-3.22 | grype | CVE-2026-157324 | busybox 1.37.0-r20 | HIGH | — |
| alpine-3.22 | grype | CVE-2026-157324 | busybox-binsh 1.37.0-r20 | HIGH | — |
| alpine-3.22 | grype | CVE-2026-157324 | ssl_client 1.37.0-r20 | HIGH | — |
| busybox-1.37 | grype | CVE-2026-157324 | busybox 1.37.0 | HIGH | — |
| caddy-2 | grype | CVE-2026-120664 | libcrypto3 3.5.9-r0 | HIGH | — |
| caddy-2 | grype | CVE-2026-120664 | libssl3 3.5.9-r0 | HIGH | — |
| caddy-2 | grype | CVE-2026-157324 | busybox 1.37.0-r31 | HIGH | — |
| caddy-2 | grype | CVE-2026-157324 | busybox-binsh 1.37.0-r31 | HIGH | — |
| caddy-2 | grype | CVE-2026-157324 | ssl_client 1.37.0-r31 | HIGH | — |
| chainguard-node | grype | CVE-2026-157324 | busybox 1.38.0-r4 | HIGH | — |

## Upstream tags

- Tag now points to a newer image than the pinned one: 39/61 (ubuntu-24.04, ubuntu-22.04, debian-13, debian-12, debian-12-slim, amazonlinux-2023, oraclelinux-9, busybox-1.37, python-3.13-slim, python-3.12-slim, python-3.13-alpine, python-3.12, node-22-slim, node-22-alpine, node-24)
- Tag lookups failed: 0

_Automated report. Counts are computed by scripts/daily_report.py from the committed data._
