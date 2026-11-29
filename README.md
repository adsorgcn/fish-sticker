# Fish stickers for the world's ornamental fish species

<img src="previews/header.webp" alt="fish-sticker: the pilot set — betta, guppy, neon tetra, angelfish, goldfish, zebrafish, ram, corydoras, clownfish" width="100%">

**adsorgcn 开源的全球观赏鱼贴纸库：按全球统一分类（Catalogue of Life）整理的观赏鱼，每种一张白边贴纸，附多语种鱼名和分布、习性、饲养数据。[中文说明 →](README.zh-Hans.md)**

**English** · [简体中文](README.zh-Hans.md) · [繁體中文](README.zh-Hant.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md) · [العربية](README.ar.md)

<a href="https://fishalbum.com/?utm_source=github&utm_medium=readme&utm_campaign=fish-sticker"><img src="previews/fishalbum.webp" alt="Fish Album: every ornamental fish, one sticker each. fishalbum.com" width="100%"></a>

**See the whole library in use at [fishalbum.com](https://fishalbum.com/?utm_source=github&utm_medium=readme&utm_campaign=fish-sticker).** Fish Album is a free fish guide built on these stickers: look up any species by name, see what tank, water and tankmates it needs, and check its care data before you buy it.

**New every day: [Today in Fish](https://fishalbum.com/daily/?utm_source=github&utm_medium=readme&utm_campaign=today-in-fish).** One short fish story a day, built on these stickers: look-alike pairs and how to tell them apart, the fish behind a name, what a species actually needs in a home tank.

By [adsorgcn](https://github.com/adsorgcn). This library is being built species by species, following the [Catalogue of Life](https://www.catalogueoflife.org/) (via the GBIF Backbone), with every fish name cross-checked against [Eschmeyer's Catalog of Fishes](https://researcharchive.calacademy.org/research/ichthyology/catalog/fishcatmain.asp), the authority for fish names — the same role AviList plays for birds. The pilot set covers 12 of the most-kept aquarium species across 6 orders and 9 families, freshwater and marine. Since v0.3.0 the data also carries the full fish skeleton — every accepted fish species in the GBIF Backbone, 47,216 species — as pending placeholders that are filled in family by family. Every filled species has structured data: taxonomy, names, cross-database IDs, origin, and care data an aquarist can use; every finished species has a sticker.

> **Skeleton release (v0.3.0).** 47,216 species are in the data — the complete GBIF Backbone fish skeleton (63 orders, 760 families). 12 species are fully filled with stickers (11 reviewed `final`, 1 `draft`); the rest are pending placeholders. The counts in this README are the real counts in [`data/`](data/) today and grow with every batch.

![12 stickers from 6 fish orders](previews/hero.webp)

**AI-generated, and every file says so.** Each sticker file carries XMP/IPTC metadata stating that it is an AI-generated illustration, not a photograph (IPTC Digital Source Type `trainedAlgorithmicMedia`), that it was reviewed against reference photographs by an AI reviewer and may contain errors, the license, and a link back to this repository.

**License in short:** the stickers are licensed under [CC BY 4.0](LICENSE.md): use them for anything, including commercial work, editing and redistribution, as long as you credit fish-sticker with a link to this repository. The data is MIT, and third-party parts are listed in [NOTICE](NOTICE.md).

## Use a sticker in one line

Every sticker is served by the jsDelivr CDN (CORS enabled), so you can put it straight into a page:

```html
<img src="https://cdn.jsdelivr.net/gh/adsorgcn/fish-sticker@main/stickers/Perciformes/Osphronemidae/Betta_splendens.webp" alt="Siamese fighting fish" width="240">
```

To look a fish up by name, load [`data/stickers.json`](data/stickers.json) (scientific, English and Chinese name, file path and the species page on fishalbum.com for each species). Names in all available languages are in [`data/names.csv`](data/names.csv).

```js
const idx = await (await fetch("https://cdn.jsdelivr.net/gh/adsorgcn/fish-sticker@main/data/stickers.json")).json();
const s = idx.stickers.find(x => x.en === "Neon tetra");
const url = idx.cdn + s.file;  // the sticker URL
```

## Fish of the day

A new fish on your GitHub profile, blog or Notion page every day. Paste this line into any Markdown file:

```markdown
[![Fish of the day](https://fishalbum.com/today.svg)](https://fishalbum.com/today/)
```

(The `today.svg` endpoint goes live with the fishalbum.com site; the daily pick already rotates through the finished stickers.)

## Gallery

### Cichlids · *Cichlidae* — 2 species

<img src="previews/families/cichlidae.webp" alt="Cichlid stickers" width="100%">

### Carps and minnows · *Cyprinidae* — 2 species

<img src="previews/families/cyprinidae.webp" alt="Cyprinid stickers" width="100%">

### Gouramis · *Osphronemidae* — 1 species

<img src="previews/families/osphronemidae.webp" alt="Gourami stickers" width="100%">

### Livebearers · *Poeciliidae* — 1 species

<img src="previews/families/poeciliidae.webp" alt="Livebearer stickers" width="100%">

### Characins · *Characidae* — 1 species

<img src="previews/families/characidae.webp" alt="Characin stickers" width="100%">

### Armored catfishes · *Callichthyidae* — 1 species

<img src="previews/families/callichthyidae.webp" alt="Armored catfish stickers" width="100%">

### Damselfishes · *Pomacentridae* — 2 species

<img src="previews/families/pomacentridae.webp" alt="Damselfish stickers" width="100%">

### Surgeonfishes · *Acanthuridae* — 1 species

<img src="previews/families/acanthuridae.webp" alt="Surgeonfish stickers" width="100%">

### Dragonets · *Callionymidae* — 1 species

<img src="previews/families/callionymidae.webp" alt="Dragonet stickers" width="100%">

### One from each order

<img src="previews/orders.webp" alt="One sticker from each of the 6 orders" width="100%">

## What's inside

| | |
|---|---|
| `stickers/<Order>/<Family>/<Genus_species>.webp` | One transparent sticker per species with a white outline, about 1,000 px on the long side |
| `data/species.json` | One record per species, the complete dataset: taxonomy, names, IDs, range, traits, care data, conservation status, sticker and its source. Field reference: [data/README.md](data/README.md) |
| `data/species.csv` | The same, flattened for spreadsheets |
| `data/names.csv` | Names in every language the dataset has (English, Simplified and Traditional Chinese so far — the column set grows with the data) |
| `data/languages.json` | The language codes used in the names data |
| `data/care-guide.zh-Hans.json` | Chinese care-guide notes (look, keeping, tankmates, watch-outs) for every species in the dataset, CC BY-SA 4.0 |

A record looks like this (names shortened):

```json
{
  "id": "Betta_splendens",
  "scientificName": "Betta splendens",
  "authority": "Regan, 1909",
  "taxonomy": {"system": "Catalogue of Life / GBIF Backbone", "seq": 1, "order": "Perciformes", "family": "Osphronemidae", "familyEnglish": "Gouramis", "genus": "Betta"},
  "names": {"en": "Siamese fighting fish", "zh-Hans": "暹罗斗鱼", "zh-Hant": "暹羅鬥魚"},
  "ids": {"gbif": "2393998", "worms": null},
  "range": {"text": "Thailand and Indochina; shallow rice paddies and slow waters"},
  "traits": {"maxLengthCm": 6, "habitat": "rice paddies, slow streams and shallow ponds", "trophicNiche": "carnivore", "primaryLifestyle": "freshwater"},
  "care": {"minTankLiters": 20, "temperatureC": [24, 28], "ph": [6.0, 7.5], "temperament": "aggressive; males must be kept singly", "difficulty": "beginner", "minGroupSize": null},
  "conservation": {"iucn": null},
  "sticker": {
    "file": "stickers/Perciformes/Osphronemidae/Betta_splendens.webp",
    "kind": "ai-illustration",
    "reviewScore": 90,
    "meetsQualityBar": false,
    "license": "CC-BY-4.0",
    "reference": {"type": "none", "page": null, "license": null}
  }
}
```

## Coverage

- **47,216 species** in the data: the complete GBIF Backbone fish skeleton, 63 orders, 760 families. 12 species are fully filled (8 freshwater, 4 marine; 6 orders, 9 families) with stickers; the remaining 47,204 are pending placeholders (taxonomy, GBIF key, sticker status).
- **12 stickers made**: 11 `final` (passed review), 1 `draft` (the betta — generated before the reference-board step existed, kept as draft until it is redone with photographs). The pilot set is complete.
- Names in **3 languages** so far; the names table is built to grow exactly like the bird library's did.

## How the stickers were made, and how good they are

Each sticker is generated from a board of reference photographs of the real species (CC-licensed iNaturalist observations), in a standard side-profile pose on a green screen, then keyed out, given its white outline, and scored by a second AI reviewer against the photographs on five points: identification (must be perfect), pattern, color, shape, and craft. The 11 finished stickers score 90–100 of 100, averaging 96 — and the reviewer is an AI, not an ichthyologist, so the scores mean "checked", not "certified". One generation in twelve so far was rejected outright (a goldfish drawn as the wrong body form) and remade. The full method, the actual prompts, and what we learned are in [docs/how-the-stickers-are-made.md](docs/how-the-stickers-are-made.md).

## About the reference photos

Reference photographs are not part of this repository. Each sticker's data record names the observation its board came from, the photographer, and the photo's license. If you are a photographer and believe a sticker is derived from your photograph in a way you object to, open a takedown issue — the sticker will be regenerated from other references or removed within 7 days.

## Use it

Raw files can be loaded directly:

```
https://raw.githubusercontent.com/adsorgcn/fish-sticker/main/stickers/Perciformes/Osphronemidae/Betta_splendens.webp
```

```python
import json
species = json.load(open("data/species.json"))["species"]
by_name = {s["scientificName"]: s for s in species}
print(by_name["Betta splendens"]["names"]["zh-Hans"], by_name["Betta splendens"]["sticker"]["file"])
```

The repository is about 6 MB in this pilot. To fetch only the data and a few stickers:

```bash
git clone --filter=blob:none --sparse https://github.com/adsorgcn/fish-sticker
cd fish-sticker && git sparse-checkout set data stickers/Perciformes
```

## Used by

- [fishalbum.com](https://fishalbum.com) — the companion guide, built on this library.
- Using these stickers in your app, site, book or video? Open an issue and we will list you here — with credit to the bird library below, whose "Used by" list is what an open sticker library grows into.

## Credits

Structure, licensing model and open-distribution approach follow [huashu-bird-sticker](https://github.com/alchaincyf/huashu-bird-sticker) by [Huashu (花叔)](https://github.com/alchaincyf) — the bird library this project is a fish counterpart to, built with thanks and with no content copied. Taxonomy: Catalogue of Life / GBIF (CC BY 4.0), cross-checked against Eschmeyer's Catalog of Fishes (California Academy of Sciences); marine IDs: WoRMS (CC BY 4.0). Reference photographs: iNaturalist observers, credited per sticker in the data. Care data: written for this project.
