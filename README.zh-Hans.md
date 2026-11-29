# 全球观赏鱼贴纸库

<img src="previews/header.webp" alt="fish-sticker 试点集：斗鱼、孔雀鱼、霓虹灯鱼、神仙鱼、金鱼、斑马鱼、荷兰凤凰、鼠鱼、小丑鱼" width="100%">

**adsorgcn 开源的全球观赏鱼贴纸库：按全球统一分类（Catalogue of Life）整理的观赏鱼，每种一张白边贴纸，附多语种鱼名和分布、习性、饲养数据。**

[English](README.md) · **简体中文** · [繁體中文](README.zh-Hant.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md) · [العربية](README.ar.md)

<a href="https://fishalbum.com/?utm_source=github&utm_medium=readme&utm_campaign=fish-sticker"><img src="previews/fishalbum-zh.webp" alt="Fish Album：每种观赏鱼，一张贴纸。fishalbum.com" width="100%"></a>

**在 [fishalbum.com](https://fishalbum.com/?utm_source=github&utm_medium=readme&utm_campaign=fish-sticker) 看整个库的用法。** Fish Album 是基于这套贴纸的免费观赏鱼图鉴：按名字查任何物种，看它需要多大的缸、什么水、能和谁混养，买之前先核对饲养数据。

**每天更新：[今日一鱼](https://fishalbum.com/daily/?utm_source=github&utm_medium=readme&utm_campaign=today-in-fish)。** 每天一篇基于这些贴纸的短文：长得像的鱼怎么分、一个名字背后的来历、一个物种在家庭缸里真正需要什么。

由 [adsorgcn](https://github.com/adsorgcn) 维护。本库逐种建设，分类遵循 [Catalogue of Life](https://www.catalogueoflife.org/)（经 GBIF Backbone），每个学名都与鱼类学名的权威 [Eschmeyer's Catalog of Fishes](https://researcharchive.calacademy.org/research/ichthyology/catalog/fishcatmain.asp) 交叉核对——相当于鸟类项目里 AviList 的角色。试点集收录 12 种最常见的观赏鱼，跨 6 目 9 科，淡水海水都有。自 v0.3.0 起，数据里还铺满了全量鱼类骨架——GBIF Backbone 全部已接受鱼类物种，共 47,216 种——先占位，再按科逐个填空。填完的物种都有结构化数据：分类、多语种名、跨库 ID、原产地和能直接用的饲养数据；做完的物种都有贴纸。

> **骨架版（v0.3.0）。** 数据里有 47,216 种——GBIF Backbone 全量鱼类骨架（63 目、760 科）。其中 12 种已完整填好并配贴纸（11 张审核通过 `final`，1 张 `draft`），其余为待填占位。本页所有数字都是 [`data/`](data/) 里今天的真实计数，随每批生产增长。

![6 个目的 12 张贴纸](previews/hero.webp)

**AI 生成，且每个文件都写明了。** 每张贴纸文件都内嵌 XMP/IPTC 元数据，声明它是 AI 生成的插图而非照片（IPTC Digital Source Type `trainedAlgorithmicMedia`）、由 AI 审核者对照参考照片审核过、可能有误、授权方式，并附回链到本仓库。

**授权简述：** 贴纸按 [CC BY 4.0](LICENSE.md) 授权：可用于任何用途，包括商用、修改和再分发，只需署名 fish-sticker 并附仓库链接。数据为 MIT，第三方成分见 [NOTICE](NOTICE.md)。

## 一行代码用贴纸

每张贴纸都经 jsDelivr CDN 分发（开启 CORS），可以直接放进网页：

```html
<img src="https://cdn.jsdelivr.net/gh/adsorgcn/fish-sticker@main/stickers/Perciformes/Osphronemidae/Betta_splendens.webp" alt="暹罗斗鱼" width="240">
```

按名字查鱼，加载 [`data/stickers.json`](data/stickers.json)（含学名、英文名、中文名、文件路径和 fishalbum.com 上的物种页）。全部语种的名字在 [`data/names.csv`](data/names.csv)。

```js
const idx = await (await fetch("https://cdn.jsdelivr.net/gh/adsorgcn/fish-sticker@main/data/stickers.json")).json();
const s = idx.stickers.find(x => x.en === "Neon tetra");
const url = idx.cdn + s.file;  // 贴纸 URL
```

## 今日一鱼

把下面这行贴进任何 Markdown 文件，你的 GitHub 主页、博客或 Notion 上每天一条新鱼：

```markdown
[![Fish of the day](https://fishalbum.com/today.svg)](https://fishalbum.com/today/)
```

（`today.svg` 接口随 fishalbum.com 站点一同上线；每日一鱼已在已完成的贴纸中轮换。）

## 图库

### 丽鱼科 · *Cichlidae* — 2 种

<img src="previews/families/cichlidae.webp" alt="丽鱼科贴纸" width="100%">

### 鲤科 · *Cyprinidae* — 2 种

<img src="previews/families/cyprinidae.webp" alt="鲤科贴纸" width="100%">

### 丝足鲈科 · *Osphronemidae* — 1 种

<img src="previews/families/osphronemidae.webp" alt="丝足鲈科贴纸" width="100%">

### 花鳉科 · *Poeciliidae* — 1 种

<img src="previews/families/poeciliidae.webp" alt="花鳉科贴纸" width="100%">

### 脂鲤科 · *Characidae* — 1 种

<img src="previews/families/characidae.webp" alt="脂鲤科贴纸" width="100%">

### 美鲶科 · *Callichthyidae* — 1 种

<img src="previews/families/callichthyidae.webp" alt="美鲶科贴纸" width="100%">

### 雀鲷科 · *Pomacentridae* — 2 种

<img src="previews/families/pomacentridae.webp" alt="雀鲷科贴纸" width="100%">

### 刺尾鱼科 · *Acanthuridae* — 1 种

<img src="previews/families/acanthuridae.webp" alt="刺尾鱼科贴纸" width="100%">

### 鼠䲗科 · *Callionymidae* — 1 种

<img src="previews/families/callionymidae.webp" alt="鼠䲗科贴纸" width="100%">

### 每个目一张

<img src="previews/orders.webp" alt="6 个目各一张贴纸" width="100%">

## 仓库内容

| | |
|---|---|
| `stickers/<目>/<科>/<属_种>.webp` | 每种一张透明底贴纸，带白色描边，长边约 1,000 px |
| `data/species.json` | 一物种一记录的完整数据集：分类、名称、ID、分布、习性、饲养数据、保护等级、贴纸及其来源。字段说明：[data/README.md](data/README.md) |
| `data/species.csv` | 同上数据，扁平化供电子表格使用 |
| `data/names.csv` | 数据集已有的全部语种名（目前英文、简体中文、繁体中文——列随数据增长） |
| `data/languages.json` | 名称数据使用的语言代码表 |
| `data/care-guide.zh-Hans.json` | 数据集中每个物种的中文饲养图鉴（外观、饲养、混养、注意），CC BY-SA 4.0 |

记录长这样（名称有删节）：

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

## 覆盖进度

- 数据里有 **47,216 种**：GBIF Backbone 全量鱼类骨架，63 目、760 科。其中 12 种已完整填好（淡水 8 种、海水 4 种；6 目 9 科）并配贴纸；其余 47,204 种为待填占位（分类、GBIF key、贴纸状态）。
- 已做 **12 张贴纸**：11 张 `final`（审核通过），1 张 `draft`（斗鱼——在参考照片板流程建立之前生成的，标 draft，等配照片重做）。试点集已完整。
- 名称目前有 **3 个语种**；名称表的结构就是按鸟类库的长法预留的。

## 贴纸怎么做、质量如何

每张贴纸以真实物种的参考照片板（iNaturalist 的 CC 授权观察照片）为依据生成，统一侧面标准姿势、绿幕，再抠图、加白边，然后由第二位 AI 审核者对照照片按五项打分：辨识度（必须满分）、花纹、颜色、体型、工艺。已完成的 11 张得分 90–100（满分 100），平均 96——审核者是 AI 不是鱼类学家，分数的含义是「查过」，不是「鉴定过」。至今 12 次生成里有 1 次被整张拒收（金鱼画错了体型）并重做。完整方法、实际提示词和经验教训见 [docs/how-the-stickers-are-made.zh-Hans.md](docs/how-the-stickers-are-made.zh-Hans.md)。

## 关于参考照片

参考照片不属于本仓库。每张贴纸的数据记录里都写明其照片板来自哪条观察、摄影师是谁、照片是什么授权。若你是摄影师，认为某张贴纸对你的照片使用方式不当，请提 takedown issue——该贴纸会在 7 天内用其他参考重生成或删除。

## 直接使用

原始文件可直接加载：

```
https://raw.githubusercontent.com/adsorgcn/fish-sticker/main/stickers/Perciformes/Osphronemidae/Betta_splendens.webp
```

```python
import json
species = json.load(open("data/species.json"))["species"]
by_name = {s["scientificName"]: s for s in species}
print(by_name["Betta splendens"]["names"]["zh-Hans"], by_name["Betta splendens"]["sticker"]["file"])
```

试点阶段仓库约 6 MB。只取数据和少量贴纸：

```bash
git clone --filter=blob:none --sparse https://github.com/adsorgcn/fish-sticker
cd fish-sticker && git sparse-checkout set data stickers/Perciformes
```

## 谁在用

- [fishalbum.com](https://fishalbum.com)——配套图鉴站，建在本库之上。
- 在你的 App、网站、书或视频里用了这些贴纸？提个 issue，我们会把你列在这里——下方致谢的鸟类库，它的「谁在用」名单就是一个开放贴纸库长成的样子。

## 致谢

结构、授权模式与开放分发方式对标花叔（[alchaincyf](https://github.com/alchaincyf)）的 [huashu-bird-sticker](https://github.com/alchaincyf/huashu-bird-sticker)——本项目是它的鱼类对应版，在此致谢，未复制其任何内容。分类：Catalogue of Life / GBIF（CC BY 4.0），与 Eschmeyer's Catalog of Fishes（加州科学院）交叉核对；海水 ID：WoRMS（CC BY 4.0）。参考照片：iNaturalist 观察者，逐张在数据中署名。饲养数据：本项目原创撰写。
