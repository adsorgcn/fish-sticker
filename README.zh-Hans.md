# fish-sticker（观赏鱼贴纸库）

**全球观赏鱼开放贴纸库——为每一种水族鱼类提供一张 AI 生成贴纸，并附结构化饲养数据。**

**当前状态：v0.1.0，项目骨架与试点批次。** 制作管线、数据字段与授权结构已经就位；首批 12 个试点物种已写入数据文件，贴纸从这批开始生产。下文所有数量都是 `data/` 里的真实计数，不是把目标写成成果。

**English**：[README.md](README.md) · **网站**：[fishalbum.com](https://fishalbum.com)

---

## 一行代码用贴纸

```html
<img src="https://cdn.jsdelivr.net/gh/adsorgcn/fish-sticker@main/stickers/Perciformes/Osphronemidae/Betta_splendens.webp" alt="Betta splendens">
```

每张贴纸都是透明底 WebP（长边约 1000px），带白色描边（ die-cut 效果），经 jsDelivr CDN 免费分发（开启 CORS）。路径按分类学组织：

```
stickers/<目>/<科>/<属>_<种>.webp
```

## 仓库内容

| 路径 | 内容 |
|---|---|
| `stickers/` | 贴纸本体，一种一张，按目、科分目录 |
| `data/species.json` | 全量结构化数据：分类、名称、原产地与饲养数据（缸体大小、水温、pH、性情、食性、难度） |
| `data/stickers.json` | 贴纸轻量索引（id、路径、状态、授权） |
| `data/names.csv` | 多语种俗名（目前英文与简体中文，字段结构可扩展） |
| `docs/` | [贴纸是怎么做出来的](docs/how-the-stickers-are-made.md) · [数据来源与授权](docs/data-sources-and-licensing.md) |

## 覆盖进度

- 数据文件已有 **12 个试点物种**（淡水与海水），选的都是水族贸易里最常见的鱼：斗鱼、孔雀鱼、霓虹灯鱼、神仙鱼、金鱼、小丑鱼、蓝吊等。
- 贴纸按这份名单逐种生产；每张贴纸的真实状态（`pending` / `draft` / `final`）见 `data/stickers.json`。

长期目标与启发本项目的鸟类贴纸库同构：为水族贸易中的每一种观赏鱼做一张开放贴纸，并配上鱼友真正能用的数据。

## 为什么不止给名字，还给饲养数据

鸟贴纸给个名字就够了；鱼贴纸要回答买鱼之前真正会问的问题：能长多大？要多大的缸？什么水温、什么 pH？会不会打架？因此每个物种记录都带本项目原创撰写的饲养字段，字段说明见 `data/README.md`。

## 贴纸怎么做

每张贴纸以真实物种的参考照片为依据由 AI 生成，按物种鉴别特征（鳍形、花纹、斑纹）核对，抠图后加统一白边，审核通过才标 `final`。完整方法——参考照片政策、标准姿势、审核量表、报错方式——见 [docs/how-the-stickers-are-made.md](docs/how-the-stickers-are-made.md)。

这些贴纸是插图，不是图鉴图版。如果某张贴纸把你的鱼画错了，请提 [贴纸纠错 issue](../../issues)——这个库靠纠错变准。

## 授权

- **贴纸：CC BY 4.0。** 可商用、可用于 App、视频等任何场景，注明出处链回本仓库即可。全文：[LICENSES/CC-BY-4.0.txt](LICENSES/CC-BY-4.0.txt)。
- **数据：MIT**，但来自 CC BY 来源的字段仍为 CC BY 4.0。各来源条款与署名见 [NOTICE.md](NOTICE.md)。
- 每张贴纸文件内嵌 XMP/IPTC 声明，标注为 AI 生成。

## 数据来源（简述）

分类骨架锚定 GBIF Backbone / Catalogue of Life（CC BY 4.0），并与鱼类学名的权威 Eschmeyer's Catalog of Fishes 交叉核对；海水物种另附 WoRMS AphiaID（CC BY）。饲养数据为本项目原创撰写。FishBase 仅作外链参考——其 CC BY-NC 授权与本项目的再分发不兼容，本仓库不转载 FishBase 数据。详情见 [docs/data-sources-and-licensing.md](docs/data-sources-and-licensing.md)。

## 致谢与下架

参考照片不存入本仓库；每张贴纸的参考来源记录在数据文件中。若您是摄影师，认为某张贴纸对您的照片使用方式不当，请提 [参考照片下架 issue](../../issues)，我们会在 7 天内更换该贴纸。

本项目受花叔（alchaincyf）的开放鸟类贴纸库 [huashu-bird-sticker](https://github.com/alchaincyf/huashu-bird-sticker) 启发，沿用其开放结构做鱼类版本，并为水族爱好者增加了饲养数据。
