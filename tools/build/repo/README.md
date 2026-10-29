# Azerbaijani sub-laws, change by change

The normative legal acts of the Republic of Azerbaijan below the laws, as a git repository: {{DECREES}} decrees of the President ("Fərmanlar"), {{CABINET}} decisions of the Cabinet of Ministers ("Qərarlar") and {{EXECUTIVE}} normative legal acts of {{ISSUERS}} central executive bodies (ministries, state committees, services and agencies, including bodies since abolished), in force and repealed, from [e-qanun.az](https://e-qanun.az), the Unified Internet Electronic Database of Legal Acts of the Ministry of Justice. Every change is a commit credited to the act that made it and dated the day it took effect, at noon Baku time. The text is the Azerbaijani original, the authoritative text.

The Constitution, referendum acts, constitutional laws, codes and laws are in the companion repository `lexifina/azerbaijan-law` (`az/national/acts`), built the same way by the same scripts.

On `main`, the record runs from {{FIRST}} to {{LAST}} in {{COMMITS}} commits, built from {{TEXTS}} texts: each act's current text plus every dated edition e-qanun keeps of it. A further {{FUTURE_COMMITS}} commits take effect after the build day ({{TODAY}}) and sit on the `future` branch.

## A lawyer's questions as git commands

| Question | Command |
| --- | --- |
{{EXAMPLE_ROWS}}
| What takes effect after today | `git log main..future` |
| The list of acts, with their issuers and e-qanun links | [`acts.csv`](acts.csv) |

Use `tools/in_force_on.py` for "on this date" questions rather than `git log --before`. It picks the text by the `In-force:` trailer, so it is right in any time zone. If you use raw git, write the time out in full: `git rev-list -1 --before="2022-01-01T23:59:59+04:00" main`. Pass `-c core.quotepath=false` to git when scanning paths.

Folders are `presidential-decree/`, `cabinet-decision/` and `executive-act/`, and each act's folder is named after its e-qanun number, the `N` in `e-qanun.az/framework/N`. The issuing body of each executive act is in `acts.csv` and in its author name. Most sub-laws have no articles: a decree or decision is a list of numbered points, often approving rules, a regulation or a statute printed after it, so the whole act is one file, `title.md`, with one paragraph per line. An act that is divided into articles ("Maddə N."; {{WITH_ARTICLES}} acts) has one file per article (`madde-4.md`) and `title.md` for the text before the first article.

Each file ends with e-qanun's notes, renumbered `[^1]`, `[^2]` ... per file, with the note's mark kept where e-qanun prints it. A note names the act that made a change and often quotes the earlier wording ("Əvvəlki redaksiyada deyilirdi: ..."). The official-publication reference inside each note is removed, because e-qanun fills it in over the months after a change; the act's publication date is in the commit's `Published:` trailer.

## The dates, and which one we use

**Commits are dated by the day the change took effect**: e-qanun's in-force date for the act that made it ("Qüvvəyə minmə tarixi"). Where e-qanun gives none ({{IN_FORCE_FROM_PUBLICATION}} acts), the act's first official publication is used, since normative acts take effect on the day of their official publication unless they set a later date (Constitutional Law on Normative Legal Acts, No. 21-IVKQ, article 85.1); the `In-force-basis:` trailer says which. The adoption date is in `Adopted:`, the first publication in `Published:`. A note naming an act that is in neither e-qanun list (a presidential order, "Sərəncam", for example) dates that change by the act's adoption date.

**Changes that take effect after the build day** are on the branch `future`, which starts at the tip of `main` and is never merged into it.

## What "author" means

The author of a commit is the act that made the change, at an address that cannot exist, for example `Fərman 48 (09.02.2009) <48-20090209-12345@e-qanun.invalid>`, `NK Qərarı 358 (26.10.2026) <...>` (a Cabinet of Ministers decision) or `Ədliyyə Nazirliyi 3-13/Q24/2026 (04.09.2026) <...>` (an executive body's act, named by its issuer). The date is the act's adoption date. A change made by a law is credited to the law, under the same name it has in `lexifina/azerbaijan-law` (`Qanun 452-VIIQD (14.07.2026)`); there are {{C_BY_LAWS}} such commits. So `git blame` names, for each paragraph, the act that last wrote it. One commit holds everything one act changed on one day, across every act it touched, together with the act's own text when it took effect.

Presidential decrees and Cabinet decisions are numbered in separate series, so the same number can belong to a decree and a decision of the same day. Each note names the kind of act ("... 48 nömrəli Fərmanı ilə", "... Qərarı ilə", "... Qanunu ilə"), and only acts of that kind are matched.

e-qanun's dated editions do not say which act each edition is for. The builder reads the notes instead: a changed file whose notes newly name one act is credited to that act (`Evidence: e-qanun note`, {{EVIDENCE_NOTE}} changes). Where a file's notes newly name several acts, each changed block of lines goes to the one act named by the note marks on those lines (`Evidence: e-qanun note on the changed lines`, {{EVIDENCE_LINES}}). A changed file whose notes name no new act goes to the one act newly named anywhere in that edition, if there is exactly one (`Evidence: e-qanun edition`, {{EVIDENCE_EDITION}}). What remains is labelled and credited to no act; it is authored by `e-qanun.az (Ministry of Justice of Azerbaijan)`:

- `Kind: several` ({{C_SEVERAL}} commits): lines changed between two editions whose note marks name several acts (or none, while the file's notes name several). Each act is listed in a `Candidate:` trailer, and the commit is dated by the latest of them.
- `Kind: unexplained` ({{C_UNEXPLAINED}} commits): the text changed but no note names an act (often e-qanun correcting its own text). Dated by the e-qanun edition.
- `Kind: baseline` ({{C_BASELINE}} commits): see below.

Blame credits whole paragraphs. A paragraph changed by two acts names only the later one, so use `git log -p --word-diff` to see each act's words.

## What it does not show

- **Wording older than e-qanun's first kept text.** e-qanun keeps dated editions mostly from 2021, and the act as adopted for {{WITH_ORIGINAL}} of the {{ACTS}} acts. For the rest, the first text is a later consolidation. If that text carries no amendment note it is the act's original text, dated by the act's own in-force date. A file that does carry notes was changed before that consolidation and its earlier wording is not in the source (the notes often quote it): it appears only from the in-force date of the latest act its notes name, in a `Kind: baseline` commit that lists those acts as `Candidate:`. Because most sub-laws are a single file, an amended sub-law with no kept original appears whole on that date, so for an early date it is missing rather than wrong.
- Acts outside e-qanun's section of normative acts below the laws: presidential and Cabinet orders ("Sərəncamlar"), decisions of the Milli Məclis, the Constitutional Court, the Central Bank, the Central Election Commission, local bodies and the rest. They are not in this build.
- Texts e-qanun could not serve or we could not read ({{ISSUES}} issues, in [`data/issues.csv`](data/issues.csv)), and repealed acts for which e-qanun names no repealing act (left out, and listed there too).
- e-qanun's links, images and its Russian and English translations.

This repository is a research aid and is not an official publication. For the authoritative text, see the act at the `Source:` link.

## How it is checked

- The text at the tip of `future` (or `main`) equals e-qanun's current text of every act, file for file, and repealed acts are gone.
- Every word of each source text is in the files built from it (`tools/build/check_repo.py --set sublaws`).
- `tools/in_force_on.py` was compared with e-qanun's own dated editions for several acts and dates.
- Every commit's trailers parse with `git interpret-trailers --parse`; `main` has no merge commits, its commit dates never go backwards, and none is after the build day.
- Two builds from the same cache give the same commit hashes.

The sha256 of every downloaded text is in [`data/texts-sha256.tsv`](data/texts-sha256.tsv). See [`REPRODUCE.md`](REPRODUCE.md).

## How it is built

`tools/build/fetch.py --set sublaws` lists every act of the three kinds through e-qanun's open JSON API (api.e-qanun.az), reads each act's requisites, dated editions and related acts, and downloads every text. `parse_text.py` splits each text into paragraphs and notes (and articles, where there are any). `build.py --set sublaws` compares each act's texts in order, credits each change as above, and writes the whole history with one `git fast-import`. No AI model reads or writes any text, either in the build or in the checks.

## Licence

Source: e-qanun.az, Unified Internet Electronic Database of Legal Acts, Ministry of Justice of the Republic of Azerbaijan. Under article 7(a) of the Law of the Republic of Azerbaijan on Copyright and Related Rights (No. 115-IQ, 5 June 1996), official documents (laws, court decisions and other texts of a legislative, administrative or judicial nature) and their official translations are not objects of copyright; decrees, decisions and the normative acts of executive bodies are texts of an administrative nature. e-qanun publishes no terms of use; its footer reads "Bütün Haqqlar Qorunur" (all rights reserved), which can only cover the site itself. Reuse is therefore believed to be free but is not stated by the publisher, and the repository stays private. The texts here were split into files and arranged as commits; their wording was not changed, except that note references were renumbered per file and the publication references inside notes removed. Lexifina's own contributions (the tools, the arrangement and the commit messages) are CC0. See [`LICENSE`](LICENSE).
