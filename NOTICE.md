# Notice / 第三方来源说明

This project builds on the sources below. Each source keeps its own license; this file records what is used, how, and under what terms. The full audit is in [docs/data-sources-and-licensing.md](docs/data-sources-and-licensing.md).

本项目使用了下列第三方来源，各来源保留各自的授权；本文件记录用了什么、怎么用、按什么条款。完整审计见 docs/data-sources-and-licensing.md。

## Taxonomy and names / 分类与鱼名

- **GBIF Backbone Taxonomy / Catalogue of Life** — accepted names, classification (order / family / genus) and the `gbif` identifier in each record. **CC BY 4.0.** GBIF Secretariat, https://www.gbif.org · Catalogue of Life, https://www.catalogueoflife.org. The fish sector of the Catalogue of Life is itself sourced largely from Eschmeyer's Catalog of Fishes.
- **Eschmeyer's Catalog of Fishes** (California Academy of Sciences) — the authority used to cross-check that fish names are valid and current. Only facts (names, authorship, validity) are recorded, with citation; no text or database content is copied. Fricke, R., Eschmeyer, W. N. & Van der Laan, R. (eds), https://researcharchive.calacademy.org/research/ichthyology/catalog/fishcatmain.asp
- **WoRMS** (World Register of Marine Species) — the `worms` (AphiaID) identifier on marine records, via the WoRMS REST API. Text **CC BY 4.0**; this project stores per-species identifiers for its own curated list only and does not redistribute the WoRMS database. WoRMS Editorial Board, https://www.marinespecies.org

## Traits, conservation and care / 形态生态、保护与饲养数据

- **Care data** (tank size, temperature, pH, temperament, diet, difficulty) is written by this project's contributors from general aquarium-keeping knowledge. It is original editorial content, not copied from any database, and is covered by the data license (MIT).
- **FishBase** (Froese, R. and D. Pauly, eds., https://www.fishbase.org) is **CC BY-NC 4.0 (NonCommercial)** and is therefore **not** a data source of this repository: no FishBase text, tables or images are included. FishBase pages may be linked as further reading.
- Conservation status (`conservation.iucn`) is left empty until each value is verified against the IUCN Red List; an empty value means "not yet recorded", not "not threatened".

## Reference photos / 参考照片

- Stickers are generated with reference boards assembled from photographs of the real species, chiefly CC-licensed observation photographs from **iNaturalist** (licenses CC0 / CC BY / CC BY-NC, recorded per sticker in `data/species.json` under `sticker.reference`, with the photographer's attribution).
- Reference photographs are **not stored in this repository** and no rights in them are granted. Photographers who object to a sticker derived from their photograph can open a takedown issue; the sticker will be regenerated from other references or removed within 7 days.

## Inspiration / 结构来源

Repository structure and open-distribution model follow [huashu-bird-sticker](https://github.com/alchaincyf/huashu-bird-sticker) by Huashu (花叔) — stickers CC BY 4.0, data MIT. No content from that repository is included here; the debt is structural and is acknowledged with thanks.

本仓库的结构与开放分发模式对标花叔的 huashu-bird-sticker；本仓库不包含该仓库的任何内容，此处致谢。
