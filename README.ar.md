# ملصقات أسماك لأنواع أسماك الزينة في العالم

<img src="previews/header.webp" alt="fish-sticker: المجموعة التجريبية — البيتا، والغوبي، والتيترا النيون، وسمكة الملاك، والسمكة الذهبية، وسمكة الزيبرا، والرام، والكوريدوراس، وسمكة المهرج" width="100%">

**مكتبة adsorgcn المفتوحة لملصقات أسماك الزينة في العالم: أسماك زينة مرتبة وفق التصنيف العالمي الموحد (Catalogue of Life)، ملصق واحد بإطار أبيض لكل نوع، مع أسماء الأسماك بلغات متعددة وبيانات التوزيع والسلوك والتربية. [الوصف بالصينية →](README.zh-Hans.md)**

[English](README.md) · [简体中文](README.zh-Hans.md) · [繁體中文](README.zh-Hant.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [Español](README.es.md) · [Français](README.fr.md) · [Deutsch](README.de.md) · [Português](README.pt.md) · [Русский](README.ru.md) · **العربية**

<a href="https://fishalbum.com/?utm_source=github&utm_medium=readme&utm_campaign=fish-sticker"><img src="previews/fishalbum.webp" alt="Fish Album: every ornamental fish, one sticker each. fishalbum.com" width="100%"></a>

**شاهد المكتبة كاملة قيد الاستخدام في [fishalbum.com](https://fishalbum.com/?utm_source=github&utm_medium=readme&utm_campaign=fish-sticker).** ‏Fish Album هو دليل أسماك مجاني مبني على هذه الملصقات: ابحث عن أي نوع بالاسم، واعرف ما يحتاجه من حوض وماء ورفقاء في الحوض، وتحقق من بيانات تربيته قبل أن تشتريه.

**جديد كل يوم: [Today in Fish](https://fishalbum.com/daily/?utm_source=github&utm_medium=readme&utm_campaign=today-in-fish).** قصة قصيرة واحدة عن الأسماك كل يوم، مبنية على هذه الملصقات: أزواج الأنواع المتشابهة وكيف تفرق بينها، والسمكة وراء الاسم، وما يحتاجه النوع فعليًا في حوض منزلي.

بواسطة [adsorgcn](https://github.com/adsorgcn). تُبنى هذه المكتبة نوعًا تلو الآخر، باتباع [Catalogue of Life](https://www.catalogueoflife.org/) (عبر GBIF Backbone)، مع التحقق من كل اسم سمكة مقابل [Eschmeyer's Catalog of Fishes](https://researcharchive.calacademy.org/research/ichthyology/catalog/fishcatmain.asp)، المرجع المعتمد لأسماء الأسماك — وهو الدور نفسه الذي تؤديه AviList للطيور. تغطي المجموعة التجريبية 12 نوعًا من أكثر أنواع أسماك الأحواض اقتناءً، موزعة على 6 رتب و9 فصائل، من المياه العذبة والبحرية. لكل نوع في البيانات بيانات منظمة: التصنيف، والأسماء، ومعرفات قواعد البيانات المتقاطعة، والموطن الأصلي، وبيانات تربية يمكن لهاوي الأسماك استخدامها؛ ولكل نوع مكتمل ملصق.

> **إصدار تجريبي (v0.2.0).** توجد 12 نوعًا في البيانات؛ وصُنع 9 ملصقات (8 تمت مراجعتها `final`، و1 `draft`). الأعداد في هذا الملف README هي الأعداد الحقيقية الموجودة اليوم في [`data/`](data/) وتزداد مع كل دفعة. البنية والترخيص وخط الإنتاج نهائية — وحده التغطية ما زالت في بدايتها.

![9 stickers from 6 fish orders](previews/hero.webp)

**مولّدة بالذكاء الاصطناعي، وكل ملف يصرّح بذلك.** يحمل كل ملف ملصق بيانات وصفية XMP/IPTC تنص على أنه رسم توضيحي مولّد بالذكاء الاصطناعي وليس صورة فوتوغرافية (IPTC Digital Source Type `trainedAlgorithmicMedia`)، وأنه رُوجع مقابل صور مرجعية بواسطة مراجع ذكاء اصطناعي وقد يحتوي على أخطاء، إضافة إلى الترخيص ورابط يعود إلى هذا المستودع.

**الترخيص باختصار:** الملصقات مرخصة بموجب [CC BY 4.0](LICENSE.md): استخدمها لأي غرض، بما في ذلك العمل التجاري والتحرير وإعادة التوزيع، ما دمت تنسب fish-sticker مع رابط إلى هذا المستودع. البيانات بترخيص MIT، والأجزاء العائدة لأطراف ثالثة مدرجة في [NOTICE](NOTICE.md).

## استخدم ملصقًا في سطر واحد

يُقدَّم كل ملصق عبر شبكة jsDelivr CDN (مع تفعيل CORS)، بحيث يمكنك وضعه مباشرة في صفحة:

```html
<img src="https://cdn.jsdelivr.net/gh/adsorgcn/fish-sticker@main/stickers/Perciformes/Osphronemidae/Betta_splendens.webp" alt="Siamese fighting fish" width="240">
```

للبحث عن سمكة بالاسم، حمّل [`data/stickers.json`](data/stickers.json) (الاسم العلمي والإنجليزي والصيني، ومسار الملف وصفحة النوع على fishalbum.com لكل نوع). الأسماء بكل اللغات المتاحة موجودة في [`data/names.csv`](data/names.csv).

```js
const idx = await (await fetch("https://cdn.jsdelivr.net/gh/adsorgcn/fish-sticker@main/data/stickers.json")).json();
const s = idx.stickers.find(x => x.en === "Neon tetra");
const url = idx.cdn + s.file;  // the sticker URL
```

## سمكة اليوم

سمكة جديدة على ملفك في GitHub أو مدونتك أو صفحة Notion كل يوم. الصق هذا السطر في أي ملف Markdown:

```markdown
[![Fish of the day](https://fishalbum.com/today.svg)](https://fishalbum.com/today/)
```

(يبدأ عمل نقطة النهاية `today.svg` مع موقع fishalbum.com؛ والاختيار اليومي يتناوب بالفعل بين الملصقات المكتملة.)

## المعرض

### البلطيات (السيكليدات) · *Cichlidae* — 2 نوع

<img src="previews/families/cichlidae.webp" alt="ملصقات البلطيات" width="100%">

### الشبوطيات والأسماك الصغيرة · *Cyprinidae* — 2 نوع

<img src="previews/families/cyprinidae.webp" alt="ملصقات الشبوطيات" width="100%">

### الغورامي · *Osphronemidae* — 1 نوع

<img src="previews/families/osphronemidae.webp" alt="ملصقات الغورامي" width="100%">

### الأسماك الولودة · *Poeciliidae* — 1 نوع

<img src="previews/families/poeciliidae.webp" alt="ملصقات الأسماك الولودة" width="100%">

### الكراسين · *Characidae* — 1 نوع

<img src="previews/families/characidae.webp" alt="ملصقات الكراسين" width="100%">

### السلور المدرع · *Callichthyidae* — 1 نوع

<img src="previews/families/callichthyidae.webp" alt="ملصقات السلور المدرع" width="100%">

### أسماك الآنسة · *Pomacentridae* — 1 نوع

<img src="previews/families/pomacentridae.webp" alt="ملصقات أسماك الآنسة" width="100%">

### واحد من كل رتبة

<img src="previews/orders.webp" alt="ملصق واحد من كل رتبة من الرتب الست" width="100%">

## ما في الداخل

| | |
|---|---|
| `stickers/<Order>/<Family>/<Genus_species>.webp` | ملصق شفاف واحد لكل نوع بإطار أبيض، نحو 1,000 px في الجانب الأطول |
| `data/species.json` | سجل واحد لكل نوع، مجموعة البيانات الكاملة: التصنيف، والأسماء، والمعرفات، والمدى، والسمات، وبيانات التربية، وحالة الحفظ، والملصق ومصدره. مرجع الحقول: [data/README.md](data/README.md) |
| `data/species.csv` | البيانات نفسها، مسطّحة لجداول البيانات |
| `data/names.csv` | الأسماء بكل لغة تتضمنها مجموعة البيانات (الإنجليزية والصينية المبسطة والتقليدية حتى الآن — وتزداد مجموعة الأعمدة مع البيانات) |
| `data/languages.json` | رموز اللغات المستخدمة في بيانات الأسماء |
| `data/care-guide.zh-Hans.json` | ملاحظات دليل التربية بالصينية (المظهر، والتربية، ورفقاء الحوض، ونقاط الانتباه) لكل نوع في مجموعة البيانات، CC BY-SA 4.0 |

يبدو السجل على هذا النحو (مع اختصار الأسماء):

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

## التغطية

- **12 نوعًا** في البيانات: 8 من المياه العذبة، و4 بحرية؛ 6 رتب، 9 فصائل.
- **9 ملصقات مصنوعة**: 8 `final` (اجتازت المراجعة)، و1 `draft` (البيتا — وُلّد قبل وجود خطوة لوحة المرجع، ويبقى مسودة حتى يُعاد صنعه بالصور الفوتوغرافية).
- **3 أنواع في الانتظار**: blue tang، وblue-green chromis، وmandarinfish.
- الأسماء بـ**3 لغات** حتى الآن؛ وجدول الأسماء مصمم لينمو تمامًا كما نما جدول مكتبة الطيور.

## كيف صُنعت الملصقات، وما مدى جودتها

يُولّد كل ملصق من لوحة صور مرجعية للنوع الحقيقي (مشاهدات iNaturalist بترخيص CC)، في وضعية جانبية قياسية على شاشة خضراء، ثم يُقصّ ويُعطى إطاره الأبيض، ويقيّمه مراجع ذكاء اصطناعي ثانٍ مقابل الصور في خمس نقاط: التحديد (يجب أن يكون مثاليًا)، والنمط، واللون، والشكل، والإتقان. الملصقات الثمانية المكتملة تسجل 90–100 من 100، بمتوسط 96 — والمراجع ذكاء اصطناعي لا عالم أسماك، لذا تعني الدرجات «تم التحقق» لا «معتمد». حتى الآن رُفض توليد واحد من كل تسعة رفضًا كاملًا (سمكة ذهبية رُسمت بشكل جسم خاطئ) وأُعيد صنعه. الطريقة الكاملة والمطالبات الفعلية وما تعلمناه موجودة في [docs/how-the-stickers-are-made.md](docs/how-the-stickers-are-made.md).

## عن الصور المرجعية

الصور المرجعية ليست جزءًا من هذا المستودع. يذكر سجل بيانات كل ملصق المشاهدة التي جاءت منها لوحته، والمصور، وترخيص الصورة. إذا كنت مصورًا وتعتقد أن ملصقًا مشتق من صورتك بطريقة تعترض عليها، فافتح طلب إزالة (issue) — وسيُعاد توليد الملصق من مراجع أخرى أو يُزال خلال 7 أيام.

## استخدمها

يمكن تحميل الملفات الخام مباشرة:

```
https://raw.githubusercontent.com/adsorgcn/fish-sticker/main/stickers/Perciformes/Osphronemidae/Betta_splendens.webp
```

```python
import json
species = json.load(open("data/species.json"))["species"]
by_name = {s["scientificName"]: s for s in species}
print(by_name["Betta splendens"]["names"]["zh-Hans"], by_name["Betta splendens"]["sticker"]["file"])
```

يبلغ حجم المستودع نحو 6 MB في هذه المرحلة التجريبية. لجلب البيانات وبضعة ملصقات فقط:

```bash
git clone --filter=blob:none --sparse https://github.com/adsorgcn/fish-sticker
cd fish-sticker && git sparse-checkout set data stickers/Perciformes
```

## يستخدمها

- [fishalbum.com](https://fishalbum.com) — الدليل المرافق، المبني على هذه المكتبة.
- تستخدم هذه الملصقات في تطبيقك أو موقعك أو كتابك أو فيديوك؟ افتح طلبًا (issue) وسندرجك هنا — مع الشكر لمكتبة الطيور أدناه، التي تُظهر قائمتها «يستخدمها» ما تصبح عليه مكتبة ملصقات مفتوحة حين تنمو.

## الشكر والتقدير

تتبع البنية ونموذج الترخيص ونهج التوزيع المفتوح [huashu-bird-sticker](https://github.com/alchaincyf/huashu-bird-sticker) بواسطة [Huashu (花叔)](https://github.com/alchaincyf) — مكتبة الطيور التي يُعد هذا المشروع نظيرها في الأسماك، وقد بُني بالشكر ودون نسخ أي محتوى. التصنيف: Catalogue of Life / GBIF (CC BY 4.0)، مع التحقق مقابل Eschmeyer's Catalog of Fishes (California Academy of Sciences)؛ المعرفات البحرية: WoRMS (CC BY 4.0). الصور المرجعية: مراقبو iNaturalist، منسوبون لكل ملصق في البيانات. بيانات التربية: كُتبت لهذا المشروع.
