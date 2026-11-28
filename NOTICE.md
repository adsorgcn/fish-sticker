# NOTICE — third-party sources and attributions

This project builds on the sources below. Each source keeps its own license; this file records what is used, how, and under what terms. Full reasoning: [docs/data-sources-and-licensing.md](docs/data-sources-and-licensing.md).

## Taxonomy backbone — GBIF / Catalogue of Life (CC BY 4.0)

- **Used for:** accepted scientific names, classification (order / family / genus), and the `gbif` identifier in each species record.
- **License:** Creative Commons Attribution 4.0 International (CC BY 4.0).
- **Attribution:** GBIF Secretariat. GBIF Backbone Taxonomy. https://www.gbif.org — Catalogue of Life. https://www.catalogueoflife.org
- The fish sector of the Catalogue of Life is itself sourced largely from Eschmeyer's Catalog of Fishes (below).

## Fish name authority — Eschmeyer's Catalog of Fishes (facts, cited)

- **Used for:** cross-checking that a name is valid and current. Only facts (names, authorship, validity) are recorded; no text or database content is copied. Facts are not copyrighted, but the Catalog is cited as the authority wherever a name was verified against it.
- **Citation:** Fricke, R., Eschmeyer, W. N. & Van der Laan, R. (eds). Eschmeyer's Catalog of Fishes. California Academy of Sciences. https://researcharchive.calacademy.org/research/ichthyology/catalog/fishcatmain.asp

## Marine species — WoRMS (CC BY 4.0)

- **Used for:** the `worms` (AphiaID) identifier on marine species records, via the WoRMS REST API.
- **License:** CC BY 4.0 for WoRMS text content. This project does **not** redistribute the WoRMS database; it stores per-species identifiers for its own curated species list only.
- **Attribution:** WoRMS Editorial Board. World Register of Marine Species. https://www.marinespecies.org

## Reference only — FishBase (CC BY-NC 4.0; NOT redistributed)

- FishBase (Froese, R. and D. Pauly, eds., https://www.fishbase.org) is licensed **CC BY-NC 4.0 (NonCommercial)**. That license is incompatible with this project's open, commercial-use redistribution, so **no FishBase text, data tables, or images are included in this repository**. FishBase pages may be linked as further reading for individual species.

## Care data — original to this project

Tank size, temperature, pH, temperament, diet and difficulty fields are written by this project's contributors from general aquarium-keeping knowledge. They are editorial guidance, not measurements copied from any database, and they carry the repository's data license (MIT).

## Inspiration

Repository structure and open-distribution model follow [huashu-bird-sticker](https://github.com/alchaincyf/huashu-bird-sticker) by alchaincyf (stickers CC BY 4.0, data MIT). No content from that repository is included here; the debt is structural and is acknowledged with thanks.
