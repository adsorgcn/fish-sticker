# How the stickers are made

One sticker per species, produced by a fixed pipeline so that 12 stickers — or 12,000 — all look like one set.

## 1. Species list first

A sticker is only produced for a species that already has a record in `data/species.json`. The data record (taxonomy, names, care fields, identifiers) is written and sourced **before** any image work starts. No orphan images.

## 2. Reference photographs

- Each generation is grounded in reference photographs of the real species — several photographs from different photographers where available, assembled into one reference board, so the model copies the species and not one photographer's shot.
- Reference photographs are **never stored in this repository**. Their sources are recorded in the species' data record (`reference` field, added when the sticker is produced).
- Some species have no usable reference photographs. Those stickers are generated from written descriptions only, are flagged `reference: null` in the data, and carry a higher error risk — they are the first candidates for correction.

## 3. Standard pose and style

- Side profile, full body, fins fully extended and undamaged, eye visible, mouth closed.
- Flat sticker illustration: clean shapes, species-accurate colors and markings, no background, no water, no plants, no tankmates, no text.
- Diagnostic features are non-negotiable: fin counts and shapes, stripe/spot patterns, mouth position, body depth. If a feature identifies the species, it must be right even if the result is less "pretty".

## 4. Cutout and outline

- The generated image is cut out to transparency, cleaned at the fin edges (translucent fins are the hard case — they are kept, not clipped away), and given a uniform white die-cut outline.
- Export: WebP, long edge ≈ 1000 px, with an embedded XMP/IPTC statement: *AI-generated illustration, fish-sticker project, CC BY 4.0*.

## 5. Review rubric

A second reviewer (human or AI, recorded in the data) scores each sticker against the reference board on five points, 0–4 each:

1. **Identification** — could an aquarist name the species from this sticker alone? Must score 4.
2. **Pattern and markings** — stripes, spots, fin edging in the right places.
3. **Color** — right hues for the species' common aquarium form.
4. **Fin and body shape** — proportions match the species.
5. **Sticker quality** — clean cutout, even outline, no artifacts, no stray text.

Pass bar: identification = 4 and every other item ≥ 3. Anything below is regenerated, not patched. Reviewer identity and scores are stored with the sticker record — the reviewer is an assistant, not a taxonomist, so mistakes will exist.

## 6. Status lifecycle

`pending` → `draft` (generated, unreviewed) → `final` (passed review). Status lives in `data/stickers.json` and is the single source of truth.

## 7. Corrections and takedown

- Wrong fish? Open a **sticker correction** issue with the species name and what is wrong. Corrected stickers replace the file in place and are noted in the changelog.
- Photographers: if a sticker is derived from your photograph in a way you object to, open a **reference takedown** issue. The sticker will be regenerated from other references or removed within 7 days.
