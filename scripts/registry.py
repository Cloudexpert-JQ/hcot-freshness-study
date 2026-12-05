"""Minimal OCI registry client (stdlib only): resolve a tag to its digests.

Used at day 0 to pin each image, and daily to record whether the upstream tag
has moved to a new digest (the publisher rebuilt it). Anonymous access only.
"""
import json
import re
import time
import urllib.error
import urllib.parse
import urllib.request

ACCEPT = ", ".join([
    "application/vnd.oci.image.index.v1+json",
    "application/vnd.docker.distribution.manifest.list.v2+json",
    "application/vnd.oci.image.manifest.v1+json",
    "application/vnd.docker.distribution.manifest.v2+json",
])
INDEX_TYPES = {
    "application/vnd.oci.image.index.v1+json",
    "application/vnd.docker.distribution.manifest.list.v2+json",
}


def parse_ref(ref):
    """'host/repo/path:tag' or 'host/repo@sha256:..' -> (host, repo, tag_or_digest)."""
    if "@" in ref:
        name, ver = ref.split("@", 1)
    else:
        slash = ref.rfind("/")
        colon = ref.rfind(":")
        if colon > slash:
            name, ver = ref[:colon], ref[colon + 1:]
        else:
            name, ver = ref, "latest"
    host, _, repo = name.partition("/")
    if "." not in host and ":" not in host and host != "localhost":
        host, repo = "registry-1.docker.io", name if "/" in name else "library/" + name
    return host, repo, ver


def _token(www_auth, repo):
    params = dict(re.findall(r'(\w+)="([^"]*)"', www_auth))
    realm = params.pop("realm")
    params.setdefault("scope", f"repository:{repo}:pull")
    with urllib.request.urlopen(realm + "?" + urllib.parse.urlencode(params), timeout=30) as r:
        body = json.load(r)
    return body.get("token") or body.get("access_token")


def _get(host, repo, ver, accept=ACCEPT):
    url = f"https://{host}/v2/{repo}/manifests/{ver}"
    headers = {"Accept": accept}
    authed, backoff = False, 2
    for attempt in range(7):
        req = urllib.request.Request(url, headers=headers)
        try:
            with urllib.request.urlopen(req, timeout=30) as r:
                return r.headers.get("Docker-Content-Digest"), r.headers.get_content_type(), r.read()
        except urllib.error.HTTPError as e:
            auth = e.headers.get("WWW-Authenticate", "")
            if e.code == 401 and not authed and auth.lower().startswith("bearer"):
                headers["Authorization"] = "Bearer " + _token(auth[len("bearer "):], repo)
                authed = True
                continue
            if e.code in (429, 502, 503) and attempt < 6:  # registry rate limit: wait and retry
                ra = e.headers.get("Retry-After", "")
                time.sleep(min(int(ra), 60) if ra.isdigit() else backoff)
                backoff = min(backoff * 2, 60)
                continue
            raise
    raise RuntimeError("unreachable")


def resolve(ref, os_="linux", arch="amd64"):
    """Return {'index_digest', 'platform_digest', 'media_type'} for ref."""
    import hashlib
    host, repo, ver = parse_ref(ref)
    digest, ctype, body = _get(host, repo, ver)
    doc = json.loads(body)
    mtype = doc.get("mediaType") or ctype
    digest = digest or "sha256:" + hashlib.sha256(body).hexdigest()
    if mtype in INDEX_TYPES or "manifests" in doc:
        for m in doc.get("manifests", []):
            p = m.get("platform", {})
            if p.get("os") == os_ and p.get("architecture") == arch and not p.get("variant"):
                return {"index_digest": digest, "platform_digest": m["digest"], "media_type": mtype}
        raise LookupError(f"no {os_}/{arch} manifest in {ref}")
    return {"index_digest": None, "platform_digest": digest, "media_type": mtype}


def pinned(ref, platform_digest):
    host, repo, _ = parse_ref(ref)
    return f"{host}/{repo}@{platform_digest}"
