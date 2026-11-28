# 세계 관상어를 위한 물고기 스티커

<img src="previews/header.webp" alt="fish-sticker: the pilot set — betta, guppy, neon tetra, angelfish, goldfish, zebrafish, ram, corydoras, clownfish" width="100%">

**adsorgcn이 공개한 세계 관상어 스티커 라이브러리: 세계 통일 분류(Catalogue of Life)에 따라 정리한 관상어를 종마다 흰 테두리 스티커 한 장으로 만들고, 다국어 물고기 이름과 분포·습성·사육 데이터를 붙였다. [中文說明 →](README.zh-Hans.md)**

[English](README.md) · [简体中文](README.zh-Hans.md) · [繁體中文](README.zh-Hant.md) · [日本語](README.ja.md) · **한국어** · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md) · [العربية](README.ar.md)

<a href="https://fishalbum.com/?utm_source=github&utm_medium=readme&utm_campaign=fish-sticker"><img src="previews/fishalbum.webp" alt="Fish Album: every ornamental fish, one sticker each. fishalbum.com" width="100%"></a>

**라이브러리 전체가 실제로 쓰이는 모습은 [fishalbum.com](https://fishalbum.com/?utm_source=github&utm_medium=readme&utm_campaign=fish-sticker)에서 보세요.** Fish Album은 이 스티커들을 기반으로 만든 무료 물고기 가이드입니다. 이름으로 어떤 종이든 검색하고, 필요한 수조·수질·합사 상대를 확인하며, 구매 전에 사육 데이터를 점검할 수 있습니다.

**매일 새로 올라옵니다: [Today in Fish](https://fishalbum.com/daily/?utm_source=github&utm_medium=readme&utm_campaign=today-in-fish).** 이 스티커들을 기반으로 한 하루 한 편의 짧은 물고기 이야기: 닮은꼴 쌍을 구별하는 법, 이름 뒤에 숨은 물고기, 그 종이 가정 수조에서 실제로 필요로 하는 것.

[adsorgcn](https://github.com/adsorgcn)이 만들었습니다. 이 라이브러리는 [Catalogue of Life](https://www.catalogueoflife.org/)(GBIF Backbone 경유)를 따르고, 모든 물고기 이름을 어류 학명의 권위인 [Eschmeyer's Catalog of Fishes](https://researcharchive.calacademy.org/research/ichthyology/catalog/fishcatmain.asp)와 대조하면서 종 단위로 구축되고 있습니다. 조류에서 AviList가 맡는 바로 그 역할입니다. 파일럿 세트는 담수와 해수를 아울러 가장 많이 길러지는 수조 어종 12종(6목 9과)을 다룹니다. 데이터의 모든 종에는 분류, 이름, 데이터베이스 간 ID, 원산지, 그리고 아쿠아리스트가 쓸 수 있는 사육 데이터라는 구조화된 데이터가 있고, 완성된 종마다 스티커가 있습니다.

> **파일럿 릴리스(v0.2.0).** 데이터에는 12종이 들어 있고, 스티커는 9장이 만들어졌습니다(검토를 통과한 `final` 8장, `draft` 1장). 이 README의 숫자는 오늘 [`data/`](data/)에 있는 실제 숫자이며 배치마다 늘어납니다. 구조, 라이선스, 파이프라인은 확정됐고, 어린 것은 커버리지뿐입니다.

![9 stickers from 6 fish orders](previews/hero.webp)

**AI로 생성됐으며, 모든 파일에 그 사실이 명시돼 있습니다.** 각 스티커 파일에는 XMP/IPTC 메타데이터가 들어 있어, 사진이 아닌 AI 생성 일러스트라는 점(IPTC Digital Source Type `trainedAlgorithmicMedia`), AI 검토자가 참조 사진과 대조해 검토했으며 오류가 있을 수 있다는 점, 라이선스, 그리고 이 저장소로 돌아오는 링크를 밝힙니다.

**라이선스 요약:** 스티커는 [CC BY 4.0](LICENSE.md)으로 라이선스됩니다. fish-sticker를 출처로 밝히고 이 저장소로 링크하는 한, 상업적 사용, 편집, 재배포를 포함해 어떤 용도로든 쓸 수 있습니다. 데이터는 MIT이며, 제3자 부분은 [NOTICE](NOTICE.md)에 나열돼 있습니다.

## 한 줄로 스티커 쓰기

모든 스티커는 jsDelivr CDN(CORS 활성화)으로 제공되므로 페이지에 바로 넣을 수 있습니다:

```html
<img src="https://cdn.jsdelivr.net/gh/adsorgcn/fish-sticker@main/stickers/Perciformes/Osphronemidae/Betta_splendens.webp" alt="Siamese fighting fish" width="240">
```

이름으로 물고기를 찾으려면 [`data/stickers.json`](data/stickers.json)을 불러오세요(종마다 학명, 영어·중국어 이름, 파일 경로, fishalbum.com의 종 페이지). 사용 가능한 모든 언어의 이름은 [`data/names.csv`](data/names.csv)에 있습니다.

```js
const idx = await (await fetch("https://cdn.jsdelivr.net/gh/adsorgcn/fish-sticker@main/data/stickers.json")).json();
const s = idx.stickers.find(x => x.en === "Neon tetra");
const url = idx.cdn + s.file;  // the sticker URL
```

## 오늘의 물고기

GitHub 프로필, 블로그, Notion 페이지에 매일 새로운 물고기를. 이 줄을 아무 Markdown 파일에 붙여 넣으세요:

```markdown
[![Fish of the day](https://fishalbum.com/today.svg)](https://fishalbum.com/today/)
```

(`today.svg` 엔드포인트는 fishalbum.com 사이트와 함께 공개됩니다. 오늘의 픽은 이미 완성된 스티커들 사이에서 순환하고 있습니다.)

## 갤러리

### 시클리드 · *Cichlidae* — 2종

<img src="previews/families/cichlidae.webp" alt="Cichlid stickers" width="100%">

### 잉어와 미노우 · *Cyprinidae* — 2종

<img src="previews/families/cyprinidae.webp" alt="Cyprinid stickers" width="100%">

### 구라미 · *Osphronemidae* — 1종

<img src="previews/families/osphronemidae.webp" alt="Gourami stickers" width="100%">

### 난태생 송사리 · *Poeciliidae* — 1종

<img src="previews/families/poeciliidae.webp" alt="Livebearer stickers" width="100%">

### 카라신 · *Characidae* — 1종

<img src="previews/families/characidae.webp" alt="Characin stickers" width="100%">

### 갑옷메기 · *Callichthyidae* — 1종

<img src="previews/families/callichthyidae.webp" alt="Armored catfish stickers" width="100%">

### 자리돔 · *Pomacentridae* — 1종

<img src="previews/families/pomacentridae.webp" alt="Damselfish stickers" width="100%">

### 목마다 한 장씩

<img src="previews/orders.webp" alt="One sticker from each of the 6 orders" width="100%">

## 안에 무엇이 있나

| | |
|---|---|
| `stickers/<Order>/<Family>/<Genus_species>.webp` | 종마다 한 장, 흰 테두리의 투명 스티커, 긴 변 약 1,000 px |
| `data/species.json` | 종마다 한 레코드, 완전한 데이터셋: 분류, 이름, ID, 분포, 특성, 사육 데이터, 보전 상태, 스티커와 그 출처. 필드 설명: [data/README.md](data/README.md) |
| `data/species.csv` | 같은 내용을 스프레드시트용으로 펼친 것 |
| `data/names.csv` | 데이터셋이 가진 모든 언어의 이름(현재 영어, 간체·번체 중국어 — 열은 데이터와 함께 늘어납니다) |
| `data/languages.json` | 이름 데이터에 쓰이는 언어 코드 |
| `data/care-guide.zh-Hans.json` | 데이터셋의 모든 종에 대한 중국어 사육 가이드 주석(외형, 사육, 합사, 주의점), CC BY-SA 4.0 |

레코드는 이런 모양입니다(이름은 줄임):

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

## 커버리지

- 데이터에 **12종**: 담수 8종, 해수 4종. 6목 9과.
- **스티커 9장 완성**: `final`(검토 통과) 8장, `draft` 1장(베타 — 참조 보드 단계가 생기기 전에 생성돼, 사진으로 다시 만들 때까지 초안으로 유지).
- **3종 대기 중**: 블루탱, 블루그린 크로미스, 만다린피시.
- 이름은 현재 **3개 언어**. 이름 표는 조류 라이브러리가 그랬던 것과 똑같은 방식으로 늘어나도록 만들어졌습니다.

## 스티커를 만든 방법과 완성도

각 스티커는 실제 종의 참조 사진 보드(CC 라이선스의 iNaturalist 관찰 기록)에서 표준 측면 자세로 그린 스크린 배경에 생성한 뒤, 누끼를 따고 흰 테두리를 입혀, 두 번째 AI 검토자가 사진과 대조해 다섯 항목으로 채점합니다: 동정(만점 필수), 무늬, 색상, 체형, 완성도. 완성된 8장은 100점 만점에 90–100점, 평균 96점입니다. 그리고 검토자는 어류학자가 아닌 AI이므로, 이 점수는 "인증됨"이 아니라 "점검됨"을 뜻합니다. 지금까지 생성 9회 중 1회는 전면 기각됐고(금붕어가 잘못된 체형으로 그려짐) 다시 만들었습니다. 전체 방법, 실제 사용한 프롬프트, 배운 점은 [docs/how-the-stickers-are-made.md](docs/how-the-stickers-are-made.md)에 있습니다.

## 참조 사진에 대해

참조 사진은 이 저장소의 일부가 아닙니다. 각 스티커의 데이터 레코드에는 그 보드가 나온 관찰 기록, 사진작가, 사진의 라이선스가 적혀 있습니다. 사진작가 본인인데 자신의 사진에서 파생된 스티커에 이의가 있다면 삭제 요청 issue를 열어 주세요. 스티커는 다른 참조로 다시 생성되거나 7일 이내에 삭제됩니다.

## 사용법

원본 파일을 직접 불러올 수 있습니다:

```
https://raw.githubusercontent.com/adsorgcn/fish-sticker/main/stickers/Perciformes/Osphronemidae/Betta_splendens.webp
```

```python
import json
species = json.load(open("data/species.json"))["species"]
by_name = {s["scientificName"]: s for s in species}
print(by_name["Betta splendens"]["names"]["zh-Hans"], by_name["Betta splendens"]["sticker"]["file"])
```

이 파일럿의 저장소는 약 6 MB입니다. 데이터와 스티커 몇 장만 가져오려면:

```bash
git clone --filter=blob:none --sparse https://github.com/adsorgcn/fish-sticker
cd fish-sticker && git sparse-checkout set data stickers/Perciformes
```

## 사용처

- [fishalbum.com](https://fishalbum.com) — 이 라이브러리를 기반으로 만든 동반 가이드.
- 당신의 앱, 사이트, 책, 영상에서 이 스티커들을 쓰고 있나요? issue를 열어 주시면 여기에 올려 드립니다. 아래 조류 라이브러리에 감사를 전하며 — 그 "사용처" 목록이야말로 열린 스티커 라이브러리가 자라나는 모습입니다.

## 크레딧

구조, 라이선스 모델, 열린 배포 방식은 [Huashu(花叔)](https://github.com/alchaincyf)의 [huashu-bird-sticker](https://github.com/alchaincyf/huashu-bird-sticker)를 따릅니다. 본 프로젝트는 그 물고기 버전으로, 감사와 함께, 내용을 복사하지 않고 만들었습니다. 분류: Catalogue of Life / GBIF(CC BY 4.0), Eschmeyer's Catalog of Fishes(California Academy of Sciences)와 대조. 해수 ID: WoRMS(CC BY 4.0). 참조 사진: iNaturalist 관찰자 여러분, 데이터에 스티커별로 표기. 사육 데이터: 본 프로젝트를 위해 작성.
