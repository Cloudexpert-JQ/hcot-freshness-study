# Daily report — 2026-12-10

Study day 5.4 · 61 images pinned 2026-12-05 04:52 UTC · columns are **trivy / grype**

## Run health (last 24 h)

- Rescans: 5 of 6 expected — OK
  - 2026-12-09T18:41:52Z: 69880 findings, 0 scan errors; trivy DB 2026-12-09T13:20, grype DB 2026-12-09T06:24
  - 2026-12-10T00:42:13Z: 69902 findings, 0 scan errors; trivy DB 2026-12-09T19:19, grype DB 2026-12-09T06:24
  - 2026-12-10T04:41:49Z: 70036 findings, 0 scan errors; trivy DB 2026-12-10T01:14, grype DB 2026-12-09T06:24
  - 2026-12-10T08:41:44Z: 70652 findings, 0 scan errors; trivy DB 2026-12-10T07:07, grype DB 2026-12-10T06:26
  - 2026-12-10T12:41:55Z: 70652 findings, 0 scan errors; trivy DB 2026-12-10T09:47, grype DB 2026-12-10T06:26

## Findings on unchanged images

| | day 0 | 24 h ago | now |
|---|---|---|---|
| all findings | 42060 / 24667 | 45516 / 24364 | 45786 / 24866 |
| critical/high with fix | 1927 / 1580 | 3434 / 2091 | 3454 / 2265 |
| in language packages | 776 / 1176 | 902 / 1197 | 902 / 1197 |

- New since day 0: 3773 / 1215 (critical/high with fix: 433 / 155)
- New in last 24 h: 270 / 529; no longer reported: 0 / 27

## Illustrative gate (no critical/high with a fix)

- trivy: passed at day 0 19/61, still passing 7; day-0 pass no longer true for 12 (amazonlinux-2023, chainguard-node, oraclelinux-9, perl-5.40, python-3.12, rabbitmq-4-management, redis-8, temurin-17-jdk, temurin-21-jre, tomcat-10.1-jdk21, ubuntu-22.04, ubuntu-24.04)
- grype: passed at day 0 26/61, still passing 6; day-0 pass no longer true for 20 (amazonlinux-2023, debian-13, haproxy-3.0, httpd-2.4, memcached-1.6, perl-5.40, php-8.3-fpm, php-8.4-apache, python-3.12, python-3.12-slim, python-3.13-slim, redis-8)

## New in the last 24 h (top 15 by severity)

| image | scanner | id | package | sev | fix |
|---|---|---|---|---|---|
| almalinux-9 | trivy | CVE-2026-124851 | libzstd 1.5.5-1.el9 | HIGH | 1.5.5-1.el9_9.1 |
| almalinux-9 | trivy | CVE-2026-82049 | python3 3.9.25-16.el9_9 | HIGH | 3.9.25-17.el9_9.1 |
| almalinux-9 | trivy | CVE-2026-82049 | python3-libs 3.9.25-16.el9_9 | HIGH | 3.9.25-17.el9_9.1 |
| amazonlinux-2023 | grype | ALAS2023-2026-3597 | glibc 2.34-231.amzn2023.0.6 | HIGH | 2.34-231.amzn2023.0.8 |
| amazonlinux-2023 | grype | ALAS2023-2026-3597 | glibc-common 2.34-231.amzn2023.0.6 | HIGH | 2.34-231.amzn2023.0.8 |
| amazonlinux-2023 | grype | ALAS2023-2026-3597 | glibc-minimal-langpack 2.34-231.amzn2023.0.6 | HIGH | 2.34-231.amzn2023.0.8 |
| amazonlinux-2023 | grype | ALAS2023-2026-3601 | libyaml 0.2.5-5.amzn2023.0.2 | HIGH | 0.2.5-5.amzn2023.0.3 |
| amazonlinux-2023 | trivy | CVE-2026-136270 | glibc 2.34-231.amzn2023.0.6 | HIGH | 2.34-231.amzn2023.0.8 |
| amazonlinux-2023 | trivy | CVE-2026-136270 | glibc-common 2.34-231.amzn2023.0.6 | HIGH | 2.34-231.amzn2023.0.8 |
| amazonlinux-2023 | trivy | CVE-2026-136270 | glibc-minimal-langpack 2.34-231.amzn2023.0.6 | HIGH | 2.34-231.amzn2023.0.8 |
| amazonlinux-2023 | trivy | CVE-2026-44842 | libyaml 0.2.5-5.amzn2023.0.2 | HIGH | 0.2.5-5.amzn2023.0.3 |
| chainguard-node | trivy | CVE-2026-140118 | node-gyp 13.1.0-r2 | HIGH | 13.2.0-r0 |
| chainguard-node | grype | CVE-2026-140118 | node-gyp 13.1.0-r2 | HIGH | 13.2.0-r0 |
| chainguard-node | trivy | CVE-2026-140119 | node-gyp 13.1.0-r2 | HIGH | 13.2.0-r0 |
| chainguard-node | grype | CVE-2026-140119 | node-gyp 13.1.0-r2 | HIGH | 13.2.0-r0 |

## Upstream tags

- Tag now points to a newer image than the pinned one: 18/61 (amazonlinux-2023, oraclelinux-9, python-3.13-alpine, node-22-slim, node-22-alpine, node-24, nginx-mainline-alpine, httpd-2.4, redis-8, postgres-16-alpine, mysql-8.4, mongo-8.0, rabbitmq-4-management, traefik-v3, wordpress-php8.3)
- Tag lookups failed: 1

_Automated report. Counts are computed by scripts/daily_report.py from the committed data._
