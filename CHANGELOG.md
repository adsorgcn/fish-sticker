# Changelog

## Unreleased

- Batch 1 stickers (4) produced with iNaturalist CC-licensed reference photographs and reviewed against the rubric in `docs/how-the-stickers-are-made.md`: guppy, neon tetra, angelfish, goldfish — all `final`. Goldfish v1 was rejected (fancy round body) and regenerated as the common torpedo form. Reference sources and review scores are recorded per species in `data/species.json`.
- Progress: 5 of 12 pilot stickers produced (1 `draft` + 4 `final`), 7 `pending`.

## v0.1.0 — 2026-11-28

- Repository created (public, empty) by the project owner; scaffold committed by Muse.
- About metadata set to mirror the structure of huashu-bird-sticker: description, website (fishalbum.com), topics.
- Data-source licensing audit completed — see `docs/data-sources-and-licensing.md`. Backbone: GBIF / Catalogue of Life (CC BY 4.0); FishBase excluded from data (CC BY-NC), linked as reference only.
- Data schema defined (`data/README.md`); first 12 pilot species written to `data/species.json`, `data/stickers.json`, `data/names.csv` — taxonomy and identifiers fetched live from the GBIF API, AphiaIDs from WoRMS, on 2026-11-28.
- Sticker production pipeline documented (`docs/how-the-stickers-are-made.md`) and proven end to end: `Betta splendens` produced via `scripts/make_sticker.py` (green-screen generation → chroma key → white outline → WebP 1000 px), status `draft` with `reference: null` (no photographic board yet). The other 11 pilot stickers start as `pending`.
- Licensing: stickers CC BY 4.0, data MIT with CC BY components — see `LICENSE.md` and `NOTICE.md`.
