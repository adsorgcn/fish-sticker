# Data — field reference

## Files

| File | Contents |
|---|---|
| `species.json` | One record per species: taxonomy, names, origin, care data, identifiers, sticker status |
| `stickers.json` | Lightweight sticker index for CDN/site consumers: id, path, status, format, license |
| `names.csv` | Common names by language. Columns grow as languages are added; `scientificName` is the join key |

## `species.json` record

| Field | Meaning |
|---|---|
| `id` | URL-safe slug of the scientific name (`betta-splendens`) |
| `scientificName` | Accepted scientific name (GBIF Backbone / Catalogue of Life; cross-checked against Eschmeyer's Catalog of Fishes) |
| `authority` | Name authorship as given by the backbone (e.g. `Regan, 1909`) |
| `taxonomy` | `kingdom, phylum, class, order, family, genus` — backbone classification; the sticker path uses `order` and `family` |
| `names` | Common names by language key (`en`, `zh-Hans`, …) |
| `environment` | `freshwater` or `marine` |
| `origin` | Native range / origin, one short line |
| `care` | Editorial care fields, written for this project (see below) |
| `ids` | Cross-database identifiers: `gbif` (GBIF taxon key), `worms` (AphiaID, marine species; `null` otherwise) |
| `sticker` | `path` (null until produced) and `status`: `pending` / `draft` / `final` |
| `reference` | Added when a sticker is produced: reference photograph sources, or `null` if generated from description only |

## `care` fields

| Field | Meaning |
|---|---|
| `maxSizeCm` | Typical maximum adult size in aquaria, cm |
| `minTankLiters` | Minimum recommended tank volume, liters |
| `temperatureC` | `[min, max]` water temperature, °C |
| `ph` | `[min, max]` pH range |
| `temperament` | Free-text temperament / compatibility note |
| `diet` | Diet summary |
| `difficulty` | `beginner` / `intermediate` / `advanced` |
| `minGroupSize` | Minimum group size for schooling species; `null` if not applicable |
| `source` | Always `editorial` — care data is written for this project, not copied from any database |

Care data is guidance for typical home aquaria, not a substitute for species-specific research. Values are deliberately conservative.

## Versioning

`species.json` carries a top-level `version` and `updated` date. Taxonomy follows the backbone release current at the `updated` date; name changes are recorded in the repository changelog.
