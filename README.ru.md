# Стикеры рыб для видов декоративных рыб мира

<img src="previews/header.webp" alt="fish-sticker: пилотный набор — петушок, гуппи, неоновая тетра, скалярия, золотая рыбка, данио, рамирези, коридорас" width="100%">

**Открытая библиотека стикеров декоративных рыб мира от adsorgcn: декоративные рыбы, упорядоченные по единой глобальной классификации (Catalogue of Life), по одному стикеру с белой обводкой на каждый вид, с названиями рыб на нескольких языках и данными о распространении, поведении и содержании. [Описание на китайском →](README.zh-Hans.md)**

[English](README.md) · [简体中文](README.zh-Hans.md) · [繁體中文](README.zh-Hant.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · **Русский** · [العربية](README.ar.md)

<a href="https://fishalbum.com/?utm_source=github&utm_medium=readme&utm_campaign=fish-sticker"><img src="previews/fishalbum.webp" alt="Fish Album: every ornamental fish, one sticker each. fishalbum.com" width="100%"></a>

**Смотрите всю библиотеку в деле на [fishalbum.com](https://fishalbum.com/?utm_source=github&utm_medium=readme&utm_campaign=fish-sticker).** Fish Album — это бесплатный справочник рыб, построенный на этих стикерах: найдите любой вид по названию, посмотрите, какой аквариум, вода и соседи ему нужны, и проверьте данные по содержанию до покупки.

**Новое каждый день: [Today in Fish](https://fishalbum.com/daily/?utm_source=github&utm_medium=readme&utm_campaign=today-in-fish).** Одна короткая история о рыбах в день, построенная на этих стикерах: похожие пары видов и как их различить, рыба, стоящая за названием, что виду на самом деле нужно в домашнем аквариуме.

Автор — [adsorgcn](https://github.com/adsorgcn). Эта библиотека строится вид за видом, следуя [Catalogue of Life](https://www.catalogueoflife.org/) (через GBIF Backbone), при этом каждое название рыбы сверяется с [Eschmeyer's Catalog of Fishes](https://researcharchive.calacademy.org/research/ichthyology/catalog/fishcatmain.asp) — авторитетным источником по названиям рыб, играющим ту же роль, что AviList для птиц. Пилотный набор охватывает 12 самых популярных аквариумных видов из 6 отрядов и 9 семейств, пресноводных и морских. У каждого вида в данных есть структурированные данные: таксономия, названия, ID в разных базах данных, происхождение и данные по содержанию, которыми может пользоваться аквариумист; у каждого завершённого вида есть стикер.

> **Пилотный выпуск (v0.2.0).** В данных 12 видов; сделано 9 стикеров (8 проверенных `final`, 1 `draft`). Цифры в этом README — реальные цифры, которые сегодня находятся в [`data/`](data/), и они растут с каждой партией. Структура, лицензирование и конвейер окончательны — молода пока только полнота охвата.

![9 stickers from 6 fish orders](previews/hero.webp)

**Сгенерировано ИИ, и каждый файл об этом говорит.** Каждый файл стикера содержит метаданные XMP/IPTC, в которых указано, что это иллюстрация, сгенерированная ИИ, а не фотография (IPTC Digital Source Type `trainedAlgorithmicMedia`), что она была проверена по референсным фотографиям рецензентом-ИИ и может содержать ошибки, лицензию и ссылку обратно на этот репозиторий.

**Лицензия вкратце:** стикеры лицензированы под [CC BY 4.0](LICENSE.md): используйте их для чего угодно, включая коммерческую работу, редактирование и распространение, при условии, что вы укажете fish-sticker со ссылкой на этот репозиторий. Данные — MIT, а сторонние части перечислены в [NOTICE](NOTICE.md).

## Используйте стикер одной строкой

Каждый стикер раздаётся через CDN jsDelivr (CORS включён), поэтому его можно вставить прямо в страницу:

```html
<img src="https://cdn.jsdelivr.net/gh/adsorgcn/fish-sticker@main/stickers/Perciformes/Osphronemidae/Betta_splendens.webp" alt="Siamese fighting fish" width="240">
```

Чтобы найти рыбу по названию, загрузите [`data/stickers.json`](data/stickers.json) (научное, английское и китайское название, путь к файлу и страница вида на fishalbum.com для каждого вида). Названия на всех доступных языках находятся в [`data/names.csv`](data/names.csv).

```js
const idx = await (await fetch("https://cdn.jsdelivr.net/gh/adsorgcn/fish-sticker@main/data/stickers.json")).json();
const s = idx.stickers.find(x => x.en === "Neon tetra");
const url = idx.cdn + s.file;  // the sticker URL
```

## Рыба дня

Новая рыба в вашем профиле GitHub, блоге или на странице Notion каждый день. Вставьте эту строку в любой файл Markdown:

```markdown
[![Fish of the day](https://fishalbum.com/today.svg)](https://fishalbum.com/today/)
```

(Эндпоинт `today.svg` заработает вместе с сайтом fishalbum.com; ежедневный выбор уже ротируется по готовым стикерам.)

## Галерея

### Цихлиды · *Cichlidae* — 2 вида

<img src="previews/families/cichlidae.webp" alt="Стикеры цихлид" width="100%">

### Карпы и гольяны · *Cyprinidae* — 2 вида

<img src="previews/families/cyprinidae.webp" alt="Стикеры карповых" width="100%">

### Гурами · *Osphronemidae* — 1 вид

<img src="previews/families/osphronemidae.webp" alt="Стикеры гурами" width="100%">

### Живородящие · *Poeciliidae* — 1 вид

<img src="previews/families/poeciliidae.webp" alt="Стикеры живородящих" width="100%">

### Харациновые · *Characidae* — 1 вид

<img src="previews/families/characidae.webp" alt="Стикеры харациновых" width="100%">

### Панцирные сомы · *Callichthyidae* — 1 вид

<img src="previews/families/callichthyidae.webp" alt="Стикеры панцирных сомов" width="100%">

### Рыбы-ласточки · *Pomacentridae* — 1 вид

<img src="previews/families/pomacentridae.webp" alt="Стикеры рыб-ласточек" width="100%">

### По одному из каждого отряда

<img src="previews/orders.webp" alt="По одному стикеру из каждого из 6 отрядов" width="100%">

## Что внутри

| | |
|---|---|
| `stickers/<Order>/<Family>/<Genus_species>.webp` | Один прозрачный стикер на вид с белой обводкой, около 1,000 px по длинной стороне |
| `data/species.json` | Одна запись на вид, полный набор данных: таксономия, названия, ID, ареал, признаки, данные по содержанию, охранный статус, стикер и его источник. Справочник полей: [data/README.md](data/README.md) |
| `data/species.csv` | То же самое, в плоском виде для электронных таблиц |
| `data/names.csv` | Названия на каждом языке, который есть в наборе данных (пока английский, упрощённый и традиционный китайский — набор столбцов растёт вместе с данными) |
| `data/languages.json` | Коды языков, используемые в данных названий |
| `data/care-guide.zh-Hans.json` | Заметки китайского руководства по содержанию (внешний вид, содержание, соседи по аквариуму, на что обратить внимание) для каждого вида в наборе данных, CC BY-SA 4.0 |

Запись выглядит так (названия сокращены):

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

## Охват

- **12 видов** в данных: 8 пресноводных, 4 морских; 6 отрядов, 9 семейств.
- **Сделано 9 стикеров**: 8 `final` (прошли проверку), 1 `draft` (петушок — сгенерирован до того, как появился шаг с референсной доской, и остаётся черновиком, пока не будет переделан с фотографиями).
- **3 вида в ожидании**: blue tang, blue-green chromis, mandarinfish.
- Названия пока на **3 языках**; таблица названий построена так, чтобы расти точно так же, как росла таблица библиотеки птиц.

## Как делались стикеры и насколько они хороши

Каждый стикер генерируется с доски референсных фотографий реального вида (наблюдения iNaturalist с лицензией CC), в стандартной позе в профиль на зелёном фоне, затем вырезается, получает белую обводку и оценивается вторым рецензентом-ИИ по фотографиям по пяти пунктам: идентификация (должна быть безупречной), узор, цвет, форма и исполнение. 8 готовых стикеров набирают 90–100 из 100, в среднем 96 — а рецензент — ИИ, а не ихтиолог, поэтому баллы означают «проверено», а не «сертифицировано». Одна генерация из девяти на данный момент была отклонена полностью (золотая рыбка, нарисованная с неверной формой тела) и переделана. Полный метод, настоящие промпты и то, что мы узнали, находятся в [docs/how-the-stickers-are-made.md](docs/how-the-stickers-are-made.md).

## О референсных фотографиях

Референсные фотографии не являются частью этого репозитория. В записи данных каждого стикера указаны наблюдение, из которого была взята его доска, фотограф и лицензия фотографии. Если вы фотограф и считаете, что стикер производен от вашей фотографии способом, против которого вы возражаете, откройте issue о снятии — стикер будет перегенерирован с других референсов или удалён в течение 7 дней.

## Используйте это

Необработанные файлы можно загружать напрямую:

```
https://raw.githubusercontent.com/adsorgcn/fish-sticker/main/stickers/Perciformes/Osphronemidae/Betta_splendens.webp
```

```python
import json
species = json.load(open("data/species.json"))["species"]
by_name = {s["scientificName"]: s for s in species}
print(by_name["Betta splendens"]["names"]["zh-Hans"], by_name["Betta splendens"]["sticker"]["file"])
```

В этом пилоте размер репозитория — около 6 MB. Чтобы получить только данные и несколько стикеров:

```bash
git clone --filter=blob:none --sparse https://github.com/adsorgcn/fish-sticker
cd fish-sticker && git sparse-checkout set data stickers/Perciformes
```

## Используют

- [fishalbum.com](https://fishalbum.com) — сопутствующий справочник, построенный на этой библиотеке.
- Используете эти стикеры в своём приложении, на сайте, в книге или видео? Откройте issue, и мы добавим вас сюда — с благодарностью библиотеке птиц ниже, чей список «Используют» показывает, во что вырастает открытая библиотека стикеров.

## Благодарности

Структура, модель лицензирования и подход к открытому распространению следуют [huashu-bird-sticker](https://github.com/alchaincyf/huashu-bird-sticker) автора [Huashu (花叔)](https://github.com/alchaincyf) — библиотеке птиц, рыбьим аналогом которой является этот проект, построенный с благодарностью и без копирования какого-либо содержимого. Таксономия: Catalogue of Life / GBIF (CC BY 4.0), сверено с Eschmeyer's Catalog of Fishes (California Academy of Sciences); морские ID: WoRMS (CC BY 4.0). Референсные фотографии: наблюдатели iNaturalist, указанные для каждого стикера в данных. Данные по содержанию: написаны для этого проекта.
