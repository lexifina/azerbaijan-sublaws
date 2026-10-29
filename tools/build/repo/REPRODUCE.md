# Reproducing this repository

Everything in this history comes from e-qanun.az and can be rebuilt from it. The same downloaded texts give the same commit hashes.

## What this build used

- Retrieved on {{TODAY}}: {{ACTS}} acts ({{DECREES}} decrees of the President, {{CABINET}} Cabinet of Ministers decisions, {{EXECUTIVE}} normative acts of {{ISSUERS}} central executive bodies; {{REPEALED}} of them repealed) and {{TEXTS}} texts (current texts plus dated editions).
- Requests: the type list (`all-type`), {{CATALOGUE_PAGES}} catalogue pages (`getDetailSearch`, one search per type: 31, 32 and every child type of 33), 2 per act for requisites and editions (`framework/<id>`, `getVersions?id=<id>`), 1 per repealed act for related acts (`getRelatedFrw`), and 1 per text.
- {{COMMITS}} commits on `main` ({{C_ORIGINAL}} with an act's own text, {{C_AMENDMENT}} amendment, {{C_REPEAL}} repeal, {{C_BASELINE}} baseline, {{C_SEVERAL}} several, {{C_UNEXPLAINED}} unexplained, and this documentation commit). A further {{FUTURE_COMMITS}} are on `future`.
- The sha256 of every downloaded text (the HTML as served) is in `data/texts-sha256.tsv`; the sha256 of that list is {{TEXTS_SHA256}}.
- Build scripts, copied to `tools/build/`, with their sha256:
  - `corpus_set.py` {{SHA_CORPUS_SET_PY}}
  - `eqanun.py` {{SHA_EQANUN_PY}}
  - `fetch.py` {{SHA_FETCH_PY}}
  - `parse_text.py` {{SHA_PARSE_TEXT_PY}}
  - `build.py` {{SHA_BUILD_PY}}
  - `docs.py` {{SHA_DOCS_PY}}
- Tools: Python {{V_PYTHON}} (standard library only); {{V_GIT}}.

## Fetch rate and terms

Neither e-qanun.az nor api.e-qanun.az has a robots.txt (both answer 404, checked again on {{TODAY}}), so there is no Crawl-delay and no rule for AI agents. The site has no terms-of-use page; its footer says "Bütün Haqqlar Qorunur" (all rights reserved). The JSON API needs no key. The text host answers 403 without a `Referer` header, so the fetcher sends the site's address, as a browser does. All requests came from one fetch process with at most 4 parallel connections, and asked for gzip (the API and text hosts did not compress).

## Steps

```sh
cd tools/build
python fetch.py catalogue --set sublaws   # .cache-sublaws/catalogue.json: types 31, 32 and the children of 33
python fetch.py meta --set sublaws        # .cache-sublaws/meta/<id>.json.gz, versions/<id>.json.gz
python fetch.py related --set sublaws     # .cache-sublaws/related/<id>.json.gz, for repealed acts
python fetch.py pack --set sublaws        # .cache-sublaws/index.json.gz: the three above in one file
python fetch.py html --set sublaws        # .cache-sublaws/html/frameworks/... and versions/...
python build.py ../../../azerbaijan-sublaws-rebuilt --set sublaws --today {{TODAY}}
python check_repo.py ../../../azerbaijan-sublaws-rebuilt --set sublaws
```

The builder also reads the laws' act list (`.cache/catalogue.json` and `.cache/index.json.gz`, from `python fetch.py catalogue`, `meta`, `related` and `pack` without `--set`), to credit changes that laws made to sub-laws. It does not need the laws' texts.

`--today` is the cache's retrieval day. It is required: it dates the documentation commit and divides `main` from `future`, so a rebuild never depends on the day it is run. The builder refuses to build into a directory that holds anything except an earlier build, and keeps the `origin` remote on a rebuild.

e-qanun adds editions as acts change, so a later fetch gives a longer history. To rebuild this exact history, use texts whose sha256 match `data/texts-sha256.tsv`.

## Decisions

- **Which acts:** every act of e-qanun's section of normative legal acts below the laws: type 31 (decrees of the President), type 32 (decisions of the Cabinet of Ministers) and every child of type 33 (normative legal acts of central executive bodies, one type per body, including bodies e-qanun marks as abolished), in force or repealed. e-qanun's own counts in `all-type` are {{ALLTYPE_31}} and {{ALLTYPE_32}} for types 31 and 32; its search returns {{DECREES}} and {{CABINET}}, and the build uses what the search returns. Presidential and Cabinet orders (types 84 and 85, "Sərəncamlar") are in e-qanun's section of other acts and are left out, as are the acts of other bodies.
- **Which texts:** the current text (`htmlUrl` of `framework/<id>`) and every edition in `getVersions` whose file is `v_<id>_<n>.html` or `c_<n>.html`, in that order (c_ first, then v_ by n). An act's first text is its original when it is `c_<n>` or `v_<id>_1`.
- **Dates:** the act's `effectDate`; where empty, its first "Dərc olunma tarixi" (publication date); where that is empty too, its `acceptDate`. Noon at +0400. Changes dated after `--today` go on `future`. Changes dated before the changed act itself took effect are moved to that day (`In-force-act:` keeps the act's own date).
- **Crediting:** see the README. A note's act is the first "D month YYYY-ci il [tarixli] N nömrəli" (or "YYYY-ci il D month") in each paragraph of the note, up to "deyilirdi" (where the quoted earlier wording starts); N may hold letters, slashes and dashes ("3-13/Q24/2026"). The first of Fərman, Qərar, Qanun, Konstitusiya Qanunu, Əmr or Sərəncam within 160 characters after the number names the kind of act, and only acts of that kind (Fərman: decrees; Qərar: Cabinet decisions and executive acts; Əmr: executive acts; Qanun: laws, codes and constitutional laws; Sərəncam: none) are matched, in the sub-laws and in the laws (`lexifina/azerbaijan-law`), preferring the act adopted on the note's date.
- **Repeal:** a repealed act's files are deleted on the in-force date of the act e-qanun lists as repealing it ("Ləğv edilib"). Repealed acts for which e-qanun names no repealing act are listed in `data/issues.csv` and left out.
- **Units:** an article starts at a paragraph that begins "Maddə N." outside quoted text; an act without articles is all in `title.md`. Each paragraph, list item or table row (cells joined by " | ") is one line. Endnote marks become `[^k]`, numbered per file, and the notes follow the text.
- **Normalised away:** runs of whitespace inside a line (collapsed to one space), soft hyphens and zero-width characters, and the publication references inside notes. Any other difference between two texts is a change.
- **Order:** by in-force date. A change printed in an earlier edition but taking effect after a change printed in a later one is re-applied by a three-way line merge onto the text then in force, or, where that fails, held back to the later commit (`Held-back:` / `Includes-held-back:`).

## What AI did

This repository was built by Claude Code with Claude Opus 5.5 (`claude-opus-5-5`), which wrote the scripts and this documentation. No AI model reads, writes, summarises or classifies any legal text, either at data-build time or at git-build time. Commit messages are generated by code from e-qanun's metadata.

## Verification

{{VERIFICATION}}
