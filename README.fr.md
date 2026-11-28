# Autocollants de poissons pour les espèces de poissons d'ornement du monde

<img src="previews/header.webp" alt="fish-sticker : l'ensemble pilote — betta, guppy, tétra néon, scalaire, poisson rouge, danio zébré, ramirezi, corydoras, poisson-clown" width="100%">

**La bibliothèque ouverte d'autocollants de poissons d'ornement du monde entier par adsorgcn : des poissons d'ornement organisés selon la classification mondiale unifiée (Catalogue of Life), un autocollant à bord blanc par espèce, avec des noms de poissons en plusieurs langues et des données sur la répartition, le comportement et l'entretien. [Description en chinois →](README.zh-Hans.md)**

[English](README.md) · [简体中文](README.zh-Hans.md) · [繁體中文](README.zh-Hant.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · **Français** · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md) · [العربية](README.ar.md)

<a href="https://fishalbum.com/?utm_source=github&utm_medium=readme&utm_campaign=fish-sticker"><img src="previews/fishalbum.webp" alt="Fish Album : chaque poisson d'ornement, un autocollant chacun. fishalbum.com" width="100%"></a>

**Voyez toute la bibliothèque en usage sur [fishalbum.com](https://fishalbum.com/?utm_source=github&utm_medium=readme&utm_campaign=fish-sticker).** Fish Album est un guide gratuit sur les poissons construit sur ces autocollants : recherchez n'importe quelle espèce par nom, voyez de quel aquarium, de quelle eau et de quels compagnons elle a besoin, et consultez ses données d'entretien avant de l'acheter.

**Nouveau chaque jour : [Today in Fish](https://fishalbum.com/daily/?utm_source=github&utm_medium=readme&utm_campaign=today-in-fish).** Une courte histoire de poisson par jour, construite sur ces autocollants : des paires d'espèces sosies et comment les distinguer, le poisson derrière un nom, ce dont une espèce a réellement besoin dans un aquarium domestique.

Par [adsorgcn](https://github.com/adsorgcn). Cette bibliothèque se construit espèce par espèce, en suivant le [Catalogue of Life](https://www.catalogueoflife.org/) (via le GBIF Backbone), chaque nom de poisson étant recoupé avec [Eschmeyer's Catalog of Fishes](https://researcharchive.calacademy.org/research/ichthyology/catalog/fishcatmain.asp), l'autorité pour les noms de poissons — le même rôle qu'AviList joue pour les oiseaux. L'ensemble pilote couvre 12 des espèces d'aquarium les plus maintenues, réparties sur 6 ordres et 9 familles, d'eau douce et marines. Chaque espèce des données dispose de données structurées : taxonomie, noms, identifiants inter-bases, origine et données d'entretien utilisables par un aquariophile ; chaque espèce terminée a un autocollant.

> **Version pilote (v0.2.0).** 12 espèces sont dans les données ; 9 autocollants sont réalisés (8 examinés `final`, 1 `draft`). Les chiffres de ce README sont les chiffres réels présents aujourd'hui dans [`data/`](data/) et ils grandissent à chaque lot. La structure, les licences et le pipeline sont définitifs — seule la couverture est jeune.

![9 autocollants de 6 ordres de poissons](previews/hero.webp)

**Générés par IA, et chaque fichier le dit.** Chaque fichier d'autocollant porte des métadonnées XMP/IPTC indiquant qu'il s'agit d'une illustration générée par IA, et non d'une photographie (IPTC Digital Source Type `trainedAlgorithmicMedia`), qu'il a été examiné par rapport à des photographies de référence par un examinateur IA et peut contenir des erreurs, la licence, et un lien de retour vers ce dépôt.

**Licence en bref :** les autocollants sont sous licence [CC BY 4.0](LICENSE.md) : utilisez-les pour tout, y compris le travail commercial, la modification et la redistribution, tant que vous créditez fish-sticker avec un lien vers ce dépôt. Les données sont MIT, et les parties tierces sont listées dans [NOTICE](NOTICE.md).

## Utilisez un autocollant en une ligne

Chaque autocollant est servi par le CDN jsDelivr (CORS activé), vous pouvez donc le placer directement dans une page :

```html
<img src="https://cdn.jsdelivr.net/gh/adsorgcn/fish-sticker@main/stickers/Perciformes/Osphronemidae/Betta_splendens.webp" alt="Siamese fighting fish" width="240">
```

Pour rechercher un poisson par nom, chargez [`data/stickers.json`](data/stickers.json) (nom scientifique, anglais et chinois, chemin du fichier et page de l'espèce sur fishalbum.com pour chaque espèce). Les noms dans toutes les langues disponibles sont dans [`data/names.csv`](data/names.csv).

```js
const idx = await (await fetch("https://cdn.jsdelivr.net/gh/adsorgcn/fish-sticker@main/data/stickers.json")).json();
const s = idx.stickers.find(x => x.en === "Neon tetra");
const url = idx.cdn + s.file;  // the sticker URL
```

## Poisson du jour

Un nouveau poisson sur votre profil GitHub, blog ou page Notion chaque jour. Collez cette ligne dans n'importe quel fichier Markdown :

```markdown
[![Fish of the day](https://fishalbum.com/today.svg)](https://fishalbum.com/today/)
```

(Le point d'accès `today.svg` sera mis en ligne avec le site fishalbum.com ; la sélection quotidienne tourne déjà parmi les autocollants terminés.)

## Galerie

### Cichlidés · *Cichlidae* — 2 espèces

<img src="previews/families/cichlidae.webp" alt="Autocollants de cichlidés" width="100%">

### Carpes et vairons · *Cyprinidae* — 2 espèces

<img src="previews/families/cyprinidae.webp" alt="Autocollants de cyprinidés" width="100%">

### Gouramis · *Osphronemidae* — 1 espèce

<img src="previews/families/osphronemidae.webp" alt="Autocollants de gouramis" width="100%">

### Vivipares · *Poeciliidae* — 1 espèce

<img src="previews/families/poeciliidae.webp" alt="Autocollants de vivipares" width="100%">

### Characidés · *Characidae* — 1 espèce

<img src="previews/families/characidae.webp" alt="Autocollants de characidés" width="100%">

### Poissons-chats cuirassés · *Callichthyidae* — 1 espèce

<img src="previews/families/callichthyidae.webp" alt="Autocollants de poissons-chats cuirassés" width="100%">

### Demoiselles · *Pomacentridae* — 1 espèce

<img src="previews/families/pomacentridae.webp" alt="Autocollants de demoiselles" width="100%">

### Un de chaque ordre

<img src="previews/orders.webp" alt="Un autocollant de chacun des 6 ordres" width="100%">

## Ce qu'il y a dedans

| | |
|---|---|
| `stickers/<Order>/<Family>/<Genus_species>.webp` | Un autocollant transparent par espèce avec un contour blanc, environ 1,000 px sur le côté long |
| `data/species.json` | Un enregistrement par espèce, le jeu de données complet : taxonomie, noms, identifiants, répartition, traits, données d'entretien, statut de conservation, l'autocollant et sa source. Référence des champs : [data/README.md](data/README.md) |
| `data/species.csv` | La même chose, aplatie pour les tableurs |
| `data/names.csv` | Les noms dans chaque langue que possède le jeu de données (anglais, chinois simplifié et traditionnel pour l'instant — l'ensemble des colonnes grandit avec les données) |
| `data/languages.json` | Les codes de langue utilisés dans les données de noms |
| `data/care-guide.zh-Hans.json` | Notes du guide d'entretien en chinois (aspect, maintien, compagnons d'aquarium, points de vigilance) pour chaque espèce du jeu de données, CC BY-SA 4.0 |

Un enregistrement ressemble à ceci (noms raccourcis) :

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

## Couverture

- **12 espèces** dans les données : 8 d'eau douce, 4 marines ; 6 ordres, 9 familles.
- **9 autocollants réalisés** : 8 `final` (révision réussie), 1 `draft` (le betta — généré avant que l'étape du panneau de références n'existe, conservé comme brouillon jusqu'à ce qu'il soit refait avec des photographies).
- **3 espèces en attente** : blue tang, blue-green chromis, mandarinfish.
- Des noms en **3 langues** pour l'instant ; la table des noms est conçue pour grandir exactement comme celle de la bibliothèque d'oiseaux l'a fait.

## Comment les autocollants ont été faits, et ce qu'ils valent

Chaque autocollant est généré à partir d'un panneau de photographies de référence de l'espèce réelle (observations iNaturalist sous licence CC), dans une pose standard de profil latéral sur fond vert, puis détouré, doté de son contour blanc, et noté par un second examinateur IA par rapport aux photographies sur cinq points : identification (doit être parfaite), motif, couleur, forme et facture. Les 8 autocollants terminés obtiennent 90–100 sur 100, avec une moyenne de 96 — et l'examinateur est une IA, pas un ichtyologue, donc les notes signifient « vérifié », pas « certifié ». Une génération sur neuf jusqu'ici a été rejetée d'emblée (un poisson rouge dessiné avec la mauvaise forme de corps) et refaite. La méthode complète, les prompts réels et ce que nous avons appris se trouvent dans [docs/how-the-stickers-are-made.md](docs/how-the-stickers-are-made.md).

## À propos des photos de référence

Les photographies de référence ne font pas partie de ce dépôt. L'enregistrement de données de chaque autocollant nomme l'observation dont son panneau provient, le photographe et la licence de la photo. Si vous êtes photographe et estimez qu'un autocollant dérive de votre photographie d'une manière à laquelle vous vous opposez, ouvrez un ticket de retrait — l'autocollant sera régénéré à partir d'autres références ou retiré sous 7 jours.

## Utilisez-le

Les fichiers bruts peuvent être chargés directement :

```
https://raw.githubusercontent.com/adsorgcn/fish-sticker/main/stickers/Perciformes/Osphronemidae/Betta_splendens.webp
```

```python
import json
species = json.load(open("data/species.json"))["species"]
by_name = {s["scientificName"]: s for s in species}
print(by_name["Betta splendens"]["names"]["zh-Hans"], by_name["Betta splendens"]["sticker"]["file"])
```

Le dépôt fait environ 6 MB dans ce pilote. Pour ne récupérer que les données et quelques autocollants :

```bash
git clone --filter=blob:none --sparse https://github.com/adsorgcn/fish-sticker
cd fish-sticker && git sparse-checkout set data stickers/Perciformes
```

## Utilisé par

- [fishalbum.com](https://fishalbum.com) — le guide compagnon, construit sur cette bibliothèque.
- Vous utilisez ces autocollants dans votre application, site, livre ou vidéo ? Ouvrez un ticket et nous vous listerons ici — avec crédit à la bibliothèque d'oiseaux ci-dessous, dont la liste « Utilisé par » est ce que devient une bibliothèque ouverte d'autocollants.

## Crédits

La structure, le modèle de licence et l'approche de distribution ouverte suivent [huashu-bird-sticker](https://github.com/alchaincyf/huashu-bird-sticker) de [Huashu (花叔)](https://github.com/alchaincyf) — la bibliothèque d'oiseaux dont ce projet est le pendant pour les poissons, construite avec gratitude et sans aucun contenu copié. Taxonomie : Catalogue of Life / GBIF (CC BY 4.0), recoupée avec Eschmeyer's Catalog of Fishes (California Academy of Sciences) ; identifiants marins : WoRMS (CC BY 4.0). Photographies de référence : observateurs iNaturalist, crédités par autocollant dans les données. Données d'entretien : écrites pour ce projet.
