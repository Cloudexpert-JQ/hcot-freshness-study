# Daily report — 2027-01-01

Study day 27.4 · 61 images pinned 2026-12-05 04:52 UTC · columns are **trivy / grype**

## Run health (last 24 h)

- Rescans: 5 of 6 expected — OK
  - 2026-12-31T18:42:14Z: 87230 findings, 0 scan errors; trivy DB 2026-12-31T07:08, grype DB 2026-12-31T06:20
  - 2026-12-31T22:42:04Z: 87230 findings, 0 scan errors; trivy DB 2026-12-31T07:08, grype DB 2026-12-31T06:20
  - 2027-01-01T02:42:09Z: 87230 findings, 0 scan errors; trivy DB 2026-12-31T07:08, grype DB 2026-12-31T06:20
  - 2027-01-01T06:42:38Z: 87230 findings, 0 scan errors; trivy DB 2026-12-31T07:08, grype DB 2026-12-31T06:20
  - 2027-01-01T10:42:24Z: 88014 findings, 0 scan errors; trivy DB 2026-12-31T07:08, grype DB 2027-01-01T06:21

## Findings on unchanged images

| | day 0 | 24 h ago | now |
|---|---|---|---|
| all findings | 42060 / 24667 | 57937 / 29293 | 57937 / 30077 |
| critical/high with fix | 1927 / 1580 | 4987 / 3090 | 4987 / 3090 |
| in language packages | 776 / 1176 | 1001 / 1634 | 1001 / 1640 |

- New since day 0: 16072 / 6554 (critical/high with fix: 1582 / 601)
- New in last 24 h: 0 / 784; no longer reported: 0 / 0

## Illustrative gate (no critical/high with a fix)

- trivy: passed at day 0 19/61, still passing 5; day-0 pass no longer true for 14 (amazonlinux-2023, chainguard-node, chainguard-python, node-exporter, oraclelinux-9, perl-5.40, python-3.12, rabbitmq-4-management, redis-8, temurin-17-jdk, temurin-21-jre, tomcat-10.1-jdk21)
- grype: passed at day 0 26/61, still passing 4; day-0 pass no longer true for 22 (amazonlinux-2023, chainguard-python, debian-13, haproxy-3.0, httpd-2.4, memcached-1.6, node-exporter, perl-5.40, php-8.3-fpm, php-8.4-apache, python-3.12, python-3.12-slim)

## New in the last 24 h (top 15 by severity)

| image | scanner | id | package | sev | fix |
|---|---|---|---|---|---|
| almalinux-9 | grype | CVE-2026-133887 | openssl 1:3.5.9-1.el9_9 | MEDIUM | — |
| almalinux-9 | grype | CVE-2026-133887 | openssl-fips-provider 1:3.5.9-1.el9_9 | MEDIUM | — |
| almalinux-9 | grype | CVE-2026-133887 | openssl-libs 1:3.5.9-1.el9_9 | MEDIUM | — |
| chainguard-node | grype | GHSA-69rp-mmxg-f33g | @isaacs/nonrecursive-glob-match 1.1.0 | MEDIUM | 1.1.11 |
| chainguard-node | grype | GHSA-69rp-mmxg-f33g | minimatch 11.0.7 | MEDIUM | 11.0.23 |
| mariadb-11.4 | grype | CVE-2026-107495 | libssl3t64 3.0.13-0ubuntu3.17 | MEDIUM | — |
| mariadb-11.4 | grype | CVE-2026-107495 | openssl 3.0.13-0ubuntu3.17 | MEDIUM | — |
| mariadb-11.4 | grype | CVE-2026-133887 | libssl3t64 3.0.13-0ubuntu3.17 | MEDIUM | — |
| mariadb-11.4 | grype | CVE-2026-133887 | openssl 3.0.13-0ubuntu3.17 | MEDIUM | — |
| mariadb-11.4 | grype | CVE-2026-136763 | libssl3t64 3.0.13-0ubuntu3.17 | MEDIUM | — |
| mariadb-11.4 | grype | CVE-2026-136763 | openssl 3.0.13-0ubuntu3.17 | MEDIUM | — |
| mariadb-11.4 | grype | CVE-2026-162305 | libsqlite3-0 3.45.1-1ubuntu2.11 | MEDIUM | — |
| mariadb-11.4 | grype | CVE-2026-162306 | libsqlite3-0 3.45.1-1ubuntu2.11 | MEDIUM | — |
| mariadb-11.4 | grype | CVE-2026-162307 | libsqlite3-0 3.45.1-1ubuntu2.11 | MEDIUM | — |
| mariadb-11.4 | grype | CVE-2026-162312 | libsqlite3-0 3.45.1-1ubuntu2.11 | MEDIUM | — |

## Upstream tags

- Tag now points to a newer image than the pinned one: 39/61 (ubuntu-24.04, ubuntu-22.04, debian-13, debian-12, debian-12-slim, amazonlinux-2023, oraclelinux-9, busybox-1.37, python-3.13-slim, python-3.12-slim, python-3.13-alpine, python-3.12, node-22-slim, node-22-alpine, node-24)
- Tag lookups failed: 0

_Automated report. Counts are computed by scripts/daily_report.py from the committed data._
