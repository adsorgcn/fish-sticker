# Pegatinas de peces para las especies de peces ornamentales del mundo

<img src="previews/header.webp" alt="fish-sticker: el conjunto piloto — betta, guppy, tetra neón, pez ángel, carpín dorado, pez cebra, ramirezi, coridora, pez payaso" width="100%">

**La biblioteca abierta de pegatinas de peces ornamentales del mundo de adsorgcn: peces ornamentales organizados según la clasificación global unificada (Catalogue of Life), una pegatina con borde blanco por especie, con nombres de peces en varios idiomas y datos de distribución, comportamiento y cuidado. [Descripción en chino →](README.zh-Hans.md)**

[English](README.md) · [简体中文](README.zh-Hans.md) · [繁體中文](README.zh-Hant.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · **Español** · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md) · [العربية](README.ar.md)

<a href="https://fishalbum.com/?utm_source=github&utm_medium=readme&utm_campaign=fish-sticker"><img src="previews/fishalbum.webp" alt="Fish Album: cada pez ornamental, una pegatina cada uno. fishalbum.com" width="100%"></a>

**Ve toda la biblioteca en uso en [fishalbum.com](https://fishalbum.com/?utm_source=github&utm_medium=readme&utm_campaign=fish-sticker).** Fish Album es una guía gratuita de peces construida sobre estas pegatinas: busca cualquier especie por nombre, descubre qué acuario, agua y compañeros necesita, y consulta sus datos de cuidado antes de comprarla.

**Nuevo cada día: [Today in Fish](https://fishalbum.com/daily/?utm_source=github&utm_medium=readme&utm_campaign=today-in-fish).** Una breve historia de peces al día, construida sobre estas pegatinas: pares de especies parecidas y cómo distinguirlas, el pez detrás de un nombre, lo que una especie realmente necesita en un acuario doméstico.

Por [adsorgcn](https://github.com/adsorgcn). Esta biblioteca se está construyendo especie por especie, siguiendo el [Catalogue of Life](https://www.catalogueoflife.org/) (a través del GBIF Backbone), con cada nombre de pez contrastado con [Eschmeyer's Catalog of Fishes](https://researcharchive.calacademy.org/research/ichthyology/catalog/fishcatmain.asp), la autoridad en nombres de peces — el mismo papel que AviList desempeña para las aves. El conjunto piloto cubre 12 de las especies de acuario más mantenidas, repartidas en 6 órdenes y 9 familias, de agua dulce y marinas. Cada especie de los datos tiene datos estructurados: taxonomía, nombres, identificadores entre bases de datos, origen y datos de cuidado que un acuarista puede usar; cada especie terminada tiene una pegatina.

> **Versión piloto (v0.2.0).** Hay 12 especies en los datos; se han hecho 9 pegatinas (8 revisadas como `final`, 1 `draft`). Los conteos de este README son los conteos reales que hay hoy en [`data/`](data/) y crecen con cada lote. La estructura, las licencias y el proceso son definitivos — solo la cobertura es joven.

![9 pegatinas de 6 órdenes de peces](previews/hero.webp)

**Generadas por IA, y cada archivo lo dice.** Cada archivo de pegatina lleva metadatos XMP/IPTC que indican que es una ilustración generada por IA, no una fotografía (IPTC Digital Source Type `trainedAlgorithmicMedia`), que fue revisada contra fotografías de referencia por un revisor de IA y puede contener errores, la licencia y un enlace de vuelta a este repositorio.

**Licencia en resumen:** las pegatinas están licenciadas bajo [CC BY 4.0](LICENSE.md): úsalas para cualquier cosa, incluido trabajo comercial, edición y redistribución, siempre que acredites a fish-sticker con un enlace a este repositorio. Los datos son MIT, y las partes de terceros están listadas en [NOTICE](NOTICE.md).

## Usa una pegatina en una línea

Cada pegatina es servida por la CDN de jsDelivr (CORS habilitado), así que puedes ponerla directamente en una página:

```html
<img src="https://cdn.jsdelivr.net/gh/adsorgcn/fish-sticker@main/stickers/Perciformes/Osphronemidae/Betta_splendens.webp" alt="Siamese fighting fish" width="240">
```

Para buscar un pez por nombre, carga [`data/stickers.json`](data/stickers.json) (nombre científico, inglés y chino, ruta del archivo y la página de la especie en fishalbum.com para cada especie). Los nombres en todos los idiomas disponibles están en [`data/names.csv`](data/names.csv).

```js
const idx = await (await fetch("https://cdn.jsdelivr.net/gh/adsorgcn/fish-sticker@main/data/stickers.json")).json();
const s = idx.stickers.find(x => x.en === "Neon tetra");
const url = idx.cdn + s.file;  // the sticker URL
```

## Pez del día

Un pez nuevo en tu perfil de GitHub, blog o página de Notion cada día. Pega esta línea en cualquier archivo Markdown:

```markdown
[![Fish of the day](https://fishalbum.com/today.svg)](https://fishalbum.com/today/)
```

(El endpoint `today.svg` se activa con el sitio fishalbum.com; la selección diaria ya rota entre las pegatinas terminadas.)

## Galería

### Cíclidos · *Cichlidae* — 2 especies

<img src="previews/families/cichlidae.webp" alt="Pegatinas de cíclidos" width="100%">

### Carpas y piscardos · *Cyprinidae* — 2 especies

<img src="previews/families/cyprinidae.webp" alt="Pegatinas de ciprínidos" width="100%">

### Guramis · *Osphronemidae* — 1 especie

<img src="previews/families/osphronemidae.webp" alt="Pegatinas de guramis" width="100%">

### Vivíparos · *Poeciliidae* — 1 especie

<img src="previews/families/poeciliidae.webp" alt="Pegatinas de vivíparos" width="100%">

### Carácidos · *Characidae* — 1 especie

<img src="previews/families/characidae.webp" alt="Pegatinas de carácidos" width="100%">

### Peces gato acorazados · *Callichthyidae* — 1 especie

<img src="previews/families/callichthyidae.webp" alt="Pegatinas de peces gato acorazados" width="100%">

### Peces damisela · *Pomacentridae* — 1 especie

<img src="previews/families/pomacentridae.webp" alt="Pegatinas de peces damisela" width="100%">

### Uno de cada orden

<img src="previews/orders.webp" alt="Una pegatina de cada uno de los 6 órdenes" width="100%">

## Qué contiene

| | |
|---|---|
| `stickers/<Order>/<Family>/<Genus_species>.webp` | Una pegatina transparente por especie con borde blanco, unos 1,000 px en el lado largo |
| `data/species.json` | Un registro por especie, el conjunto de datos completo: taxonomía, nombres, identificadores, distribución, rasgos, datos de cuidado, estado de conservación, la pegatina y su fuente. Referencia de campos: [data/README.md](data/README.md) |
| `data/species.csv` | Lo mismo, aplanado para hojas de cálculo |
| `data/names.csv` | Nombres en cada idioma que tiene el conjunto de datos (inglés, chino simplificado y tradicional por ahora — el conjunto de columnas crece con los datos) |
| `data/languages.json` | Los códigos de idioma usados en los datos de nombres |
| `data/care-guide.zh-Hans.json` | Notas de la guía de cuidado en chino (aspecto, mantenimiento, compañeros de acuario, puntos de atención) para cada especie del conjunto de datos, CC BY-SA 4.0 |

Un registro se ve así (nombres abreviados):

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

## Cobertura

- **12 especies** en los datos: 8 de agua dulce, 4 marinas; 6 órdenes, 9 familias.
- **9 pegatinas hechas**: 8 `final` (superaron la revisión), 1 `draft` (el betta — generado antes de que existiera el paso del tablero de referencias, se mantiene como borrador hasta que se rehaga con fotografías).
- **3 especies en espera**: blue tang, blue-green chromis, mandarinfish.
- Nombres en **3 idiomas** por ahora; la tabla de nombres está construida para crecer exactamente como lo hizo la de la biblioteca de aves.

## Cómo se hicieron las pegatinas, y qué tan buenas son

Cada pegatina se genera a partir de un tablero de fotografías de referencia de la especie real (observaciones de iNaturalist con licencia CC), en una pose estándar de perfil lateral sobre pantalla verde, luego se recorta, se le da su borde blanco y un segundo revisor de IA la puntúa contra las fotografías en cinco puntos: identificación (debe ser perfecta), patrón, color, forma y acabado. Las 8 pegatinas terminadas puntúan 90–100 de 100, con un promedio de 96 — y el revisor es una IA, no un ictiólogo, así que las puntuaciones significan «revisado», no «certificado». Una generación de cada nueve hasta ahora fue rechazada por completo (un carpín dorado dibujado con la forma corporal equivocada) y rehecha. El método completo, los prompts reales y lo que aprendimos están en [docs/how-the-stickers-are-made.md](docs/how-the-stickers-are-made.md).

## Sobre las fotos de referencia

Las fotografías de referencia no forman parte de este repositorio. El registro de datos de cada pegatina nombra la observación de la que provino su tablero, el fotógrafo y la licencia de la foto. Si eres fotógrafo y crees que una pegatina deriva de tu fotografía de una manera a la que te opones, abre un issue de retirada — la pegatina se regenerará a partir de otras referencias o se eliminará en un plazo de 7 días.

## Úsalo

Los archivos sin procesar pueden cargarse directamente:

```
https://raw.githubusercontent.com/adsorgcn/fish-sticker/main/stickers/Perciformes/Osphronemidae/Betta_splendens.webp
```

```python
import json
species = json.load(open("data/species.json"))["species"]
by_name = {s["scientificName"]: s for s in species}
print(by_name["Betta splendens"]["names"]["zh-Hans"], by_name["Betta splendens"]["sticker"]["file"])
```

El repositorio ocupa unos 6 MB en esta fase piloto. Para obtener solo los datos y unas pocas pegatinas:

```bash
git clone --filter=blob:none --sparse https://github.com/adsorgcn/fish-sticker
cd fish-sticker && git sparse-checkout set data stickers/Perciformes
```

## Usado por

- [fishalbum.com](https://fishalbum.com) — la guía complementaria, construida sobre esta biblioteca.
- ¿Usas estas pegatinas en tu app, sitio, libro o video? Abre un issue y te listaremos aquí — con crédito a la biblioteca de aves de abajo, cuya lista de «Usado por» es aquello en lo que se convierte una biblioteca abierta de pegatinas.

## Créditos

La estructura, el modelo de licencias y el enfoque de distribución abierta siguen a [huashu-bird-sticker](https://github.com/alchaincyf/huashu-bird-sticker) de [Huashu (花叔)](https://github.com/alchaincyf) — la biblioteca de aves de la que este proyecto es la contraparte de peces, construida con agradecimiento y sin copiar contenido. Taxonomía: Catalogue of Life / GBIF (CC BY 4.0), contrastada con Eschmeyer's Catalog of Fishes (California Academy of Sciences); identificadores marinos: WoRMS (CC BY 4.0). Fotografías de referencia: observadores de iNaturalist, acreditados por pegatina en los datos. Datos de cuidado: escritos para este proyecto.
