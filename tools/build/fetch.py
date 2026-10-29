"""Fetch the Azerbaijan corpus from e-qanun.az into .cache/ (resumable; every answer is cached).

    python fetch.py catalogue      # the act lists for the Constitution, constitutional laws, laws and codes
    python fetch.py meta           # per act: framework/<id> (requisites: in-force date) and getVersions?id=<id>
    python fetch.py html [--workers 4]   # per act: the current text and every dated edition (Word HTML)
    python fetch.py related        # per act: getRelatedFrw (amending/repealing acts), for repealed acts only
    python fetch.py pack           # .cache/index.json.gz: the three answers above for every act, in one file

Types (api.e-qanun.az/all-type): 26 Constitution (only id 897, the 1995 Constitution, is post-Soviet and in
force), 27 referendum acts (the 2002, 2009 and 2016 amendments of the Constitution), 28 constitutional laws, 30 laws,
107 codes.

With `--set sublaws` (corpus_set.py) the same stages fetch the sub-laws into .cache-sublaws/: e-qanun's section of
normative legal acts below the laws, i.e. type 31 (decrees of the President, "Fərmanlar"), 32 (decisions of the
Cabinet of Ministers, "Qərarlar") and every child type of 33 (normative legal acts of central executive bodies, one
type per ministry, committee, service or agency, including bodies since abolished).
"""
import argparse
import json
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).parent
sys.path.insert(0, str(HERE))
import corpus_set  # noqa: E402
import eqanun  # noqa: E402

TYPES = {27: 'referendum-act', 28: 'constitutional-law', 30: 'law', 107: 'code'}
CONSTITUTION = 897
SUB_TYPES = {31: 'presidential-decree', 32: 'cabinet-decision'}
EXECUTIVE = 33          # parent type of the central executive bodies' normative acts
EXECUTIVE_KIND = 'executive-act'


def sub_types() -> dict[int, str]:
    """Type id -> kind for the sub-laws: 31, 32 and every child of 33 (from api.e-qanun.az/all-type, cached)."""
    allt = eqanun.cached_json('all-type.json', f'{eqanun.API}all-type')['data']
    out = dict(SUB_TYPES)
    for r in allt:
        if r.get('parentId') == EXECUTIVE:
            out[r['id']] = EXECUTIVE_KIND
    return out


def catalogue() -> list[dict]:
    out = []
    types = sub_types() if corpus_set.SUBLAWS else TYPES
    for t in sorted(types):
        rows, start = [], 0
        while True:
            url = (f'{eqanun.API}getDetailSearch?start={start}&length=1000&orderColumn=1&orderDirection=asc'
                   f'&title=true&specialDate=false&array={t}')
            code, body = eqanun.get(url)
            d = json.loads(body.decode('utf-8'))
            rows += d['data']
            if not d['data'] or len(rows) >= d['totalCount']:
                break
            start += 1000
        ids = {r['id'] for r in rows}
        print(f'type {t}: {len(rows)} rows, {len(ids)} ids (totalCount {d["totalCount"]})', flush=True)
        for r in rows:
            r['kind'] = types[t]
            r['type_id'] = t
        out += rows
    if corpus_set.SUBLAWS:
        return _save(out)
    code, body = eqanun.get(f'{eqanun.API}framework/{CONSTITUTION}')
    req = json.loads(body.decode('utf-8'))['data']['requisite']
    out.append({'id': CONSTITUTION, 'title': req['title'], 'citation': '', 'statusName': req['statusName'],
                'acceptDate': req['acceptDate'], 'typeName': req['typeName'], 'kind': 'constitution',
                'type_id': 26})
    return _save(out)


def _save(out: list[dict]) -> list[dict]:
    eqanun._ensure_cache()
    seen, uniq = set(), []
    for r in sorted(out, key=lambda r: (r['id'], r['type_id'])):
        if r['id'] not in seen:
            seen.add(r['id'])
            uniq.append(r)
    (eqanun.CACHE / 'catalogue.json').write_text(json.dumps(uniq, ensure_ascii=False, indent=0), 'utf-8')
    print(f'{len(uniq)} acts', flush=True)
    return uniq


