# fish-sticker

**Open stickers of the world's ornamental fish — one AI-generated sticker for every aquarium fish species, with structured care data.**

**Status: v0.1.0 — project scaffold and pilot batch.** The pipeline, data schema and licensing are in place; the first 12 pilot species are in the data files, and sticker production is starting with them. Coverage numbers below are live counts from `data/`, not targets dressed up as results.

**简体中文**：[README.zh-Hans.md](README.zh-Hans.md) · **Website**：[fishalbum.com](https://fishalbum.com)

---

## Use a sticker in one line

```html
<img src="https://cdn.jsdelivr.net/gh/adsorgcn/fish-sticker@main/stickers/Perciformes/Osphronemidae/Betta_splendens.webp" alt="Betta splendens">
```

Every sticker is a transparent-background WebP (long edge ≈ 1000 px) with a white die-cut outline, served free over the jsDelivr CDN (CORS enabled). Sticker paths follow taxonomy:

```
stickers/<Order>/<Family>/<Genus>_<species>.webp
```

## What's inside

| Path | What it is |
|---|---|
| `stickers/` | The stickers, one per species, organized by order and family |
| `data/species.json` | Full structured data: taxonomy, names, origin, and care data (tank size, temperature, pH, temperament, diet, difficulty) |
| `data/stickers.json` | Lightweight sticker index (id, path, status, license) |
| `data/names.csv` | Common names by language (English and Simplified Chinese so far; the schema is built to grow) |
| `docs/` | [How the stickers are made](docs/how-the-stickers-are-made.md) · [Data sources and licensing](docs/data-sources-and-licensing.md) |

## Coverage

- **12 pilot species** in the data files (freshwater and marine), chosen as the most-kept aquarium fish — betta, guppy, neon tetra, angelfish, goldfish, clownfish, blue tang and friends.
- Sticker production runs species by species from this list; `data/stickers.json` shows the honest status of every sticker (`pending` / `draft` / `final`).

The long-term goal mirrors the structure of the bird project that inspired this one: a complete, open sticker for every ornamental fish species in the trade, backed by data an aquarist can actually use.

## Why care data, not just names

A bird sticker needs a name. A fish sticker needs to answer the questions a keeper actually asks before buying: How big does it get? What tank does it need? What water? Will it fight its tankmates? Every species record therefore carries editorial care fields written for this project — see `data/README.md` for the field reference.

## How the stickers are made

Each sticker is AI-generated from reference photographs of the real species, checked against the species' diagnostic features (fin shape, pattern, markings), cut out, given a uniform white outline, and reviewed before it is marked `final`. The full method — reference policy, standard pose, review rubric, and how to report a wrong fish — is in [docs/how-the-stickers-are-made.md](docs/how-the-stickers-are-made.md).

These are illustrations, not field-guide plates. If a sticker misidentifies a feature of your fish, please open a [sticker correction issue](../../issues) — corrections are how this library gets better.

## License

- **Stickers: CC BY 4.0.** Use them commercially, in apps, in videos, anywhere — with attribution to this repository. Full text: [LICENSES/CC-BY-4.0.txt](LICENSES/CC-BY-4.0.txt).
- **Data: MIT**, except fields drawn from CC BY sources, which stay CC BY 4.0. Per-source terms and attributions: [NOTICE.md](NOTICE.md).
- Every sticker file carries an embedded XMP/IPTC statement that it is AI-generated.

## Data sources, briefly

Taxonomy is anchored on the GBIF Backbone / Catalogue of Life (CC BY 4.0) and cross-checked against Eschmeyer's Catalog of Fishes, the authority for fish names; marine species also carry WoRMS AphiaIDs (CC BY). Care data is original editorial writing of this project. FishBase is linked as a reference only — its CC BY-NC license is not compatible with redistribution here, so no FishBase data is republished. Details: [docs/data-sources-and-licensing.md](docs/data-sources-and-licensing.md).

## Credits and takedown

Reference photographs are not stored in this repository; each sticker records its reference sources in the data files. If you are a photographer and believe a sticker is derived from your photograph in a way you object to, open a [reference takedown issue](../../issues) — we will replace the sticker within 7 days.

Inspired by [huashu-bird-sticker](https://github.com/alchaincyf/huashu-bird-sticker), the open bird sticker library by 花叔 (alchaincyf). This project follows the same open structure for fish, with care data added for aquarists.
