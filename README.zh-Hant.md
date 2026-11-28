# 全球觀賞魚物種的魚類貼紙

<img src="previews/header.webp" alt="fish-sticker: the pilot set — betta, guppy, neon tetra, angelfish, goldfish, zebrafish, ram, corydoras, clownfish" width="100%">

**adsorgcn 開源的全球觀賞魚貼紙庫：按全球統一分類（Catalogue of Life）整理的觀賞魚，每種一張白邊貼紙，附多語種魚名和分布、習性、飼養數據。[中文說明 →](README.zh-Hans.md)**

[English](README.md) · [简体中文](README.zh-Hans.md) · **繁體中文** · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md) · [العربية](README.ar.md)

<a href="https://fishalbum.com/?utm_source=github&utm_medium=readme&utm_campaign=fish-sticker"><img src="previews/fishalbum.webp" alt="Fish Album: every ornamental fish, one sticker each. fishalbum.com" width="100%"></a>

**在 [fishalbum.com](https://fishalbum.com/?utm_source=github&utm_medium=readme&utm_campaign=fish-sticker) 看整個貼紙庫的實際應用。** Fish Album 是以這些貼紙為基礎的免費魚類指南：按名字查詢任何物種，查看它需要什麼魚缸、水質和混養夥伴，並在購買前核對它的飼養數據。

**每天更新：[Today in Fish](https://fishalbum.com/daily/?utm_source=github&utm_medium=readme&utm_campaign=today-in-fish)。** 每天一篇簡短的魚類故事，以這些貼紙為基礎：長得相像的魚對子以及如何分辨它們、一個名字背後的魚、一個物種在家庭魚缸裡真正需要什麼。

由 [adsorgcn](https://github.com/adsorgcn) 製作。本庫逐種建立，遵循 [Catalogue of Life](https://www.catalogueoflife.org/)（經由 GBIF Backbone），每個魚名都與魚類學名的權威 [Eschmeyer's Catalog of Fishes](https://researcharchive.calacademy.org/research/ichthyology/catalog/fishcatmain.asp) 交叉核對——它扮演的正是 AviList 對鳥類的角色。試點集涵蓋 12 種最常飼養的水族物種，跨 6 目 9 科，含淡水與海水。每個物種的數據都包含結構化數據：分類、名稱、跨資料庫 ID、原產地，以及魚友能用的飼養數據；每個已完成的物種都有一張貼紙。

> **試點發布（v0.2.0）。** 數據中已有 12 個物種；已製作 9 張貼紙（8 張審核通過的 `final`、1 張 `draft`）。本 README 中的數量是今天 [`data/`](data/) 裡的真實數量，隨每個批次增長。結構、授權與管線已經定案——只有覆蓋量還年輕。

![9 stickers from 6 fish orders](previews/hero.webp)

**AI 生成，且每個檔案都如此標明。** 每張貼紙檔案都帶有 XMP/IPTC 中繼資料，說明它是 AI 生成的插圖、不是照片（IPTC Digital Source Type `trainedAlgorithmicMedia`），它已由 AI 審核者對照參考照片審核、可能含有錯誤，以及授權條款和鏈回本庫的連結。

**授權簡述：** 貼紙按 [CC BY 4.0](LICENSE.md) 授權：可用於任何用途，包括商業使用、編輯和再分發，只要註明 fish-sticker 出處並附上鏈回本庫的連結。數據為 MIT，第三方部分列於 [NOTICE](NOTICE.md)。

## 一行代碼用貼紙

每張貼紙都由 jsDelivr CDN 提供服務（開啟 CORS），可以直接放進頁面：

```html
<img src="https://cdn.jsdelivr.net/gh/adsorgcn/fish-sticker@main/stickers/Perciformes/Osphronemidae/Betta_splendens.webp" alt="Siamese fighting fish" width="240">
```

按名字查魚，載入 [`data/stickers.json`](data/stickers.json)（每種的學名、英文和中文名、檔案路徑和 fishalbum.com 上的物種頁面）。所有可用語言的名稱都在 [`data/names.csv`](data/names.csv)。

```js
const idx = await (await fetch("https://cdn.jsdelivr.net/gh/adsorgcn/fish-sticker@main/data/stickers.json")).json();
const s = idx.stickers.find(x => x.en === "Neon tetra");
const url = idx.cdn + s.file;  // the sticker URL
```

## 每日一魚

每天在你的 GitHub 主頁、部落格或 Notion 頁面上換一條新魚。把這行貼進任何 Markdown 檔案：

```markdown
[![Fish of the day](https://fishalbum.com/today.svg)](https://fishalbum.com/today/)
```

（`today.svg` 端點隨 fishalbum.com 網站上線；每日精選已經在已完成的貼紙中輪換。）

## 圖庫

### 麗魚科 · *Cichlidae* — 2 種

<img src="previews/families/cichlidae.webp" alt="Cichlid stickers" width="100%">

### 鯉科 · *Cyprinidae* — 2 種

<img src="previews/families/cyprinidae.webp" alt="Cyprinid stickers" width="100%">

### 絲足鱸科 · *Osphronemidae* — 1 種

<img src="previews/families/osphronemidae.webp" alt="Gourami stickers" width="100%">

### 花鱂科 · *Poeciliidae* — 1 種

<img src="previews/families/poeciliidae.webp" alt="Livebearer stickers" width="100%">

### 脂鯉科 · *Characidae* — 1 種

<img src="previews/families/characidae.webp" alt="Characin stickers" width="100%">

### 美鯰科 · *Callichthyidae* — 1 種

<img src="previews/families/callichthyidae.webp" alt="Armored catfish stickers" width="100%">

### 雀鯛科 · *Pomacentridae* — 1 種

<img src="previews/families/pomacentridae.webp" alt="Damselfish stickers" width="100%">

### 每目一張

<img src="previews/orders.webp" alt="One sticker from each of the 6 orders" width="100%">

## 庫裡有什麼

| | |
|---|---|
| `stickers/<Order>/<Family>/<Genus_species>.webp` | 每種一張帶白邊的透明貼紙，長邊約 1,000 px |
| `data/species.json` | 每種一條記錄，完整數據集：分類、名稱、ID、分布、特徵、飼養數據、保育狀態、貼紙及其來源。欄位說明：[data/README.md](data/README.md) |
| `data/species.csv` | 同上，攤平供試算表使用 |
| `data/names.csv` | 數據集擁有的每種語言的名稱（目前有英文、簡體和繁體中文——欄位隨數據增長） |
| `data/languages.json` | 名稱數據中使用的語言代碼 |
| `data/care-guide.zh-Hans.json` | 數據集中每個物種的中文飼養指南註記（外觀、飼養、混養、注意事項），CC BY-SA 4.0 |

一條記錄長這樣（名稱已縮略）：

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

## 覆蓋情況

- 數據中有 **12 個物種**：8 種淡水、4 種海水；6 目、9 科。
- **已製作 9 張貼紙**：8 張 `final`（審核通過）、1 張 `draft`（鬥魚——在參考照片板步驟存在之前生成，在用照片重做之前保留為草稿）。
- **3 個物種在等待**：藍吊、青魔、綠麒麟。
- 目前名稱有 **3 種語言**；名稱表的增長方式與鳥類庫當年完全相同。

## 貼紙是怎麼做的，品質如何

每張貼紙都以真實物種的參考照片板（CC 授權的 iNaturalist 觀察記錄）為依據生成，採用標準側面姿勢、在綠幕上拍攝，然後抠圖、加上白邊，再由第二位 AI 審核者對照照片按五項評分：辨識度（必須滿分）、花紋、顏色、體型和工藝。8 張完成的貼紙得分在 100 分中 90–100 分，平均 96 分——而且審核者是 AI，不是魚類學家，所以分數的含義是「已核查」，不是「已認證」。到目前為止，九次生成中有一次被直接拒收（一條金魚被畫成了錯誤的體型）並重做。完整方法、實際使用的提示詞和我們的經驗都在 [docs/how-the-stickers-are-made.md](docs/how-the-stickers-are-made.md)。

## 關於參考照片

參考照片不屬於本庫。每張貼紙的數據記錄都會註明其照片板來自哪條觀察記錄、攝影師是誰、照片的授權是什麼。如果您是攝影師，認為某張貼紙以您反對的方式衍生自您的照片，請提交下架 issue——該貼紙將在 7 天內以其他參考重新生成或移除。

## 使用方式

原始檔案可以直接載入：

```
https://raw.githubusercontent.com/adsorgcn/fish-sticker/main/stickers/Perciformes/Osphronemidae/Betta_splendens.webp
```

```python
import json
species = json.load(open("data/species.json"))["species"]
by_name = {s["scientificName"]: s for s in species}
print(by_name["Betta splendens"]["names"]["zh-Hans"], by_name["Betta splendens"]["sticker"]["file"])
```

本次試點的庫大小約 6 MB。只抓取數據和幾張貼紙：

```bash
git clone --filter=blob:none --sparse https://github.com/adsorgcn/fish-sticker
cd fish-sticker && git sparse-checkout set data stickers/Perciformes
```

## 使用者

- [fishalbum.com](https://fishalbum.com) — 以本庫為基礎的配套指南。
- 在你的 App、網站、書或影片中使用這些貼紙？提一個 issue，我們會把你列在這裡——並向下面的鳥類庫致意，它的「使用者」列表正是一個開放貼紙庫成長的樣子。

## 致謝

結構、授權模式和開放分發方式遵循 [Huashu（花叔）](https://github.com/alchaincyf) 的 [huashu-bird-sticker](https://github.com/alchaincyf/huashu-bird-sticker)——本項目是它在魚類上的對應版本，致以感謝，且未複製任何內容。分類：Catalogue of Life / GBIF（CC BY 4.0），與 Eschmeyer's Catalog of Fishes（California Academy of Sciences）交叉核對；海水 ID：WoRMS（CC BY 4.0）。參考照片：iNaturalist 觀察者，在數據中逐張貼紙註明。飼養數據：為本項目撰寫。