def load_catalogue() -> list[dict]:
    return json.loads((eqanun.CACHE / 'catalogue.json').read_text('utf-8'))


def meta_one(act: dict) -> None:
    i = act['id']
    eqanun.cached_json(f'meta/{i}.json', f'{eqanun.API}framework/{i}')
    eqanun.cached_json(f'versions/{i}.json', f'{eqanun.API}getVersions?id={i}')


def related_one(act: dict) -> None:
    i = act['id']
    eqanun.cached_json(f'related/{i}.json', f'{eqanun.API}getRelatedFrw?id={i}&length=1000')


def html_paths(act: dict) -> list[str]:
    """Cache-relative paths ('frameworks/46/f_46944.html', 'versions/46/v_46944_3.html') for one act."""
    i = act['id']
    m = eqanun.read(f'meta/{i}.json')
    v = eqanun.read(f'versions/{i}.json')
    paths = []
    if m:
        url = (json.loads(m.decode('utf-8')).get('data') or {}).get('htmlUrl') or ''
        if url.startswith(eqanun.SITE + 'frameworks/'):
            paths.append(url[len(eqanun.SITE):])
    if v:
        for row in json.loads(v.decode('utf-8')).get('data') or []:
            hp = row.get('htmlPath') or ''
            if hp and not hp.split('/')[-1].startswith('f_'):
                paths.append('versions/' + hp)
    return paths


def html_one(path: str) -> None:
    eqanun.cached(f'html/{path}', eqanun.SITE + path, referer=True)


def run(fn, items, workers: int, label: str) -> None:
    t0 = time.time()
    done = 0
    with ThreadPoolExecutor(workers) as pool:
        for _ in pool.map(fn, items):
            done += 1
            if done % 250 == 0:
                s = eqanun.STATS
                print(f'  {label} {done}/{len(items)} {time.time() - t0:.0f}s requests={s["requests"]} '
                      f'MB={s["bytes"] / 1e6:.0f} retries={s["retries"]} missing={s["missing"]}', flush=True)
    print(f'{label}: {done} done in {time.time() - t0:.0f}s; {eqanun.STATS}', flush=True)


def pack(acts: list[dict]) -> None:
    """One file with every act's requisites, editions and related acts, so the builder opens one file, not 15,000
    (opening a small file costs about 10 ms on this machine)."""
    out = {}
    for x in acts:
        i = x['id']
        out[str(i)] = {k: (json.loads(b.decode('utf-8')) if (b := eqanun.read(f'{k}/{i}.json')) else None)
                       for k in ('meta', 'versions', 'related')}
    import gzip
    (eqanun.CACHE / 'index.json.gz').write_bytes(gzip.compress(json.dumps(out, ensure_ascii=False,
                                                                          sort_keys=True).encode('utf-8'), 6, mtime=0))
    print(f'packed {len(out)} acts', flush=True)


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument('stage', choices=['catalogue', 'meta', 'html', 'related', 'pack'])
    ap.add_argument('--workers', type=int, default=4)
    ap.add_argument('--only', help='comma-separated ids')
    a = ap.parse_args()
    if a.stage == 'catalogue':
        catalogue()
        return
    acts = load_catalogue()
    if a.only:
        keep = {int(x) for x in a.only.split(',')}
        acts = [x for x in acts if x['id'] in keep]
    if a.stage == 'pack':
        pack(acts)
    elif a.stage == 'meta':
        run(meta_one, acts, a.workers, 'meta')
    elif a.stage == 'related':
        run(related_one, [x for x in acts if x.get('statusName') != 'Qüvvədədir'], a.workers, 'related')
    else:
        # Largest acts first (codes, the Constitution), so the long downloads overlap.
        order = {'code': 0, 'constitution': 0, 'referendum-act': 1, 'constitutional-law': 1, 'law': 2,
                 'presidential-decree': 1, 'cabinet-decision': 1, 'executive-act': 1}
        pairs = sorted((order[x['kind']], p) for x in acts for p in html_paths(x))
        run(html_one, [p for _, p in pairs], a.workers, 'html')


if __name__ == '__main__':
    main()
