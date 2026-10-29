# Reproducing this repository

Everything in this history comes from e-qanun.az and can be rebuilt from it. The same downloaded texts give the same commit hashes.

## What this build used

- Retrieved on 2026-10-29: 22593 acts (9255 decrees of the President, 9292 Cabinet of Ministers decisions, 4046 normative acts of 48 central executive bodies; 1898 of them repealed) and 29347 texts (current texts plus dated editions).
- Requests: the type list (`all-type`), 72 catalogue pages (`getDetailSearch`, one search per type: 31, 32 and every child type of 33), 2 per act for requisites and editions (`framework/<id>`, `getVersions?id=<id>`), 1 per repealed act for related acts (`getRelatedFrw`), and 1 per text.
- 27350 commits on `main` (18812 with an act's own text, 3089 amendment, 751 repeal, 3965 baseline, 570 several, 162 unexplained, and this documentation commit). A further 23 are on `future`.
- The sha256 of every downloaded text (the HTML as served) is in `data/texts-sha256.tsv`; the sha256 of that list is 96b804279a8490203bae502a8796eaa11d43e95ec34190f44d7f5fe6614175a9.
- Build scripts, copied to `tools/build/`, with their sha256:
  - `corpus_set.py` fe422c1d0f41a6e97835e929952019c98310730dea2f726226c15fc05933125a
  - `eqanun.py` 8b70fb86ef5b10b681e8c252435e5eac47b7313b6869944f61d771369ae2cc23
  - `fetch.py` 07054e67f0810d46a13c97483115a4fed18895ade2e4fd8a8c80b3202bf1f242
  - `parse_text.py` 7c64ace2c28ee79e50b40a6134de72f5a6c9b4d341795700ebe41ec1792b2755
  - `build.py` f8dd40dc8976c155b4e166883293c87fbec30c32f92f23ab62313ecc7aa4d022
  - `docs.py` 54fdb401a5588bfa2bd06fe4be3394588b6e2a6050fae6ac753d71225c8dfc3e
- Tools: Python 3.12.10 (standard library only); git version 2.46.0.windows.1.

## Fetch rate and terms

Neither e-qanun.az nor api.e-qanun.az has a robots.txt (both answer 404, checked again on 2026-10-29), so there is no Crawl-delay and no rule for AI agents. The site has no terms-of-use page; its footer says "Bütün Haqqlar Qorunur" (all rights reserved). The JSON API needs no key. The text host answers 403 without a `Referer` header, so the fetcher sends the site's address, as a browser does. All requests came from one fetch process with at most 4 parallel connections, and asked for gzip (the API and text hosts did not compress).

## Steps

```sh
cd tools/build
python fetch.py catalogue --set sublaws   # .cache-sublaws/catalogue.json: types 31, 32 and the children of 33
python fetch.py meta --set sublaws        # .cache-sublaws/meta/<id>.json.gz, versions/<id>.json.gz
python fetch.py related --set sublaws     # .cache-sublaws/related/<id>.json.gz, for repealed acts
python fetch.py pack --set sublaws        # .cache-sublaws/index.json.gz: the three above in one file
python fetch.py html --set sublaws        # .cache-sublaws/html/frameworks/... and versions/...
python build.py ../../../azerbaijan-sublaws-rebuilt --set sublaws --today 2026-10-29
python check_repo.py ../../../azerbaijan-sublaws-rebuilt --set sublaws
```

The builder also reads the laws' act list (`.cache/catalogue.json` and `.cache/index.json.gz`, from `python fetch.py catalogue`, `meta`, `related` and `pack` without `--set`), to credit changes that laws made to sub-laws. It does not need the laws' texts.

`--today` is the cache's retrieval day. It is required: it dates the documentation commit and divides `main` from `future`, so a rebuild never depends on the day it is run. The builder refuses to build into a directory that holds anything except an earlier build, and keeps the `origin` remote on a rebuild.

e-qanun adds editions as acts change, so a later fetch gives a longer history. To rebuild this exact history, use texts whose sha256 match `data/texts-sha256.tsv`.

## Decisions

- **Which acts:** every act of e-qanun's section of normative legal acts below the laws: type 31 (decrees of the President), type 32 (decisions of the Cabinet of Ministers) and every child of type 33 (normative legal acts of central executive bodies, one type per body, including bodies e-qanun marks as abolished), in force or repealed. e-qanun's own counts in `all-type` are 9561 and 9709 for types 31 and 32; its search returns 9255 and 9292, and the build uses what the search returns. Presidential and Cabinet orders (types 84 and 85, "Sərəncamlar") are in e-qanun's section of other acts and are left out, as are the acts of other bodies.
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
