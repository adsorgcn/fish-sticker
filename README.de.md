# Fisch-Sticker für die Zierfischarten der Welt

<img src="previews/header.webp" alt="fish-sticker: das Pilot-Set — Kampffisch, Guppy, Neonsalmler, Skalar, Goldfisch, Zebrabärbling, Zwergbuntbarsch, Panzerwels, Clownfisch" width="100%">

**adsorgcns offene Sticker-Bibliothek der Zierfische der Welt: Zierfische, geordnet nach der weltweit einheitlichen Klassifikation (Catalogue of Life), ein Sticker mit weißem Rand pro Art, mit Fischnamen in mehreren Sprachen sowie Daten zu Verbreitung, Verhalten und Pflege. [Beschreibung auf Chinesisch →](README.zh-Hans.md)**

[English](README.md) · [简体中文](README.zh-Hans.md) · [繁體中文](README.zh-Hant.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · **Deutsch** · [Português](README.pt.md) · [Русский](README.ru.md) · [العربية](README.ar.md)

<a href="https://fishalbum.com/?utm_source=github&utm_medium=readme&utm_campaign=fish-sticker"><img src="previews/fishalbum.webp" alt="Fish Album: jeder Zierfisch, je ein Sticker. fishalbum.com" width="100%"></a>

**Sehen Sie die ganze Bibliothek im Einsatz auf [fishalbum.com](https://fishalbum.com/?utm_source=github&utm_medium=readme&utm_campaign=fish-sticker).** Fish Album ist ein kostenloser Fischführer, der auf diesen Stickern aufbaut: Schlagen Sie jede Art nach Namen nach, sehen Sie, welches Becken, Wasser und welche Mitbewohner sie braucht, und prüfen Sie ihre Pflegedaten, bevor Sie sie kaufen.

**Jeden Tag neu: [Today in Fish](https://fishalbum.com/daily/?utm_source=github&utm_medium=readme&utm_campaign=today-in-fish).** Jeden Tag eine kurze Fischgeschichte, aufgebaut auf diesen Stickern: Doppelgänger-Paare und wie man sie unterscheidet, der Fisch hinter einem Namen, was eine Art in einem Heimaquarium wirklich braucht.

Von [adsorgcn](https://github.com/adsorgcn). Diese Bibliothek wird Art für Art aufgebaut, nach dem [Catalogue of Life](https://www.catalogueoflife.org/) (über die GBIF Backbone), wobei jeder Fischname mit [Eschmeyer's Catalog of Fishes](https://researcharchive.calacademy.org/research/ichthyology/catalog/fishcatmain.asp) abgeglichen wird, der Autorität für Fischnamen — dieselbe Rolle, die AviList für Vögel spielt. Das Pilot-Set umfasst 12 der am häufigsten gehaltenen Aquarienarten aus 6 Ordnungen und 9 Familien, Süßwasser und marin. Jede Art in den Daten hat strukturierte Daten: Taxonomie, Namen, datenbankübergreifende IDs, Herkunft und Pflegedaten, die ein Aquarianer nutzen kann; jede fertige Art hat einen Sticker.

> **Pilot-Version (v0.2.0).** 12 Arten sind in den Daten; 9 Sticker sind gemacht (8 geprüft `final`, 1 `draft`). Die Zahlen in diesem README sind die tatsächlichen Zahlen, die heute in [`data/`](data/) stehen, und sie wachsen mit jeder Charge. Struktur, Lizenzierung und Pipeline sind endgültig — nur die Abdeckung ist jung.

![9 Sticker aus 6 Fischordnungen](previews/hero.webp)

**KI-generiert, und jede Datei sagt es.** Jede Sticker-Datei trägt XMP/IPTC-Metadaten, die besagen, dass es sich um eine KI-generierte Illustration handelt, nicht um ein Foto (IPTC Digital Source Type `trainedAlgorithmicMedia`), dass sie von einem KI-Prüfer anhand von Referenzfotos geprüft wurde und Fehler enthalten kann, die Lizenz und einen Link zurück zu diesem Repository.

**Lizenz in Kürze:** Die Sticker stehen unter [CC BY 4.0](LICENSE.md): Nutzen Sie sie für alles, einschließlich kommerzieller Arbeit, Bearbeitung und Weiterverbreitung, solange Sie fish-sticker mit einem Link zu diesem Repository nennen. Die Daten sind MIT, und Teile Dritter sind in [NOTICE](NOTICE.md) aufgeführt.

## Einen Sticker in einer Zeile nutzen

Jeder Sticker wird vom jsDelivr CDN ausgeliefert (CORS aktiviert), Sie können ihn also direkt in eine Seite einfügen:

```html
<img src="https://cdn.jsdelivr.net/gh/adsorgcn/fish-sticker@main/stickers/Perciformes/Osphronemidae/Betta_splendens.webp" alt="Siamese fighting fish" width="240">
```

Um einen Fisch nach Namen nachzuschlagen, laden Sie [`data/stickers.json`](data/stickers.json) (wissenschaftlicher, englischer und chinesischer Name, Dateipfad und die Artseite auf fishalbum.com für jede Art). Namen in allen verfügbaren Sprachen stehen in [`data/names.csv`](data/names.csv).

```js
const idx = await (await fetch("https://cdn.jsdelivr.net/gh/adsorgcn/fish-sticker@main/data/stickers.json")).json();
const s = idx.stickers.find(x => x.en === "Neon tetra");
const url = idx.cdn + s.file;  // the sticker URL
```

## Fisch des Tages

Jeden Tag ein neuer Fisch auf Ihrem GitHub-Profil, Blog oder Ihrer Notion-Seite. Fügen Sie diese Zeile in eine beliebige Markdown-Datei ein:

```markdown
[![Fish of the day](https://fishalbum.com/today.svg)](https://fishalbum.com/today/)
```

(Der `today.svg`-Endpunkt geht mit der Website fishalbum.com live; die tägliche Auswahl rotiert bereits durch die fertigen Sticker.)

## Galerie

### Buntbarsche · *Cichlidae* — 2 Arten

<img src="previews/families/cichlidae.webp" alt="Sticker von Buntbarschen" width="100%">

### Karpfen und Elritzen · *Cyprinidae* — 2 Arten

<img src="previews/families/cyprinidae.webp" alt="Sticker von Karpfenfischen" width="100%">

### Guramis · *Osphronemidae* — 1 Art

<img src="previews/families/osphronemidae.webp" alt="Sticker von Guramis" width="100%">

### Lebendgebärende · *Poeciliidae* — 1 Art

<img src="previews/families/poeciliidae.webp" alt="Sticker von Lebendgebärenden" width="100%">

### Salmler · *Characidae* — 1 Art

<img src="previews/families/characidae.webp" alt="Sticker von Salmlern" width="100%">

### Panzerwelse · *Callichthyidae* — 1 Art

<img src="previews/families/callichthyidae.webp" alt="Sticker von Panzerwelsen" width="100%">

### Riffbarsche · *Pomacentridae* — 1 Art

<img src="previews/families/pomacentridae.webp" alt="Sticker von Riffbarschen" width="100%">

### Einer aus jeder Ordnung

<img src="previews/orders.webp" alt="Ein Sticker aus jeder der 6 Ordnungen" width="100%">

## Was enthalten ist

| | |
|---|---|
| `stickers/<Order>/<Family>/<Genus_species>.webp` | Ein transparenter Sticker pro Art mit weißem Umriss, etwa 1,000 px an der langen Seite |
| `data/species.json` | Ein Datensatz pro Art, der vollständige Datensatz: Taxonomie, Namen, IDs, Verbreitung, Merkmale, Pflegedaten, Schutzstatus, der Sticker und seine Quelle. Feldreferenz: [data/README.md](data/README.md) |
| `data/species.csv` | Dasselbe, flach für Tabellenkalkulationen |
| `data/names.csv` | Namen in jeder Sprache, die der Datensatz hat (bisher Englisch, vereinfachtes und traditionelles Chinesisch — der Spaltensatz wächst mit den Daten) |
| `data/languages.json` | Die in den Namensdaten verwendeten Sprachcodes |
| `data/care-guide.zh-Hans.json` | Chinesische Pflegehinweise (Aussehen, Haltung, Mitbewohner, Warnhinweise) für jede Art im Datensatz, CC BY-SA 4.0 |

Ein Datensatz sieht so aus (Namen gekürzt):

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

## Abdeckung

- **12 Arten** in den Daten: 8 Süßwasser, 4 marin; 6 Ordnungen, 9 Familien.
- **9 Sticker gemacht**: 8 `final` (Prüfung bestanden), 1 `draft` (der Kampffisch — erzeugt, bevor es den Schritt mit dem Referenzboard gab, bleibt Entwurf, bis er mit Fotografien neu gemacht wird).
- **3 Arten warten**: blue tang, blue-green chromis, mandarinfish.
- Namen in bisher **3 Sprachen**; die Namenstabelle ist so gebaut, dass sie genau so wächst, wie die der Vogelbibliothek es tat.

## Wie die Sticker gemacht wurden und wie gut sie sind

Jeder Sticker wird aus einem Board von Referenzfotos der echten Art erzeugt (CC-lizenzierte iNaturalist-Beobachtungen), in einer standardisierten Seitenprofil-Pose auf grünem Hintergrund, dann freigestellt, mit seinem weißen Umriss versehen und von einem zweiten KI-Prüfer anhand der Fotos nach fünf Punkten bewertet: Identifikation (muss perfekt sein), Muster, Farbe, Form und Handwerk. Die 8 fertigen Sticker erreichen 90–100 von 100 Punkten, im Durchschnitt 96 — und der Prüfer ist eine KI, kein Ichthyologe, also bedeuten die Punkte „geprüft“, nicht „zertifiziert“. Eine von neun Erzeugungen wurde bisher rundweg abgelehnt (ein Goldfisch, gezeichnet mit der falschen Körperform) und neu gemacht. Die vollständige Methode, die tatsächlichen Prompts und was wir gelernt haben, stehen in [docs/how-the-stickers-are-made.md](docs/how-the-stickers-are-made.md).

## Über die Referenzfotos

Referenzfotos sind nicht Teil dieses Repositorys. Der Datensatz jedes Stickers nennt die Beobachtung, aus der sein Board stammte, den Fotografen und die Lizenz des Fotos. Wenn Sie Fotograf sind und glauben, dass ein Sticker auf eine Weise von Ihrem Foto abgeleitet ist, der Sie widersprechen, öffnen Sie ein Takedown-Issue — der Sticker wird aus anderen Referenzen neu erzeugt oder innerhalb von 7 Tagen entfernt.

## Nutzen Sie es

Rohdateien können direkt geladen werden:

```
https://raw.githubusercontent.com/adsorgcn/fish-sticker/main/stickers/Perciformes/Osphronemidae/Betta_splendens.webp
```

```python
import json
species = json.load(open("data/species.json"))["species"]
by_name = {s["scientificName"]: s for s in species}
print(by_name["Betta splendens"]["names"]["zh-Hans"], by_name["Betta splendens"]["sticker"]["file"])
```

Das Repository ist in diesem Pilot etwa 6 MB groß. Um nur die Daten und ein paar Sticker zu holen:

```bash
git clone --filter=blob:none --sparse https://github.com/adsorgcn/fish-sticker
cd fish-sticker && git sparse-checkout set data stickers/Perciformes
```

## Genutzt von

- [fishalbum.com](https://fishalbum.com) — der begleitende Führer, aufgebaut auf dieser Bibliothek.
- Nutzen Sie diese Sticker in Ihrer App, Website, Ihrem Buch oder Video? Öffnen Sie ein Issue, und wir listen Sie hier — mit Dank an die Vogelbibliothek unten, deren „Genutzt von“-Liste das ist, wozu eine offene Sticker-Bibliothek heranwächst.

## Danksagungen

Struktur, Lizenzmodell und der Ansatz offener Verbreitung folgen [huashu-bird-sticker](https://github.com/alchaincyf/huashu-bird-sticker) von [Huashu (花叔)](https://github.com/alchaincyf) — die Vogelbibliothek, zu der dieses Projekt das Fisch-Gegenstück ist, gebaut mit Dank und ohne kopierte Inhalte. Taxonomie: Catalogue of Life / GBIF (CC BY 4.0), abgeglichen mit Eschmeyer's Catalog of Fishes (California Academy of Sciences); marine IDs: WoRMS (CC BY 4.0). Referenzfotos: iNaturalist-Beobachter, pro Sticker in den Daten genannt. Pflegedaten: für dieses Projekt geschrieben.
