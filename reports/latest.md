# Daily report — 2026-12-24

Study day 19.4 · 61 images pinned 2026-12-05 04:52 UTC · columns are **trivy / grype**

## Run health (last 24 h)

- Rescans: 5 of 6 expected — OK
  - 2026-12-23T16:42:02Z: 82195 findings, 0 scan errors; trivy DB 2026-12-23T13:12, grype DB 2026-12-23T06:20
  - 2026-12-23T21:58:48Z: 82195 findings, 0 scan errors; trivy DB 2026-12-23T19:14, grype DB 2026-12-23T06:20
  - 2026-12-24T02:37:44Z: 82195 findings, 0 scan errors; trivy DB 2026-12-23T19:14, grype DB 2026-12-23T06:20
  - 2026-12-24T06:42:29Z: 82200 findings, 0 scan errors; trivy DB 2026-12-24T01:36, grype DB 2026-12-23T06:20
  - 2026-12-24T10:22:11Z: 82357 findings, 0 scan errors; trivy DB 2026-12-24T07:22, grype DB 2026-12-24T06:22

## Findings on unchanged images

| | day 0 | 24 h ago | now |
|---|---|---|---|
| all findings | 42060 / 24667 | 54691 / 27499 | 54727 / 27630 |
| critical/high with fix | 1927 / 1580 | 4289 / 2730 | 4296 / 2778 |
| in language packages | 776 / 1176 | 910 / 1422 | 914 / 1512 |

- New since day 0: 12822 / 4066 (critical/high with fix: 1197 / 593)
- New in last 24 h: 92 / 189; no longer reported: 56 / 58

## Illustrative gate (no critical/high with a fix)

- trivy: passed at day 0 19/61, still passing 5; day-0 pass no longer true for 14 (amazonlinux-2023, chainguard-node, chainguard-python, node-exporter, oraclelinux-9, perl-5.40, python-3.12, rabbitmq-4-management, redis-8, temurin-17-jdk, temurin-21-jre, tomcat-10.1-jdk21)
- grype: passed at day 0 26/61, still passing 4; day-0 pass no longer true for 22 (amazonlinux-2023, chainguard-python, debian-13, haproxy-3.0, httpd-2.4, memcached-1.6, node-exporter, perl-5.40, php-8.3-fpm, php-8.4-apache, python-3.12, python-3.12-slim)

## New in the last 24 h (top 15 by severity)

| image | scanner | id | package | sev | fix |
|---|---|---|---|---|---|
| php-8.3-fpm | grype | CVE-2026-128988 | php-cli 8.3.37 | CRITICAL | 8.2.37,8.3.38,8.4.29,8.5.14,8.6.1 |
| php-8.3-fpm | grype | CVE-2026-128988 | php-fpm 8.3.37 | CRITICAL | 8.2.37,8.3.38,8.4.29,8.5.14,8.6.1 |
| php-8.3-fpm | grype | CVE-2026-150630 | php-cli 8.3.37 | CRITICAL | 8.2.37,8.3.38,8.4.29,8.5.14,8.6.1 |
| php-8.3-fpm | grype | CVE-2026-150630 | php-fpm 8.3.37 | CRITICAL | 8.2.37,8.3.38,8.4.29,8.5.14,8.6.1 |
| php-8.3-fpm | grype | CVE-2026-150691 | php-cli 8.3.37 | CRITICAL | 8.2.37,8.3.38,8.4.29,8.5.14,8.6.1 |
| php-8.3-fpm | grype | CVE-2026-150691 | php-fpm 8.3.37 | CRITICAL | 8.2.37,8.3.38,8.4.29,8.5.14,8.6.1 |
| php-8.3-fpm | grype | CVE-2026-151070 | php-cli 8.3.37 | CRITICAL | 8.2.37,8.3.38,8.4.29,8.5.14,8.6.1 |
| php-8.3-fpm | grype | CVE-2026-151070 | php-fpm 8.3.37 | CRITICAL | 8.2.37,8.3.38,8.4.29,8.5.14,8.6.1 |
| php-8.3-fpm | grype | CVE-2026-151113 | php-cli 8.3.37 | CRITICAL | 8.2.37,8.3.38,8.4.29,8.5.14,8.6.1 |
| php-8.3-fpm | grype | CVE-2026-151113 | php-fpm 8.3.37 | CRITICAL | 8.2.37,8.3.38,8.4.29,8.5.14,8.6.1 |
| php-8.4-apache | grype | CVE-2026-128988 | libphp 8.4.28 | CRITICAL | 8.2.37,8.3.38,8.4.29,8.5.14,8.6.1 |
| php-8.4-apache | grype | CVE-2026-128988 | php-cli 8.4.28 | CRITICAL | 8.2.37,8.3.38,8.4.29,8.5.14,8.6.1 |
| php-8.4-apache | grype | CVE-2026-150630 | libphp 8.4.28 | CRITICAL | 8.2.37,8.3.38,8.4.29,8.5.14,8.6.1 |
| php-8.4-apache | grype | CVE-2026-150630 | php-cli 8.4.28 | CRITICAL | 8.2.37,8.3.38,8.4.29,8.5.14,8.6.1 |
| php-8.4-apache | grype | CVE-2026-150691 | libphp 8.4.28 | CRITICAL | 8.2.37,8.3.38,8.4.29,8.5.14,8.6.1 |

## Upstream tags

- Tag now points to a newer image than the pinned one: 39/61 (ubuntu-24.04, ubuntu-22.04, debian-13, debian-12, debian-12-slim, amazonlinux-2023, oraclelinux-9, busybox-1.37, python-3.13-slim, python-3.12-slim, python-3.13-alpine, python-3.12, node-22-slim, node-22-alpine, node-24)
- Tag lookups failed: 0

_Automated report. Counts are computed by scripts/daily_report.py from the committed data._
