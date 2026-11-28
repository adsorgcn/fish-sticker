# Data sources and licensing — audit notes

Why each source is used, and the license check behind it. Audited 2026-11-28 against the sources' own published terms. Summary in [NOTICE.md](../NOTICE.md).

## Decision table

| Source | Role in this project | License / terms | Verdict |
|---|---|---|---|
| GBIF Backbone Taxonomy / Catalogue of Life | Taxonomy backbone: names, classification, cross-IDs | CC BY 4.0 | **Use**, with attribution |
| Eschmeyer's Catalog of Fishes (California Academy of Sciences) | Authority cross-check for fish name validity | No open license published for the database; facts cited | **Facts only** — record names/authorship/validity, copy no text, cite always |
| WoRMS (World Register of Marine Species) | AphiaID for marine species, via REST API | Text CC BY; whole-database redistribution requires prior written agreement | **Use per-species only** — identifiers for our curated list, never a database mirror |
| FishBase | Further-reading link per species | CC BY-NC 4.0 (NonCommercial) | **Excluded from data** — NC is incompatible with this project's commercial-use redistribution |
| Care data (tank, temperature, pH, temperament, diet, difficulty) | The project's own value-add | Written in-house | **Original editorial content**, MIT with the data files |

## Notes

- **Why not FishBase as the backbone?** It is the richest fish database in the world and the obvious first choice — but its data is CC BY-NC. An affiliate-supported, commercially reusable open dataset cannot redistribute NC data. FishBase therefore appears only as an outbound reference link.
- **Why GBIF/COL as the backbone?** It is the fish equivalent of the role AviList plays for birds: a maintained global checklist under CC BY 4.0, with a free API and stable taxon keys. Its fish sector is largely built on Eschmeyer's Catalog of Fishes, so anchoring on COL keeps us one step from the primary authority while staying inside a clear license.
- **Scientific names are facts.** A name, its authorship, and its current validity are facts, not creative expression. We record them with citation to the authority that established them; we do not copy any source's prose, tables, or database dumps.
- **No source's photographs are used as data.** Reference photographs guide generation; they are not stored, republished, or distributed by this project (see [how-the-stickers-are-made.md](how-the-stickers-are-made.md)).
- Terms change. This audit reflects the sources' published terms on 2026-11-28 and should be re-checked before any major expansion of use (e.g., before mirroring any source's bulk download).
