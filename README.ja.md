# 世界の観賞魚のための魚ステッカー

<img src="previews/header.webp" alt="fish-sticker: the pilot set — betta, guppy, neon tetra, angelfish, goldfish, zebrafish, ram, corydoras, clownfish" width="100%">

**adsorgcn が公開する世界の観賞魚ステッカーライブラリ：世界の統一分類（Catalogue of Life）に沿って整理した観賞魚を、1種につき1枚の白フチステッカーにし、多言語の魚名と分布・習性・飼育データを付けたもの。[中文說明 →](README.zh-Hans.md)**

[English](README.md) · [简体中文](README.zh-Hans.md) · [繁體中文](README.zh-Hant.md) · **日本語** · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md) · [العربية](README.ar.md)

<a href="https://fishalbum.com/?utm_source=github&utm_medium=readme&utm_campaign=fish-sticker"><img src="previews/fishalbum.webp" alt="Fish Album: every ornamental fish, one sticker each. fishalbum.com" width="100%"></a>

**ライブラリ全体の活用例は [fishalbum.com](https://fishalbum.com/?utm_source=github&utm_medium=readme&utm_campaign=fish-sticker) で。** Fish Album はこれらのステッカーを基に作られた無料の魚ガイドです。名前でどの種でも検索でき、必要な水槽・水質・混泳相手を確認し、購入前に飼育データをチェックできます。

**毎日更新：[Today in Fish](https://fishalbum.com/daily/?utm_source=github&utm_medium=readme&utm_campaign=today-in-fish)。** これらのステッカーを基にした、1日1本の短い魚の物語：そっくりなペアの見分け方、名前の由来になった魚、その種が家庭の水槽で実際に必要とするもの。

[adsorgcn](https://github.com/adsorgcn) によるプロジェクト。本ライブラリは [Catalogue of Life](https://www.catalogueoflife.org/)（GBIF Backbone 経由）に従い、すべての魚名を魚類の学名の権威である [Eschmeyer's Catalog of Fishes](https://researcharchive.calacademy.org/research/ichthyology/catalog/fishcatmain.asp) と照合しながら、1種ずつ構築しています。これは鳥類における AviList と同じ役割です。パイロットセットは、淡水と海水にまたがる、最もよく飼育される水槽魚 12 種（6目9科）を収録しています。データ内のすべての種には、分類・名前・データベース横断 ID・原産地、そしてアクアリストが使える飼育データという構造化データがあり、完成した種にはすべてステッカーがあります。

> **パイロットリリース（v0.2.0）。** データには 12 種が収録され、ステッカーは 9 枚完成しています（レビュー済みの `final` が 8 枚、`draft` が 1 枚）。この README の数値は、今日の [`data/`](data/) の実数であり、バッチごとに増えていきます。構造・ライセンス・パイプラインは確定済みで、若いのはカバー範囲だけです。

![9 stickers from 6 fish orders](previews/hero.webp)

**AI 生成であり、すべてのファイルにその旨が明記されています。** 各ステッカーファイルには、それが写真ではなく AI 生成のイラストであること（IPTC Digital Source Type `trainedAlgorithmicMedia`）、AI レビュアーが参照写真と照らしてレビューしたもので誤りを含む可能性があること、ライセンス、そしてこのリポジトリへのリンクを示す XMP/IPTC メタデータが含まれています。

**ライセンスの要点：** ステッカーは [CC BY 4.0](LICENSE.md) でライセンスされています。fish-sticker へのクレジットとこのリポジトリへのリンクを付けていただければ、商用利用・編集・再配布を含むあらゆる用途に使用できます。データは MIT で、サードパーティ部分は [NOTICE](NOTICE.md) に記載されています。

## 1行でステッカーを使う

すべてのステッカーは jsDelivr CDN（CORS 有効）から配信されているので、ページに直接貼れます：

```html
<img src="https://cdn.jsdelivr.net/gh/adsorgcn/fish-sticker@main/stickers/Perciformes/Osphronemidae/Betta_splendens.webp" alt="Siamese fighting fish" width="240">
```

名前で魚を調べるには、[`data/stickers.json`](data/stickers.json) を読み込んでください（各種の学名・英語名・中国語名、ファイルパス、fishalbum.com の種ページ）。利用可能なすべての言語の名前は [`data/names.csv`](data/names.csv) にあります。

```js
const idx = await (await fetch("https://cdn.jsdelivr.net/gh/adsorgcn/fish-sticker@main/data/stickers.json")).json();
const s = idx.stickers.find(x => x.en === "Neon tetra");
const url = idx.cdn + s.file;  // the sticker URL
```

## 今日の魚

GitHub プロフィール、ブログ、Notion ページに、毎日新しい魚を。この行を任意の Markdown ファイルに貼るだけです：

```markdown
[![Fish of the day](https://fishalbum.com/today.svg)](https://fishalbum.com/today/)
```

（`today.svg` エンドポイントは fishalbum.com サイトと同時に公開されます。日替わりの選出はすでに完成済みステッカーの中でローテーションしています。）

## ギャラリー

### シクリッド · *Cichlidae* — 2種

<img src="previews/families/cichlidae.webp" alt="Cichlid stickers" width="100%">

### コイとミノー · *Cyprinidae* — 2種

<img src="previews/families/cyprinidae.webp" alt="Cyprinid stickers" width="100%">

### グラミー · *Osphronemidae* — 1種

<img src="previews/families/osphronemidae.webp" alt="Gourami stickers" width="100%">

### 卵胎生魚 · *Poeciliidae* — 1種

<img src="previews/families/poeciliidae.webp" alt="Livebearer stickers" width="100%">

### カラシン · *Characidae* — 1種

<img src="previews/families/characidae.webp" alt="Characin stickers" width="100%">

### カリクティス科のナマズ · *Callichthyidae* — 1種

<img src="previews/families/callichthyidae.webp" alt="Armored catfish stickers" width="100%">

### スズメダイ · *Pomacentridae* — 1種

<img src="previews/families/pomacentridae.webp" alt="Damselfish stickers" width="100%">

### 各目から1枚ずつ

<img src="previews/orders.webp" alt="One sticker from each of the 6 orders" width="100%">

## 中身

| | |
|---|---|
| `stickers/<Order>/<Family>/<Genus_species>.webp` | 1種につき1枚、白フチ付きの透明ステッカー、長辺約 1,000 px |
| `data/species.json` | 1種につき1レコードの完全なデータセット：分類、名前、ID、分布、特徴、飼育データ、保全状況、ステッカーとその出典。フィールドリファレンス：[data/README.md](data/README.md) |
| `data/species.csv` | 同内容をスプレッドシート用に平らにしたもの |
| `data/names.csv` | データセットが持つすべての言語の名前（現時点では英語、簡体字・繁体字中国語 — 列はデータとともに増えます） |
| `data/languages.json` | 名前データで使う言語コード |
| `data/care-guide.zh-Hans.json` | データセット内の全種についての中国語飼育ガイド注記（見た目、飼育、混泳、注意点）、CC BY-SA 4.0 |

レコードはこんな形です（名前は省略）：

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

## カバー範囲

- データに **12 種**：淡水 8 種、海水 4 種。6目9科。
- **ステッカー 9 枚完成**：`final`（レビュー合格）8 枚、`draft` 1 枚（ベタ — 参照ボードの工程ができる前に生成されたため、写真で作り直すまでドラフトのまま）。
- **3 種が待ち状態**：ナンヨウハギ、デバスズメダイ、ニシキテグリ。
- 名前は現時点で **3 言語**。名前テーブルは、鳥ライブラリがそうだったのとまったく同じように増えていく作りです。

## ステッカーの作り方と出来ばえ

各ステッカーは、実在の種の参照写真ボード（CC ライセンスの iNaturalist 観察記録）から、標準的な横向きポーズでグリーンスクリーンを背景に生成し、切り抜いて白フチを付け、もう1人の AI レビュアーが写真と照らして5項目で採点します：同定（満点必須）、模様、色彩、体型、仕上がり。完成した 8 枚のスコアは 100 点中 90–100 点、平均 96 点です。ただしレビュアーは魚類学者ではなく AI なので、このスコアは「認証済み」ではなく「チェック済み」を意味します。これまでの生成 9 回のうち 1 回は全面的に却下され（金魚が間違った体型で描かれた）、作り直されました。手法の全体、実際に使ったプロンプト、学んだことは [docs/how-the-stickers-are-made.md](docs/how-the-stickers-are-made.md) にあります。

## 参照写真について

参照写真はこのリポジトリの一部ではありません。各ステッカーのデータレコードには、そのボードの出典となった観察記録、撮影者、写真のライセンスが記されています。撮影者の方で、ご自身の写真から派生したステッカーに異議がある場合は、削除申請の issue を開いてください。ステッカーは他の参照から再生成されるか、7 日以内に削除されます。

## 使い方

生ファイルは直接読み込めます：

```
https://raw.githubusercontent.com/adsorgcn/fish-sticker/main/stickers/Perciformes/Osphronemidae/Betta_splendens.webp
```

```python
import json
species = json.load(open("data/species.json"))["species"]
by_name = {s["scientificName"]: s for s in species}
print(by_name["Betta splendens"]["names"]["zh-Hans"], by_name["Betta splendens"]["sticker"]["file"])
```

このパイロットのリポジトリは約 6 MB です。データと数枚のステッカーだけを取得するには：

```bash
git clone --filter=blob:none --sparse https://github.com/adsorgcn/fish-sticker
cd fish-sticker && git sparse-checkout set data stickers/Perciformes
```

## 利用例

- [fishalbum.com](https://fishalbum.com) — このライブラリを基に作られたコンパニオンガイド。
- あなたのアプリ、サイト、本、動画でこれらのステッカーを使っていますか？ issue を開いていただければ、ここに掲載します。下の鳥ライブラリに感謝を込めて — その「利用例」リストこそ、オープンなステッカーライブラリが成長していく姿です。

## クレジット

構造、ライセンスモデル、オープンな配布の考え方は、[Huashu（花叔）](https://github.com/alchaincyf) の [huashu-bird-sticker](https://github.com/alchaincyf/huashu-bird-sticker) に従っています。本プロジェクトはその魚版であり、感謝とともに、内容のコピーは一切なく構築しました。分類：Catalogue of Life / GBIF（CC BY 4.0）、Eschmeyer's Catalog of Fishes（California Academy of Sciences）と照合。海水種の ID：WoRMS（CC BY 4.0）。参照写真：iNaturalist の観察者の皆さま（データ内でステッカーごとにクレジット）。飼育データ：本プロジェクトのために執筆。
