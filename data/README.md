# Data

One record per species in [`species.json`](species.json), the complete dataset: taxonomy, names, IDs, range, traits, care data, conservation status, and the sticker with its source. The same data flattened is in [`species.csv`](species.csv); names alone in [`names.csv`](names.csv) with the language list in [`languages.json`](languages.json); the lightweight sticker index for websites is [`stickers.json`](stickers.json). Chinese care-guide notes for every species in the dataset are in [`care-guide.zh-Hans.json`](care-guide.zh-Hans.json) (CC BY-SA 4.0, separate from the MIT data license — the same arrangement as the bird project's Chinese field guide).

## Taxonomy

Classification follows the **Catalogue of Life / GBIF Backbone**, whose fish sector is built largely on **Eschmeyer's Catalog of Fishes**, the authority for fish names; every name here was cross-checked against it. The system is recorded per record in `taxonomy.system`, and each record carries its backbone sequence number (`taxonomy.seq`). When the backbone changes a name or placement, the change is recorded in the repository changelog — there is no silent rewriting.

Identifiers: `ids.gbif` is the GBIF taxon key; `ids.worms` is the WoRMS AphiaID for marine species (`null` for freshwater species).

## Fields in `species.json`

| Field | Meaning |
|---|---|
| `id` | `Genus_species`, also the sticker file name |
| `scientificName`, `authority` | Accepted name and its authorship |
| `taxonomy` | `system, seq, order, family, familyEnglish, genus` |
| `zh` | Chinese helpers: `pinyin` of the Chinese name, `order` and `family` in Chinese |
| `names` | Common names by language code (`en`, `zh-Hans`, `zh-Hant`, …) |
| `ids` | `gbif`, `worms` |
| `range` | `text`: native range / origin, one short account |
| `traits` | `maxLengthCm, habitat, trophicNiche, primaryLifestyle, source` |
| `care` | Editorial aquarium care: `minTankLiters, temperatureC, ph, temperament, difficulty, minGroupSize, source` |
| `conservation` | `iucn`: IUCN Red List category; `null` until verified per species |
| `sticker` | `file, kind, reviewScore (0–100), meetsQualityBar, license, reference` |

## Reference photos

`sticker.reference` records what each sticker was made from: `type` (`photo` or `none`), the observation `page`, the photographer's `author` attribution, and the photo's `license`. A sticker with `type: "none"` was generated from a written description only and is the first candidate for correction. The photographs themselves are not in this repository.

## Sources

Taxonomy and IDs: GBIF / Catalogue of Life (CC BY 4.0), WoRMS (CC BY 4.0), cross-checked against Eschmeyer's Catalog of Fishes (facts, cited). Reference photographs: iNaturalist observations under CC0 / CC BY / CC BY-NC, per-record. Care data and traits notes: written for this project. FishBase is not a source — its CC BY-NC license is incompatible with redistribution here (see [../NOTICE.md](../NOTICE.md)).
