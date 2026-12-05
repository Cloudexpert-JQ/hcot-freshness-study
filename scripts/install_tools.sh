#!/usr/bin/env bash
# Install pinned scanner binaries and verify each against a recorded SHA-256.
# No third-party GitHub Actions are used: in March 2026 the trivy-action and
# setup-trivy tags were force-pushed to credential-stealing code
# (GHSA-69fq-xp46-6x23), which is exactly the failure this study is about.
# Digests below are the "digest" values GitHub reports for each release asset.
set -euo pipefail

TRIVY_VERSION=0.76.2
TRIVY_SHA256=bc0fc726e017b8927a62b2d3531d7a84ee01769daf5c99ed866dced54089fdbf
GRYPE_VERSION=0.122.1
GRYPE_SHA256=f1ba7e2917ee1395618de20a98da0aa7c0fb1788927797651047c50502a37538
SYFT_VERSION=1.57.2
SYFT_SHA256=ad92bd3ec1b94a3df01d4d0aec199afa9c42b72e86da436ff5f837914d32706b

BIN="${TOOLS_BIN:-$HOME/.local/bin}"
mkdir -p "$BIN"
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT

fetch() { # url sha256 binary-name
  local url="$1" sum="$2" name="$3" file="$tmp/$(basename "$1")"
  curl -fsSL --retry 3 -o "$file" "$url"
  echo "$sum  $file" | sha256sum -c - >/dev/null || { echo "CHECKSUM MISMATCH for $url" >&2; exit 1; }
  tar -xzf "$file" -C "$tmp" "$name"
  install -m 0755 "$tmp/$name" "$BIN/$name"
}

fetch "https://github.com/aquasecurity/trivy/releases/download/v${TRIVY_VERSION}/trivy_${TRIVY_VERSION}_Linux-64bit.tar.gz" "$TRIVY_SHA256" trivy
fetch "https://github.com/anchore/grype/releases/download/v${GRYPE_VERSION}/grype_${GRYPE_VERSION}_linux_amd64.tar.gz" "$GRYPE_SHA256" grype
fetch "https://github.com/anchore/syft/releases/download/v${SYFT_VERSION}/syft_${SYFT_VERSION}_linux_amd64.tar.gz" "$SYFT_SHA256" syft

echo "$BIN" >> "${GITHUB_PATH:-/dev/null}"
"$BIN/trivy" --version | head -1
"$BIN/grype" version | grep -E '^(Application|Version)' || true
"$BIN/syft" version | grep -E '^(Application|Version)' || true
