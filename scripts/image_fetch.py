"""fetch_image.py - download free-licensed featured images.

Sources (both free, no API key required):
  1. Wikimedia Commons API
  2. Openverse API (aggregates CC media from Flickr, museums, Wikimedia, ...)

Both sources are rate-limit friendly: requests are spaced apart, 429 responses
honour Retry-After, and search results are cached locally for 7 days.
"""
import json
import os
import re
import time
import urllib.error
import urllib.parse
import urllib.request

COMMOM_LICENSES = {"cc0", "public domain", "cc by", "cc by-sa", "cc by 4.0", "pd", "public domain dedication"}
OPENVERSE_LICENSES = {"cc0", "pdm", "by", "by-sa"}

IMAGE_EXTENSIONS = {".jpg", ".jpeg", ".png", ".webp", ".gif", ".jfif", ".svg", ".tif", ".tiff"}

USER_AGENT = "KojoOnigiriBlog/1.0 (https://kojoonigiri.biz.id/blogs; contact: admin@kojoonigiri.biz.id)"

CACHE_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), ".image_search_cache.json")
CACHE_TTL = 7 * 24 * 3600
MIN_INTERVAL = 1.5  # minimal seconds between outgoing requests

_last_request = 0.0


def _license_ok(lic):
    """Accept free-for-commercial licences; reject NC/ND variants."""
    lic = str(lic).lower().strip()
    if not lic:
        return False
    compact = lic.replace(" ", "").replace("-", "")
    if "nc" in compact or "nd" in compact:
        return False
    return any(compact.startswith(prefix) for prefix in
               ("cc0", "ccby", "publicdomain", "pd"))


def _is_image_url(url):
    """True if the URL points to an image file."""
    if not url:
        return False
    parsed = urllib.parse.urlparse(url)
    ext = os.path.splitext(parsed.path)[1].lower()
    return ext in IMAGE_EXTENSIONS


def _polite_wait():
    """Space out requests so we don't trigger 429 throttling."""
    global _last_request
    delta = time.time() - _last_request
    if delta < MIN_INTERVAL:
        time.sleep(MIN_INTERVAL - delta)
    _last_request = time.time()


def _open_with_retry(req, timeout):
    """Open URL with backoff; honours Retry-After on HTTP 429."""
    delay = 5
    for attempt in range(4):
        _polite_wait()
        try:
            return urllib.request.urlopen(req, timeout=timeout)
        except urllib.error.HTTPError as exc:
            retryable = exc.code in (429, 500, 502, 503, 504)
            if retryable and attempt < 3:
                wait = delay
                if exc.code == 429:
                    ra = exc.headers.get("Retry-After", "")
                    if ra.isdigit():
                        wait = min(int(ra), 60)
                time.sleep(wait)
                delay *= 2
                continue
            raise
        except (urllib.error.URLError, TimeoutError, OSError):
            if attempt < 3:
                time.sleep(delay)
                delay *= 2
                continue
            raise
    raise RuntimeError("retry exhausted")


def _load_cache():
    if not os.path.exists(CACHE_FILE):
        return {}
    try:
        with open(CACHE_FILE, encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return {}


def _save_cache(cache):
    try:
        with open(CACHE_FILE, "w", encoding="utf-8") as f:
            json.dump(cache, f, ensure_ascii=False)
    except Exception as exc:
        print(f"  [WARN] cache write skipped: {exc}")


def _cached(source, query, refresh=False):
    if refresh:
        return None
    entry = _load_cache().get(f"{source}:{query}")
    if entry and time.time() - entry.get("ts", 0) < entry.get("ttl", CACHE_TTL):
        return entry.get("data", [])
    return None


def _put_cache(source, query, data, ttl=CACHE_TTL):
    cache = _load_cache()
    cache[f"{source}:{query}"] = {"ts": time.time(), "ttl": ttl, "data": data}
    _save_cache(cache)


def _search_wikimedia(query, limit=50):
    params = {
        "action": "query", "format": "json",
        "generator": "search", "gsrsearch": query,
        "gsrnamespace": 6, "gsrlimit": limit,
        "prop": "imageinfo", "iiprop": "url|extmetadata|size",
    }
    req = urllib.request.Request(
        "https://commons.wikimedia.org/w/api.php?" + urllib.parse.urlencode(params),
        headers={"User-Agent": USER_AGENT},
    )
    with _open_with_retry(req, 30) as r:
        raw = json.load(r)
    out = []
    for page in raw.get("query", {}).get("pages", {}).values():
        ii = page.get("imageinfo")
        if not ii:
            continue
        info = ii[0]
        ext = info.get("extmetadata", {})
        lic = str(ext.get("LicenseShortName", {}).get("value", "")).lower()
        if not _license_ok(lic):
            continue
        url = info.get("thumburl") or info.get("url")
        if not _is_image_url(url):
            continue
        out.append({
            "title": page.get("title", ""),
            "url": url,
            "license": lic,
            "width": info.get("width"),
            "height": info.get("height"),
            "source": "wikimedia",
        })
    return out


def _search_openverse(query, limit=50):
    params = {
        "q": query, "page_size": min(limit, 20),
        "license": "cc0,pdm,by,by-sa",
    }
    req = urllib.request.Request(
        "https://api.openverse.org/v1/images/?" + urllib.parse.urlencode(params),
        headers={"User-Agent": USER_AGENT},
    )
    with _open_with_retry(req, 30) as r:
        raw = json.load(r)
    out = []
    for item in raw.get("results", []):
        lic = str(item.get("license", "")).lower()
        if lic not in OPENVERSE_LICENSES:
            continue
        url = item.get("url")
        if not _is_image_url(url):
            continue
        version = str(item.get("license_version") or "").strip()
        out.append({
            "title": item.get("title", ""),
            "url": url,
            "license": f"{lic} {version}".strip(),
            "width": item.get("width"),
            "height": item.get("height"),
            "source": "openverse",
        })
    return out


def search(query, refresh=False):
    """Return free-licensed image candidates from Wikimedia + Openverse.

    A failing source is skipped (non-fatal), so one 429 cannot abort the run.
    """
    results = []
    for source, fn in (("wikimedia", _search_wikimedia), ("openverse", _search_openverse)):
        data = _cached(source, query, refresh=refresh)
        if data is None:
            try:
                data = fn(query)
                _put_cache(source, query, data)
            except Exception as exc:
                print(f"  [WARN] sumber {source} gagal: {exc}")
                # Negative cache: don't retry a throttled source for 30 minutes.
                _put_cache(source, query, [], ttl=1800)
                data = []
        results.extend(data)

    seen = set()
    unique = []
    for item in results:
        if item["url"] in seen:
            continue
        seen.add(item["url"])
        unique.append(item)
    return unique


def download(url, dest):
    """Download image (with redirects) to dest. Returns True on success."""
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    with _open_with_retry(req, 40) as r, open(dest, "wb") as f:
        f.write(r.read())
    return os.path.exists(dest)
