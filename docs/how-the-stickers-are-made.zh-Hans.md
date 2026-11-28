# 贴纸是怎么做出来的

一个物种一张贴纸，走固定流程，让 12 张——或者 12,000 张——看起来是同一套。贴纸是 AI 生成的插图；每张文件的授权与署名方式一致，数据里记录每张贴纸的来源。

## 流程

1. **数据先行。** 只有先在 `data/species.json` 里有了记录的物种才做贴纸——分类、名称、饲养字段和 ID 都先写好、先标出处，再动图。
2. **参考照片板。** 从 iNaturalist 的 CC 授权观察照片里找真实物种的照片，尽量多个摄影师，让模型学的是物种而不是某一个人的构图。水族繁殖种在 iNaturalist 上很少达到 research grade，所以搜索不按等级过滤。照片不存进本仓库，出处记在记录的 `sticker.reference` 里。
3. **生成。** 一条鱼、侧面、全身、标准姿势，纯绿幕背景，本套统一的扁平贴纸风。提示词里明确写出鉴别特征（见下方示例）。
4. **抠图与描边。** 脚本（`scripts/make_sticker.py`）抠掉绿色、去绿边、裁切、加统一的白色 die-cut 描边，导出长边约 1,000 px 的 WebP。
5. **审核。** 第二位审核者（AI，记录在数据中）对照参考照片板按五项打分，每项 0–4：辨识度（必须 4 分）、花纹、颜色、鳍形与体型、贴纸工艺（其余各项 ≥ 3）。分数存为 `reviewScore`（0–100）；不达标就重生成，不修补。
6. **发布。** 文件落到 `stickers/<目>/<科>/<属>_<种>.webp`，更新索引，变更记入 changelog。

## 提示词示例

孔雀鱼贴纸是附上参考照片、用下面这段文字生成的：

> Using the reference photos of the real fish: a single male guppy (Poecilia reticulata), small slender fish with a large flowing fan-shaped tail fin covered in orange, yellow and black spots, side profile facing left, full body visible, flat vector sticker illustration style with bold clean shapes and smooth gradients, the fish centered and filling most of the frame, on a completely solid pure green background (#00FF00), no water, no plants, no other fish, no text

每张的提示词都是同一结构：先物种与鉴别特征，再标准姿势与画风，最后绿幕与排除项。

## 几点经验

- **把失败形态写进提示词。** 第一版金鱼画成了圆滚滚的 fancy 金鱼；加上「长身、鱼雷形，不要圆身、不要 fancy 金鱼」就对了。重生成很便宜，错贴纸进库很贵。
- **绿幕胜过要求透明。** 图像模型输出不了真透明。纯绿背景抠得干净——前提是物种本身不带绿。带绿的物种（试点里的青魔就是）得换品红幕，脚本的抠图色是留好的参数。
- **半透明的鳍是最难啃的边。** 鼠鱼和斗鱼的鳍在绿幕上半透明，去绿边步骤会保住它们；抠得太狠就会吃掉。
- **参考照片的等级过滤会误导。** 人工繁殖的观赏鱼在 iNaturalist 上几乎没有 research grade 观察。按等级过滤，恰好把本库要覆盖的物种全部滤成零。

## 局限

- 审核者是 AI 助手，不是鱼类学家。分数的含义是「按既定量表对照参考照片检查过」，不是「专家鉴定」。靠 issue 纠错，这个库才会越来越准。
- 没有可用参考照片的物种只能凭文字描述生成，数据里标 `reference.type: "none"`，出错概率更高。
- 这些是插图，不是图鉴图版：风格化、统一姿势、画的是每种鱼常见的水族形态。野生型与稀有 morph 暂不单独出贴纸。
