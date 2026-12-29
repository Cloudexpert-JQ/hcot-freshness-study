# Daily report — 2026-12-29

Study day 24.4 · 61 images pinned 2026-12-05 04:52 UTC · columns are **trivy / grype**

## Run health (last 24 h)

- Rescans: 6 of 6 expected — OK
  - 2026-12-28T14:42:26Z: 83317 findings, 0 scan errors; trivy DB 2026-12-28T13:15, grype DB 2026-12-28T06:27
  - 2026-12-28T18:42:22Z: 83317 findings, 0 scan errors; trivy DB 2026-12-28T13:15, grype DB 2026-12-28T06:27
  - 2026-12-28T22:42:21Z: 83413 findings, 0 scan errors; trivy DB 2026-12-28T19:13, grype DB 2026-12-28T06:27
  - 2026-12-29T02:42:09Z: 83497 findings, 0 scan errors; trivy DB 2026-12-29T01:15, grype DB 2026-12-28T06:27
  - 2026-12-29T06:42:15Z: 83497 findings, 0 scan errors; trivy DB 2026-12-29T01:15, grype DB 2026-12-28T06:27
  - 2026-12-29T10:42:18Z: 83795 findings, 0 scan errors; trivy DB 2026-12-29T07:14, grype DB 2026-12-29T06:20

## Findings on unchanged images

| | day 0 | 24 h ago | now |
|---|---|---|---|
| all findings | 42060 / 24667 | 55207 / 28110 | 55387 / 28408 |
| critical/high with fix | 1927 / 1580 | 4292 / 2779 | 4397 / 2881 |
| in language packages | 776 / 1176 | 914 / 1512 | 914 / 1515 |

- New since day 0: 13522 / 4884 (critical/high with fix: 1196 / 594)
- New in last 24 h: 180 / 299; no longer reported: 0 / 1

## Illustrative gate (no critical/high with a fix)

- trivy: passed at day 0 19/61, still passing 5; day-0 pass no longer true for 14 (amazonlinux-2023, chainguard-node, chainguard-python, node-exporter, oraclelinux-9, perl-5.40, python-3.12, rabbitmq-4-management, redis-8, temurin-17-jdk, temurin-21-jre, tomcat-10.1-jdk21)
- grype: passed at day 0 26/61, still passing 4; day-0 pass no longer true for 22 (amazonlinux-2023, chainguard-python, debian-13, haproxy-3.0, httpd-2.4, memcached-1.6, node-exporter, perl-5.40, php-8.3-fpm, php-8.4-apache, python-3.12, python-3.12-slim)

## New in the last 24 h (top 15 by severity)

| image | scanner | id | package | sev | fix |
|---|---|---|---|---|---|
| almalinux-9 | grype | CVE-2026-160591 | vim-minimal 2:8.2.2637-43.el9_9 | HIGH | — |
| golang-1.24 | grype | CVE-2026-161184 | openssh-client 1:10.0p1-7 | HIGH | — |
| node-24 | grype | CVE-2026-161184 | openssh-client 1:9.2p1-2+deb12u10 | HIGH | — |
| perl-5.40 | grype | CVE-2026-161184 | openssh-client 1:10.0p1-7+deb13u4 | HIGH | — |
| python-3.12 | grype | CVE-2026-161184 | openssh-client 1:10.0p1-7+deb13u4 | HIGH | — |
| redis-8 | grype | CVE-2026-156562 | redis 8.12.1 | HIGH | — |
| almalinux-9 | grype | CVE-2026-160589 | vim-minimal 2:8.2.2637-43.el9_9 | MEDIUM | — |
| almalinux-9 | grype | CVE-2026-160590 | vim-minimal 2:8.2.2637-43.el9_9 | MEDIUM | — |
| almalinux-9 | grype | CVE-2026-160592 | vim-minimal 2:8.2.2637-43.el9_9 | MEDIUM | — |
| almalinux-9 | grype | CVE-2026-160593 | vim-minimal 2:8.2.2637-43.el9_9 | MEDIUM | — |
| almalinux-9 | grype | CVE-2026-160641 | vim-minimal 2:8.2.2637-43.el9_9 | MEDIUM | — |
| golang-1.24 | grype | CVE-2026-161179 | openssh-client 1:10.0p1-7 | MEDIUM | — |
| golang-1.24 | grype | CVE-2026-161192 | openssh-client 1:10.0p1-7 | MEDIUM | — |
| golang-1.24 | grype | CVE-2026-161193 | openssh-client 1:10.0p1-7 | MEDIUM | — |
| golang-1.24 | grype | CVE-2026-161195 | openssh-client 1:10.0p1-7 | MEDIUM | — |

## Upstream tags

- Tag now points to a newer image than the pinned one: 39/61 (ubuntu-24.04, ubuntu-22.04, debian-13, debian-12, debian-12-slim, amazonlinux-2023, oraclelinux-9, busybox-1.37, python-3.13-slim, python-3.12-slim, python-3.13-alpine, python-3.12, node-22-slim, node-22-alpine, node-24)
- Tag lookups failed: 0

_Automated report. Counts are computed by scripts/daily_report.py from the committed data._
