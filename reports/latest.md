# Daily report — 2027-01-02

Study day 28.4 · 61 images pinned 2026-12-05 04:52 UTC · columns are **trivy / grype**

## Run health (last 24 h)

- Rescans: 5 of 6 expected — OK
  - 2027-01-01T20:42:07Z: 88014 findings, 0 scan errors; trivy DB 2026-12-31T07:08, grype DB 2027-01-01T06:21
  - 2027-01-02T00:42:06Z: 88014 findings, 0 scan errors; trivy DB 2026-12-31T07:08, grype DB 2027-01-01T06:21
  - 2027-01-02T04:42:06Z: 88014 findings, 0 scan errors; trivy DB 2026-12-31T07:08, grype DB 2027-01-01T06:21
  - 2027-01-02T08:42:19Z: 88410 findings, 0 scan errors; trivy DB 2026-12-31T07:08, grype DB 2027-01-02T06:18
  - 2027-01-02T13:43:47Z: 88410 findings, 0 scan errors; trivy DB 2026-12-31T07:08, grype DB 2027-01-02T06:18

## Findings on unchanged images

| | day 0 | 24 h ago | now |
|---|---|---|---|
| all findings | 42060 / 24667 | 57937 / 30077 | 57937 / 30473 |
| critical/high with fix | 1927 / 1580 | 4987 / 3090 | 4987 / 3090 |
| in language packages | 776 / 1176 | 1001 / 1640 | 1001 / 1639 |

- New since day 0: 16072 / 6951 (critical/high with fix: 1582 / 601)
- New in last 24 h: 0 / 407; no longer reported: 0 / 11

## Illustrative gate (no critical/high with a fix)

- trivy: passed at day 0 19/61, still passing 5; day-0 pass no longer true for 14 (amazonlinux-2023, chainguard-node, chainguard-python, node-exporter, oraclelinux-9, perl-5.40, python-3.12, rabbitmq-4-management, redis-8, temurin-17-jdk, temurin-21-jre, tomcat-10.1-jdk21)
- grype: passed at day 0 26/61, still passing 4; day-0 pass no longer true for 22 (amazonlinux-2023, chainguard-python, debian-13, haproxy-3.0, httpd-2.4, memcached-1.6, node-exporter, perl-5.40, php-8.3-fpm, php-8.4-apache, python-3.12, python-3.12-slim)

## New in the last 24 h (top 15 by severity)

| image | scanner | id | package | sev | fix |
|---|---|---|---|---|---|
| chainguard-python | grype | CVE-2026-159452 | sqlite-libs 3.54.1-r1 | HIGH | — |
| python-3.13-alpine | grype | CVE-2026-159452 | sqlite-libs 3.53.4-r0 | HIGH | — |
| almalinux-9 | grype | CVE-2026-136763 | openssl 1:3.5.9-1.el9_9 | MEDIUM | — |
| almalinux-9 | grype | CVE-2026-136763 | openssl-fips-provider 1:3.5.9-1.el9_9 | MEDIUM | — |
| almalinux-9 | grype | CVE-2026-136763 | openssl-libs 1:3.5.9-1.el9_9 | MEDIUM | — |
| chainguard-node | grype | CVE-2026-162274 | npm-12 12.2.3-r2 | MEDIUM | 12.2.3-r7 |
| chainguard-node | grype | CVE-2026-162277 | npm-12 12.2.3-r2 | MEDIUM | 12.2.3-r7 |
| chainguard-python | grype | CVE-2026-159445 | sqlite-libs 3.54.1-r1 | MEDIUM | — |
| chainguard-python | grype | CVE-2026-159446 | sqlite-libs 3.54.1-r1 | MEDIUM | — |
| chainguard-python | grype | CVE-2026-159447 | sqlite-libs 3.54.1-r1 | MEDIUM | — |
| chainguard-python | grype | CVE-2026-159448 | sqlite-libs 3.54.1-r1 | MEDIUM | — |
| chainguard-python | grype | CVE-2026-159449 | sqlite-libs 3.54.1-r1 | MEDIUM | — |
| chainguard-python | grype | CVE-2026-159450 | sqlite-libs 3.54.1-r1 | MEDIUM | — |
| chainguard-python | grype | CVE-2026-159451 | sqlite-libs 3.54.1-r1 | MEDIUM | — |
| chainguard-python | grype | CVE-2026-159453 | sqlite-libs 3.54.1-r1 | MEDIUM | — |

## Upstream tags

- Tag now points to a newer image than the pinned one: 39/61 (ubuntu-24.04, ubuntu-22.04, debian-13, debian-12, debian-12-slim, amazonlinux-2023, oraclelinux-9, busybox-1.37, python-3.13-slim, python-3.12-slim, python-3.13-alpine, python-3.12, node-22-slim, node-22-alpine, node-24)
- Tag lookups failed: 0

_Automated report. Counts are computed by scripts/daily_report.py from the committed data._
