# Changelog

## v0.3.1 — 2026-11-28

- Correction: removed claims copied from the bird library that described site features fishalbum.com does not have — the "Fish of the day" section (`today.svg` / `/today/`), the "Today in Fish" daily column line, and guide-style descriptions of the companion site — from all 11 READMEs. fishalbum.com is a registered domain with no live site yet; the READMEs now say so plainly ("under construction"), and the "Used by" entry was corrected to match.

## v0.3.0 — 2026-11-28

- Full skeleton first, fill-ins second (project owner's standing rule): `data/species.json` now carries every accepted fish species in the GBIF Backbone — **47,216 species, 63 orders, 760 families** — each as a placeholder record (taxonomy, GBIF key, `sticker.status: pending`) waiting to be filled family by family. The 12 pilot species keep their full records and stickers verbatim. 67 GBIF hybrid records without a canonical name were excluded.
- `data/species.csv` and `data/names.csv` expanded to all 47,216 species (common names filled only where written so far). `.zenodo.json` version and notes updated.
- README counts updated in English and Simplified Chinese; the other 10 language READMEs are refreshed in batches.
- Note: `data/species.json` is now ~21 MB, above jsDelivr's 20 MB per-file serving limit; use the GitHub raw URL or the repository itself for the full file until it is split per order.

## v0.2.1 — 2026-11-28

- Pilot set complete: the last 3 stickers (blue tang, blue-green chromis, mandarinfish) produced with iNaturalist references and reviewed `final` (100 / 95 / 100). 12 of 12 pilot species now have stickers: 11 `final`, 1 `draft` (betta).
- The green chromis is the first magenta-screen sticker: `scripts/make_sticker.py` now takes a key-color argument (`green|magenta`), as anticipated in the method doc.
- Previews rebuilt for 12 stickers (hero, header, two new family plates: Acanthuridae, Callionymidae; Pomacentridae plate now 2 species).
- README counts updated in English and Simplified Chinese; the other 10 language READMEs still carry the v0.2.0 counts and are refreshed in batches.

## v0.2.0 — 2026-11-28

Restructured to mirror huashu-bird-sticker one-to-one (same layout, fish for birds), per the project owner's direction:

- `README.md` / `README.zh-Hans.md` rewritten in the bird library's exact section order (header, language line, site banner, license-in-short, one-line use, Fish of the day, Gallery, What's inside, Coverage, How the stickers were made, About the reference photos, Use it, Used by, Credits); the other 10 language READMEs (zh-Hant, ja, ko, es, fr, de, pt, ru, ar) added as full translations.
- `data/species.json` reshaped to the bird schema: top-level `{version, taxonomy, count, species}`; per record `id` is now `Genus_species`, with `taxonomy{system, seq, order, family, familyEnglish, genus}`, `zh{pinyin, order, family}`, `names{en, zh-Hans, zh-Hant}`, `ids{gbif, worms}`, `range`, `traits`, `care`, `conservation`, `sticker{file, kind, reviewScore (0–100), meetsQualityBar, license, reference{type, page, author, license}}`.
- Added in the bird library's image: `data/species.csv`, `data/names.csv` (id-first), `data/languages.json`, `data/care-guide.zh-Hans.json` (the field-guide counterpart, CC BY-SA 4.0), `data/stickers.json` in its `{version, cdn, credit, count, stickers}` shape.
- `previews/` built like the bird library's: `header.webp`, `hero.webp` + `hero.json`, `orders.webp` + `orders.json`, `families.json` + per-family plates, `fishalbum.webp` / `fishalbum-zh.webp` site banners.
- `LICENSE.md` and `NOTICE.md` recast in the bird library's bilingual formats; `.zenodo.json` in its key shape; issue templates converted to bilingual `.yml` forms (`sticker-error`, `name-error`, `family-review`, `takedown`) matching its template set; `docs/how-the-stickers-are-made.md` + `.zh-Hans.md` restructured to its sections (The loop / Example prompt / A few things we learned / Limits).
- All 9 produced stickers now carry embedded XMP/IPTC metadata (AI-generated, trainedAlgorithmicMedia, credit, license), as the bird library's do.
- Review scores converted to the 0–100 scale: the 8 final stickers score 90–100 (mean 96); the betta stays `draft` (reviewScore 90, meetsQualityBar false — no reference board).

## Unreleased

- Batch 1 stickers (4) produced with iNaturalist CC-licensed reference photographs and reviewed against the rubric in `docs/how-the-stickers-are-made.md`: guppy, neon tetra, angelfish, goldfish — all `final`. Goldfish v1 was rejected (fancy round body) and regenerated as the common torpedo form. Reference sources and review scores are recorded per species in `data/species.json`.
- Batch 2 stickers (4): zebrafish, German blue ram, bronze corydoras, common clownfish — all `final` with iNaturalist references and rubric scores recorded. (Ram references found without the research-grade filter: aquarium-bred fish are rarely research-grade observations.)
- Progress: 9 of 12 pilot stickers produced (1 `draft` + 8 `final`), 3 `pending` (blue tang, blue-green chromis, mandarinfish).

## v0.1.0 — 2026-11-28

- Repository created (public, empty) by the project owner; scaffold committed by Muse.
- About metadata set to mirror the structure of huashu-bird-sticker: description, website (fishalbum.com), topics.
- Data-source licensing audit completed — see `docs/data-sources-and-licensing.md`. Backbone: GBIF / Catalogue of Life (CC BY 4.0); FishBase excluded from data (CC BY-NC), linked as reference only.
- Data schema defined (`data/README.md`); first 12 pilot species written to `data/species.json`, `data/stickers.json`, `data/names.csv` — taxonomy and identifiers fetched live from the GBIF API, AphiaIDs from WoRMS, on 2026-11-28.
- Sticker production pipeline documented (`docs/how-the-stickers-are-made.md`) and proven end to end: `Betta splendens` produced via `scripts/make_sticker.py` (green-screen generation → chroma key → white outline → WebP 1000 px), status `draft` with `reference: null` (no photographic board yet). The other 11 pilot stickers start as `pending`.
- Licensing: stickers CC BY 4.0, data MIT with CC BY components — see `LICENSE.md` and `NOTICE.md`.
