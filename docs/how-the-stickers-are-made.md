# How the stickers are made

One sticker per species, made by a fixed loop so that 12 stickers — or 12,000 — all look like one set. The stickers are AI-generated illustrations; every file is credited and licensed the same way, and the data records what each one was made from.

## The loop

1. **Data first.** A sticker is only made for a species that already has a record in `data/species.json` — taxonomy, names, care fields and IDs are written and sourced before any image work.
2. **Reference board.** Photographs of the real species are gathered from CC-licensed iNaturalist observations — several photographers where available, so the model copies the species and not one person's shot. Aquarium-bred species are rarely "research grade" on iNaturalist, so the search does not filter by grade. The photographs are never stored in this repository; their sources are recorded in the record's `sticker.reference`.
3. **Generation.** One fish, side profile, full body, standard pose, on a solid pure-green screen, in the set's flat sticker style. The prompt names the diagnostic features explicitly (see the example below).
4. **Cutout and outline.** A script (`scripts/make_sticker.py`) keys out the green, despills the edges, crops, adds a uniform white die-cut outline, and exports WebP at about 1,000 px on the long edge.
5. **Review.** A second reviewer (AI, recorded in the data) scores the sticker against the reference board on five points, 0–4 each: identification (must be 4), pattern, color, fin and body shape, sticker quality (each ≥ 3). The score is stored as `reviewScore` (0–100); below the bar means regenerate, not patch.
6. **Publish.** The file lands at `stickers/<Order>/<Family>/<Genus>_<species>.webp`, the index is updated, and the change goes in the changelog.

## Example prompt

The guppy sticker was generated with reference photographs attached and this text:

> Using the reference photos of the real fish: a single male guppy (Poecilia reticulata), small slender fish with a large flowing fan-shaped tail fin covered in orange, yellow and black spots, side profile facing left, full body visible, flat vector sticker illustration style with bold clean shapes and smooth gradients, the fish centered and filling most of the frame, on a completely solid pure green background (#00FF00), no water, no plants, no other fish, no text

Every prompt follows the same shape: the species and its diagnostic features first, the standard pose and style second, the green screen and exclusions last.

## A few things we learned

- **Name the failure mode in the prompt.** The first goldfish came out as a round fancy goldfish; adding "long, slim, torpedo-shaped body — not round, not a fancy goldfish" fixed it. A rejected generation is cheap; a wrong sticker in the library is not.
- **Green screen beats asking for transparency.** The image model cannot output real transparency. A pure-green background keys out cleanly — as long as the species has no green in it. Green species (the green chromis is the pilot case) will need a magenta screen instead; the script's key color is a parameter waiting for that batch.
- **Translucent fins are the hard edge.** Corydoras and betta fins go semi-transparent against the screen. The despill step keeps them; aggressive keying eats them.
- **Reference grade filters mislead for aquarium fish.** On iNaturalist, bred aquarium species are almost never research-grade observations. Filtering by grade returns zero photographs for exactly the species this library covers.

## Limits

- The reviewer is an AI assistant, not an ichthyologist. Scores mean "checked against the reference photographs by the stated rubric", not "expert-verified". Corrections via issues are how the library gets better.
- Species with no usable reference photographs are generated from written descriptions, flagged `reference.type: "none"` in the data, and carry a higher error risk.
- These are illustrations, not field-guide plates: stylized, one standard pose, the common aquarium form of each species. Wild-type and rare morphs are not separate stickers (yet).
