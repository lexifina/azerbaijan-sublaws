"""Fetching and caching for e-qanun.az (Unified Internet Electronic Database of Legal Acts, Ministry of Justice of the
Republic of Azerbaijan).

e-qanun.az is a Next.js site backed by an open JSON API at api.e-qanun.az (no key; the SPA asks /token only for
favourites). Texts are Word-exported HTML (windows-1251 or utf-8) under e-qanun.az/frameworks/ (current text) and
e-qanun.az/versions/ (dated editions). The HTML host refuses requests without a Referer (HTTP 403), so we send the
site's own address, as a browser does. Neither host has a robots.txt (both 404, checked 2026-10-28) and no
Crawl-delay is set; we keep to 4 parallel requests.

Every answer is cached gzip-compressed under .cache/ (self-gitignored), negative answers included, so later runs read
from disk.
"""
import gzip
import json
import sys
import threading
import time
import urllib.error
import urllib.request
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
import corpus_set  # noqa: E402

CACHE = HERE / ('.cache-sublaws' if corpus_set.SUBLAWS else '.cache')
LAWS_CACHE = HERE / '.cache'        # the laws set's cache: the sub-laws builder reads its act list to resolve notes
API = 'https://api.e-qanun.az/'
SITE = 'https://e-qanun.az/'
UA = 'Mozilla/5.0 (compatible; lexifina-git-law/1.0; +https://lexifina.com)'
STATS = {'requests': 0, 'bytes': 0, 'retries': 0, 'missing': 0}
_LOCK = threading.Lock()


def _ensure_cache() -> None:
    CACHE.mkdir(exist_ok=True)
    gi = CACHE / '.gitignore'
    if not gi.exists():
        gi.write_text('*\n', 'utf-8')


def get(url: str, referer: bool = False, timeout: int = 300) -> tuple[int, bytes]:
    headers = {'User-Agent': UA, 'Accept-Encoding': 'gzip', 'Accept-Language': 'AZ'}
    if referer:
        headers['Referer'] = SITE
    last = None
    for attempt in range(6):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=headers), timeout=timeout) as r:
                body = r.read()
                if r.headers.get('Content-Encoding') == 'gzip':
                    body = gzip.decompress(body)
                with _LOCK:
                    STATS['requests'] += 1
                    STATS['bytes'] += len(body)
                return r.status, body
        except urllib.error.HTTPError as e:
            with _LOCK:
                STATS['requests'] += 1
            if e.code in (404, 403, 400):
                return e.code, b''
            last = e
        except Exception as e:  # noqa: BLE001 - network errors are retried
            last = e
        with _LOCK:
            STATS['retries'] += 1
        time.sleep(3 + attempt * 6)
    raise RuntimeError(f'GET {url} failed: {last}')


def cached(rel: str, url: str, referer: bool = False) -> bytes | None:
    """Body at url via .cache/<rel>.gz; None (cached as an empty .miss file) when the server says it is not there."""
    _ensure_cache()
    p = CACHE / (rel + '.gz')
    miss = CACHE / (rel + '.miss')
    if p.exists():
        return gzip.decompress(p.read_bytes())
    if miss.exists():
        return None
    code, body = get(url, referer)
    p.parent.mkdir(parents=True, exist_ok=True)
    if code != 200 or not body:
        miss.write_text(str(code), 'utf-8')
        with _LOCK:
            STATS['missing'] += 1
        return None
    tmp = p.with_suffix('.tmp')
    tmp.write_bytes(gzip.compress(body, 6, mtime=0))
    tmp.replace(p)
    return body


def cached_json(rel: str, url: str) -> dict | None:
    b = cached(rel, url)
    return None if b is None else json.loads(b.decode('utf-8'))


def read(rel: str) -> bytes | None:
    p = CACHE / (rel + '.gz')
    return gzip.decompress(p.read_bytes()) if p.exists() else None
