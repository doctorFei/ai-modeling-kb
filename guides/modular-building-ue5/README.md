# 游戏模块化建筑制作：中文线过程手册

本文面向要把课程方法真正做出来的人（包括 Codex 或其他 agent）。读完后，应能按主线（3ds Max + Unreal Engine 5）和 Blender Bonus 线重建一套写实模块化建筑：建模、命名、网格、材质、假内饰和关卡美术。

来源是 Bilibili 课程《游戏模块化建筑制作：从资产建模到 UE5 场景搭建》（UP：TechViz阿政，BV：[BV12is864ETD](https://www.bilibili.com/video/BV12is864ETD/)）的**中文配音线**。合集共 50 集：英文 01–21 与 Bonus 1–4，中文内容相同，自 P26 起。中文正片为 P26–P46（第 01–21 集），中文 Bonus 为 P47–P50。中文 Bonus 4 是中文 Bonus 的最后一集。

这是个人归纳，不是逐字稿，也不能代替看课。步骤、名称、尺寸和软件版本，只采用已逐集核对的中文黄字，或画面上能读清的软件界面。未锁定的变换值、修改器数值和网格名，实施时**不得补写或猜测**。

**读法约定：**

- 「」内是已核对的中文黄字原文，包括少见拼写和口误，不擅自改正。例如第 15 集「金牛座」、Bonus 1「大家好 我是 Grzegorzyn」、Bonus 4「mm00225_door okay?」。
- 等宽代码（如 `MM00252-G-PlainWall_01`）是画面上已核对的界面名称、路径或面板字段。
- 未加这两种标记的句子，是整理者的归纳。
- 中英字幕冲突时，以中文黄字为准。口头尺寸与面板可见值不一致时，两者分开写，不以口头数覆盖面板。
- 文中示意图均为整理者原绘，不是课程截图，也不含其他作者的界面水印。

---

## 实施约定（先读再动手）

### 这套方法在解决什么

把一栋写实的现代办公／商业建筑，拆成可在游戏引擎里重复拼接的模块套件，再从块面做到最终网格、材质、假内饰和关卡陈设。参考来自英国曼彻斯特一带（画面可见 MediaCityUK / BBC，以及 University of Salford、PREZZO 等招牌）。目标引擎是 Unreal Engine 5；未核到具体的 UE 小版本号，实施时不要写成 5.1、5.3 或 5.4。

不是「先在 DCC 里建完整栋再一次性导入」，而是：参考分色 → 按 1 米网格做块面并随时进 UE 验收 → 块面认可后再做最终资产和 UV → 用少量主材质加假内饰着色器覆盖立面 → 最后做关卡美术、抛光和出片。

### 两条轨道，不要混用

| 轨道 | 范围 | 软件与版本 | 工程前缀 | 家族写法 |
| --- | --- | --- | --- | --- |
| 主线 | 第 01–21 集（P26–P46） | 建模以 **3ds Max 2025** 为主，引擎为 **Unreal Engine 5**；第 14 集用 Substance Painter，第 15–16 集用 Photoshop（第 15 集还经过 Gemini） | `MM00252-` | `G-` 底层，`F-` 一楼／标准层，`T-` 装饰条（连字符） |
| Bonus 线 | Bonus 1–4（P47–P50） | **全程 Blender**，没有切到 Max／UE／Photoshop／Painter。Bonus 1 为 **3.5.1**；Bonus 2–4 为 **5.0.1**，Bonus 2 开场 `Part 6.blend`、后段改 `Part 7.blend`，Bonus 3–4 继续 `Part 7.blend` | `MM00225`（两封都是 M，不是 NM00225，也没有 `MM.000xx`） | `G_` 底层，`F_` 一楼（下划线，**不是** `GF_`） |

Bonus 线是应学员要求、用另一套前缀在 Blender 里重做窗、转角、一楼件和饰条。它不能替代主线的 UE 关卡篇。Bonus 4 最后一句是「接下来我们要进入 Unreal 完成建筑的细化」，该细化步骤**不在**中文 Bonus 四集之内，不要假装已经做完。

主线会在 Max 与 UE 之间多次往返。不要只凭分集英文标题写成「全程 Max」或「全程 UE」。黄字里提到 Unreal、Blender、Maya，只是对白，除非同帧 UI 真的换了。例如第 08、13 集黄字「我们现在进入虚幻引擎」出现时，该帧仍可能停在 Max 的导出对话框。

### 必须遵守的硬规则

1. **墙件拼写是 `PlainWall`（Plain，不是 Plane）。** 不要写成 PlaneWall，也不要发明 `MM00252-0-Corner_01`。
2. **主线饰条的连字符和下划线要照抄：** `T-Trim_Straight_4m`（`Straight` 前是下划线），`T-Trim-Corner_01` / `T-Trim-Corner_01_Inv`（`Corner` 前是连字符）。
3. **尺寸以 1 米为单位。** 黄字：「尺寸总是以一米为单位」。英文字幕有 snapping to 100（第 01 集工具栏上未清晰读出 100，以字幕为准）。
4. **进出建筑的墙厚至少约 25 厘米**，以免光线溢出。第 05 集 Create Box 的 Height 已核到 `25.0`（当时 Width／Depth 仍是 `100.0`）。
5. **不要用几何中心作对齐点。** 用 `Affect Pivot Only` 把 Pivot 移到底部边角。倒置裁角还要把枢轴对到原点。
6. **普通角和倒置角要做成两件，不能只靠翻转。** 资产用 `_Inv` 后缀，例如 `G-Corner_01_Inv`、`T-Trim-Corner_01_Inv`。
7. **不要做成巨大实心网格。** 优先标准可复用件；过于特殊、难以复用的结构可以先简化或剔除。
8. **导出 FBX 时不要带上比例参考。** 黄字：「请确保不导出比例参考」。导出选项里可见 Embed Media，黄字：「通常默认设置就完全没问题」。
9. **Nanite 不支持透明。** 黄字：「因为 Nanite 不支持透明效果」。如需玻璃，把静态网格与透明材质分开，再在蓝图里合并（见第 08 集）。
10. **假内饰是窗后图集／着色器，不是完整室内建模。** 角落「通常 对于角落部分 我实际上不会显示内部」。透明度黄字是「零点零」，不要改写成「零点零五」。

### 实施时不得发明或改写

- 不得发明未在本文中锁定的名称、数字、时长、软件版本、修改器值和 Transform 值。
- 黄字与面板冲突时两者都记，不以黄字代替面板。例如第 07 集黄字「调整为 0.950706」，同帧 Scale Z 为 **0.925848**；第 13 集口头「400x25x400 的立方体」，同帧变换栏是 **X 110,175cm / Y 301,627cm / Z 0,00cm**，Grid = **100,0cm**（不要写成草稿曾误录的 10,175cm）。
- 不要把口头「四百左右」写成已经输入的 400；不要把某实例 Location 里的 300.0 当成深度证明。
- 不要把第 04 集「海妖」解释成 Nanite 或其他引擎术语。
- 不要把第 15 集「金牛座」写成打开了名叫金牛座的软件；地址栏是 `gemini.google.com`。
- 不要把第 09 集黄字「Naiad」改成 Nanite；不要把第 08 集黄字「Bluemap」自动改成 Blueprint；不要把黄字 `mm00252-g_window_01` 自动改成 `MM00252-G-Window_01`（两者拼写都保留）。
- Ctrl+I 在黄字里有时被说成「删除其他一切」或「清除平滑组」，而常见 3ds Max 快捷键里 Ctrl+I 是反选。只照录黄字，不要写成已经核到的删除／清组结果。
- 第 20、21 集材质实例是 `MI_` 前缀；第 14–18 集内容浏览器里已核到的若干材质是 `M_`。不要互相改写。
- Bonus 2–4 不要沿用 Bonus 1 的 Blender 3.5.1。Bonus 4 时长是 **23:55**，不是 19:55。

---

## 总体流程

![总体流程示意图](images/01_pipeline_221b.png)

按实施顺序：

1. **参考与规划（第 01 集）**：收宏观和微观参考，用分色把立面拆成可复用模块清单。
2. **底层块面（第 02–05 集）**：在 Max 做平墙、窗、门、转角和倒置角，导出进 UE 拼楼；再在 UE 里定一楼体量，并用 Modeling Mode 补屋顶和简单内部。
3. **标准层与幕墙块面（第 06–07 集）**：用 `F-` 做一楼／标准层窗框和角落件，收束交叉幕墙，用电影机位看效果。
4. **最终资产（第 08–13 集）**：按块面加厚框架、修窗门拐角和顶层窗，UVW 后导出，在 UE 里导入并做必要绑定。
5. **材质（第 14 集）**：一张可平铺平面进 Substance Painter，再回 UE 做世界对齐的主材质。
6. **假内饰着色器（第 15–17 集）**：室内图集与遮罩，做成 `Interior_Master` 和玻璃实例。
7. **关卡美术与收尾（第 18–21 集）**：铺地摆道具、室内布置、抛光、碰撞、摄像机和出片。
8. **并行的 Blender Bonus（Bonus 1–4）**：用 `MM00225` 重做底层窗墙门、转角、一楼件和饰条；结尾只预告再进 Unreal。

![Max 与 UE 的往返](images/05_max_ue_loop_283c.png)

主线的基本工作循环是：在 Max 建模并命名 → 导出 FBX 到 `Building` 一类目录 → 导入 `Content / MM00252 / Assets` → 在关卡里拼装、看漏光和闪烁 → 不够再回 Max。第 04 集对再次导入的说明是：新文件会弹出提示，已经导入过的会再导入，没有改动的则什么也不做。

---

## 工具、版本与工程位置

![软件分工与两条轨道](images/03_software_tracks_3e8a.png)

### 主线软件

| 用途 | 已核对的软件 | 实施时注意 |
| --- | --- | --- |
| 建模 | **3ds Max 2025** | 标题栏多次可见 Autodesk 3ds Max 2025。场景文件名在不同集上分别见过 `MM00252-Building_Final.max`（下划线，第 11、13 集）和 `MM00252-Building Final.max`（空格，第 16 集），按各集画面书写，不合并成一种。常用 Edit Poly、Swift Loop、Connect、Chamfer、Bridge、Symmetry、Normal、FFD_2x2x2、UVW 映射、Pro Boolean；Shift+拖拽边／面做挤出。 |
| 引擎 | **Unreal Engine 5** | 拼 blockout、Modeling Mode（Create Box、PolyGroup Edit）、材质图与实例、关卡美术、抛光、Sequencer。不要补写未锁定的小版本号。 |
| 材质绘制 | **Substance Painter** | 第 14 集。工程保存对话框 File name 为 `Plain_Metal`（`*.spp`）；黄字称「试玩金属」，不要把 Play_Metal 写成 .spp 文件名。导出见过 TARGA。 |
| 分色、图集 | **Photoshop** | 第 01 集用半透明色块划分模块，片尾黑底参考看板也是 Photoshop（不是 PureRef）。第 15–16 集用来拼室内图集和遮罩。 |
| 收参考 | Google Maps／街景、**ScanMatter**（scansmatter.com）、**PureRef** | 第 01 集。第 18 集黄字拼写为「资源都来自 Scansmatter.com」。 |
| 生成室内图 | Chrome／**Gemini**（`gemini.google.com`） | 第 15 集。黄字「我们先切换到这边的金牛座」；网站以地址栏为准。 |
| 出片预览 | **VLC** | 第 21 集在 UE 前面播放已渲染的 `Cam_01.mp4`。不要把该窗写成未读清的 Movie Render Queue。 |

讲师提到同一套思路也适用于 Blender、Maya，但主线演示主体是 3ds Max。第 11 集在 **仍然是 Max 的画面里**用黄字类比：「那么清理变换就是一个好习惯 在 Blender 中重新设置变换」「这在 Blender 中称为应用变换」「而在 Maya 中则称为删除历史记录」。实施时把「清理变换／重置变换」当作最终资产阶段的好习惯，但不要写成已经切到了 Blender 或 Maya。

### 工程与导出路径（已核对部分）

- 参考资料：可见 `Creating Modular Buildings for Games Vol1/SourceFiles/Reference`。
- 导出：对话框历史可见 `…/SourceFiles/Exports/Building`。文件类型 Autodesk (`*.fbx`)。第 03 集文件名接近 `MM00252-Building`（不要把未看清的完整键入名写成结论）。第 04 集导出列表里还有部分 `_low` 文件。
- 纹理保存（第 15–16 集）：`FastTrackTutorials > Tutorial_Files > Creating Modular Buildings for Games Vol1 > SourceFiles > Textures > Interior`。
- UE 内容浏览器常见：`Content / MM00252 / Assets`，以及 Materials、Textures、Blueprints、Scene、TEMP、Asset_Kit、ScansMatter。第 20 集还可见 `ScansMatter_Master`、Engine，以及 Scene 下的 `_GENERATED`。
- 关卡常见 `Building`（Building (Editor)／Building (Persistent)）。关卡实例见过 `L_MM00252`（第 04 集）与 `LL_MM00252`（第 05、20、21 集）。第 21 集大纲还确认有 `LL_MM00252_Props`。

### Bonus 线软件

- **Bonus 1**（55:13）：**Blender 3.5.1**。开场标题栏 `Unsaved - Blender 3.5.1`，工作区 Layout，Object Mode／Edit Mode。开场物体可见 `Cube`、`Cube.001`、`Light`、`Camera`、`ScaleRef`。
- **Bonus 2**（41:22）：**Blender 5.0.1**（以该集更正为准，草稿曾误作 3.5.1）。开场 `Creating our ground floor corner pieces\Final\Part 6.blend`，后段 `Part 7.blend`。视口叠加见过 Top Orthographic、10 Centimeters。
- **Bonus 3**（12:51）、**Bonus 4**（23:55）：继续 **Blender 5.0.1** 的 `Part 7.blend`。标题栏中间一位是闭合的 0，不要写成 5.5.1。

---

## 命名与模块家族

![命名约定示意图](images/02_naming_4bc6.png)

复制后立刻把图层或物体名写成将要导出的名称。`G` 表示底层；黄字：「我通常用 F 表示一楼」。

### 主线已核对名称（`MM00252-`）

底层几何：

- `G-PlainWall_01`、`G-PlainWall_02`
- `G-Window_01`、`G-Window_02`
- `G-Door_01`、`G-Door_02`
- `G-Corner_01`、`G-Corner_02` 及其 `_Inv`（有的列表写作 `_01_Inv` / `_inv`，以该帧标点为准，不要统一改写）

一楼／标准层：

- `F-Window_01` / `_02` / `_03`
- `F-Corner_01` / `_02` / `_03`

装饰条：

- `T-Trim_Straight_4m`
- `T-Trim-Corner_01`、`T-Trim-Corner_01_Inv`

第 17 集 Assets 列表里还读到过不带楼层前缀的 **`MM00252-Door_01`**。不要把它改写成未核到的 `MM00252-F-Door_01`。同集开场缩略图上的玻璃类名称被水印挡住，不得写成 `G-Glass_01` / `G-Glass_02`。

第 20 集在抛光阶段还核到过带类型前缀的资源（不要用它们去改写前集已核名称）：

- 蓝图：`BP_MM00252-G-Corner_01`、`BP_MM00252-G-Corner_01_Inv`、`BP_MM00252-G-Door_01`、`BP_MM00252-G-Door_02`、`BP_MM00252-G-Window_01`
- 静态网格：`SM_MM00252-Door_01`、`SM_MM00252-F-Corner_01` / `_02` / `_03`、`SM_MM00252-G-Corner_02`、`SM_MM00252-G-Corner_01_Inv`、`SM_MM00252-G-PlainWall_01` / `_02`。窗口编号后缀偏软的不写死。不要写入本集未读清的 `SM_MM00252-G-Convex_01`。

### 材质名称怎么演进

实施时按阶段使用当时已核到的名字，不要提前统一成一种前缀。

| 阶段 | 已核对名称 |
| --- | --- |
| 块面（约第 03–07 集） | `Frames`、`Glass_Opaque`、`Glass_SeeThrough`（或 `MI_Glass_SeeThrough` 一类变体，以该帧为准） |
| 最终资产进 UE（第 08 集） | 另见 `Glass_Black`（Constant 的 Value 已核到 `0.0`） |
| 主材质完成（第 14 集收尾栏） | `M_Building_Master`、`M_SnowMarble_Gloss`、`M_Black_Frames`、`M_Black_Trim`（高亮，Material Instance）、`M_Black_Window`、`M_Glass_SeeThrough`、`M_Plain_Metal`、`M_White_Frames`。通看里的 M_WhiteMarble_Gloss、M_Wood_Trim 不成立。贴图见 `Plain_metal_Basecolor`、`Plain_metal_Normal`、`Plain_metal_ORM`、`Plain_metal_Roughness`（下划线、metal 小写） |
| 假内饰（第 15–17 集） | 纹理 `T_Living_Rooms_01`、`T_Living_Rooms_01_Mask`；材质 `Interior_Master`、`Interior_Glass_01`、`Interior_Glass_01_Opaque`。第 16 集同栏还见 `M_Building_Master`、`M_ScansMatter_Glass`（不是 M_SnowMarble_Gloss） |
| 附加关卡（第 18 集 Instances） | 仍是 `M_…` 写法，包括 `M_Plain_Metal`（不是 M_Plus_Metal），以及 `Road_Master`、`Road_Master_Triplanar` |
| 抛光与收尾（第 20–21 集 Instances） | **`MI_` 前缀**：`MI_Black_Frames`、`MI_Black_Trim`、`MI_Black_Window`、`MI_Glass_Seethrough`、`MI_Interior_Glass_01`、`MI_Interior_Glass_01_Opaque`、`MI_Plain_Metal`、`MI_Plaster`（不要误读成 MI_Master） |

### Bonus 线已核对名称（`MM00225`）

- 底层：`MM00225_G_Door_01`、`MM00225_G_Door_01.001`、`MM00225_G_Door_02`、`MM00225_G_Plain_Wall_01` / `_02`、`MM00225_G_Window_01` / `_02`、`MM00225_G_Window_Corner_01` / `_02`、`MM00225_G_Corner_Inv_01` / `_02`。其中 `_Window_02` 与 `G_Window_Corner_*` 在 Bonus 3 开场大纲的 Final 集合下可读到。
- 一楼：`MM00225_F_Window_01` / `_02` / `_03`、`MM00225_F_Window_Corner_01`。Bonus 4 开场选中 **`MM00225_F_Window_03`**
- 比例参考：`ScaleRef`。Bonus 2 还可见 `Stairs`
- Bonus 1 后段曾选中 `Stats.001`，修改器为 **WeightedNormal**（Weighting Mode Face Area，Weight **50**，Threshold **0.01**，勾选 Keep Sharp）。Array Count、Bevel Width 未在面板上读死，不得补写
- Bonus 2 黄字「这将是地窗角 O1」「现在我们有了一个角 O2」「我们将称其为角部倒置 O2」按画面照录（O2 写成拉丁字母 O 加数字 2），不据此发明网格名
- Bonus 4 黄字把门命名为 `mm00225_door okay?`，照录

---

## 网格、厚度、轴心与捕捉

![块面阶段的几条已核对规则](images/04_blockout_rules_e67b.png)

实施时按下面做，并把未锁定的数留空，而不是填一个「看起来合理」的值。

1. **先放比例和朝向。** 第 02 集导入「身高180厘米左右」的人体参考，并放置箭头，标明「哪些区域是朝前的，在 Unreal Engine 里」「我们需要确保所有内容都与相机正确对齐」。
2. **主网格按一米理解。** 第 02 集 Home Grid 字幕：「当前每个 grip 点的大小都是一米见方」。注意：对话框若还停在 Options 页，不能当成 Grid Spacing 已设好。第 02 集归纳里，主网格间距按 100cm 理解，辅助捕捉常见 10／25／50cm——这是该集归纳，不是每一格都已在面板锁死。
3. **墙厚 ≥ 25cm。** 第 02 集：「如果是进出的建筑，至少要设为25厘米」「这样可以避免光线溢出等错误」。第 05 集：「我们要确保厚度是 25 厘米」；Create Box Height 已是 `25.0`。第 05 集口头「十厘米厚」的内隔墙未核到面板，只作口头尺寸。
4. **轴心放在底部边角。** 自动对齐常落在中点，不理想。`Affect Pivot Only` 把 Pivot 移到底部左下或右下角，再配合网格捕捉拼接。
5. **转角约 1 米、镜像要补厚度。** 黄字：「我们只需要做一个弯角，而且角的尺寸通常是 1米左右」。常用 Symmetry，中心放在 1 米网格交叉、约 45 度镜像。镜像后中间底框容易变薄：关掉捕捉手动推回，或转多边形拉顶点。内角不要依赖平滑修改器凑直角，而用网格捕捉沿单轴移顶点。该集归纳建议给直角加约 0.75 的微小 Chamfer，以增加受光；**0.75 未作为已核面板值**。
6. **第 06 集已核的网格对话框：** Grid Spacing **25.0cm**（同帧黄字「75 可能是最好的了」只作口播，不以 75 为面板值）；Major Lines every Nth Grid Line **10**；Perspective View Grid Extent **7**。
7. **捕捉关掉再开，是常见操作。** 第 04 集「关掉自动捕捉」后把薄片贴得很近，远处仍可能闪。第 08 集：「哦 对不起 网格捕捉未开启」。第 09 集：「开启吸附功能 只在 x 轴吸附到顶点」，随后「只需关闭吸附功能 处理顶部框架」。网格捕捉的键盘快捷键未在画面上用按键提示显示，本文不把它写成已核快捷键。

---

## 分阶段实施剧本

以下按实施顺序写「先做什么、怎么做、这一段要核什么」。每条后面的「未锁定」是尚未在画面或黄字中读清的内容，实施时不要自行补上数字或名字。

### 阶段 1：参考、分色与模块规划（第 01 集，P26，26:07）

**目标：** 在动手建墙之前，先收参考、分色，并把立面拆成可复用模块清单。

**步骤：**

1. 收两类参考。宏观：Google Maps／街景里看建筑体量、立面节奏、转角做法。微观：ScanMatter（scansmatter.com）一类扫描资源看材质、接缝和磨损。不要从单一来源取全部参考。
2. 在 Photoshop 用半透明色块给立面分色（墙、窗、门、转角、饰条），让重复单元一目了然。同一色代表同一类可复用件。
3. 把分色结果整理成模块家族清单，再决定哪些必须做、哪些过于特殊可以简化或剔除。这就是后面 `G-` / `F-` / `T-` 的由来。
4. 参考看板可用 PureRef 拼在旁边。片尾那张黑底看板本身是 Photoshop。

**验收：** 已经能指着参考说出：平墙、窗、门、普通角、倒置角、饰条各需要哪些件，而不是准备把整栋楼做成一块网格。

**未锁定：** 具体参考图张数、街景精确地址、色块的 RGB。第 01 集工具栏上未清晰读出 snapping 100 的界面字段。

---

### 阶段 2：底层块面（第 02–05 集，P27–P30）

**目标：** 在 1 米网格上做出底层墙、窗、门、转角，导出进 UE 拼出一栋可走查的块面楼，并在 UE 里定一楼体量、补屋顶和简单内部。不要在这一步做最终倒角和最终材质。

#### 2.1 在 Max 里从平墙做起（第 02 集，26:55）

1. 导入约 180 厘米的人体比例参考，并放置朝向箭头，确保和 Unreal 相机方向一致。
2. 设好 Home Grid（按一米理解），准备好 10／25／50cm 一类辅助捕捉。
3. 做平墙：进出建筑的墙厚至少约 25 厘米。复制后立刻命名为 `G-PlainWall_01` / `_02` 这类名称。
4. 用 `Affect Pivot Only` 把 Pivot 放到墙件底部边角，不要留在几何中心。
5. 先做标准可复用墙、窗、门，再处理转角。转角约 1 米；用 Symmetry 时把中心放在网格交叉、约 45 度镜像；镜像后检查中间底框是否变薄，必要时关掉捕捉手动补厚度。
6. 普通角和即将做的倒置角要分开想，后面会做成 `_Inv` 件。

#### 2.2 继续块面并第一次进 UE（第 03 集，39:02）

1. 继续底层窗、门和转角。门的精确长宽在该集**未核到**，不要按记忆填写。
2. 黄色强调「我们的工作流程至关重要，尤其要及时保存」。
3. 需要时重置变换、清理变换（该集未把 Reset XForm 写成已核菜单点击）。第 03 集可能见到类似 `Origin to Pivot` 的按钮，归纳称口型和按钮对得上，但画面被挡住，不要把它写成已锁定的英文按钮名。
4. 导出 FBX：目录常见 `Building`，「通常默认设置就完全没问题」，「请确保不导出比例参考」。
5. 导入 Unreal：拖到 `Content / MM00252 / Assets`。新文件会弹出提示。
6. 在关卡里按网格拼接，检查墙厚和漏光。块面阶段材质可用 `Frames`、`Glass_Opaque`、`Glass_SeeThrough`。
7. 第 03 集后段有一段时间只能听见操作声、黄字几乎不出现，不要靠猜补步骤。

#### 2.3 倒置角、再导入与漏光检查（第 04 集，42:47）

1. 做倒置裁角资产（`_Inv`）。黄字大意：很多情况下两边都是内角，或一边内角一边外角，所以倒置件要单独做。Pivot 仍放底部边角，并「现在设置枢轴点 以确保正确对齐」「然后 我们将枢轴点对齐到原点」。
2. 再次导出。该集导出列表里还有部分 `_low` 文件。
3. 再导入时：新文件会弹出提示；已经导入过的会再导入；「没有改动的则什么也不做」。
4. 拼装后检查转角漏光或裂缝。黄字：「这稍微有点泄漏」。处理闪烁时，「关掉自动捕捉」把薄片贴近，远处仍可能闪。该集明确：「现在我们不处理这个问题」。
5. 黄字出现「z 战斗」时，该集并未打开名为 Z-Fighting 的面板；按闪烁／深度冲突来理解，不要发明面板名。
6. 关卡实例见过 `L_MM00252`。World Settings 打开过，未看到有效条目。
7. 黄字「海妖」照录，不要解释成 Nanite。

#### 2.4 在 UE 里定一楼、屋顶和内部（第 05 集，28:06；本集几乎全程 Unreal）

1. 用 Modeling Mode 的 Create Box 建体量。已核：Height **`25.0`**（Width／Depth 当时仍是 `100.0`）。黄字「我们要确保厚度是 25 厘米」。
2. 做简单屋顶和内部隔墙。Scale Y 面板已核 **`20.0`**，与黄字「二十」相符。口头「十六米」未核到面板。
3. 内部隔墙口头「十厘米厚」未作为已核面板值。
4. 旋转：27:13 前后 Rotation 全 0，Scale 约 80.0 / 35.0；口头「八十度」「四十度」不要当成已输入的旋转值。
5. 黄字把倒计时「当做一个彩蛋」；「新的轮子」照录，不要改写成「新的逻辑」之类。
6. 关卡实例见过 `LL_MM00252`。

**本阶段验收清单：**

- [ ] 底层件按 `MM00252-G-…` 命名，墙是 `PlainWall`
- [ ] 墙厚目测／面板符合 ≥25cm
- [ ] Pivot 在底部边角，倒置件另存为 `_Inv` 且枢轴对到原点
- [ ] FBX 未带比例参考，已导入 `Content / MM00252 / Assets`
- [ ] UE 里拼接后检查漏光和转角接缝；已知闪烁若讲师声明本集不处理，不要在块面阶段强行补最终解法
- [ ] 一楼体量已用 Modeling Mode 定出，屋顶／内部只做简单占位

**未锁定：** 第 03 集门的精确尺寸；FBX 导入勾选（如 Combine Meshes、是否禁用 Nanite）未核到；第 02 集 Grid Spacing 对话框是否已切到 Grid 页；255 字符路径限制未作为已核界面结论。

---

### 阶段 3：标准层与幕墙块面（第 06–07 集，P31–P32）

**目标：** 用 `F-` 做出一楼／标准层窗框和角落件，处理交叉幕墙，并用电影机位检查透视，而不是在这一步完成最终资产。

#### 3.1 一楼窗与角落（第 06 集，36:47）

1. 网格对话框按已核值设置：Grid Spacing **25.0cm**，Major Lines **10**，Perspective View Grid Extent **7**。不要把黄字「75」写进 Grid Spacing。
2. 做 `F-Window_01` / `_02` / `_03` 和 `F-Corner_01` / `_02` / `_03`。
3. 用 Swift Loop、Connect、Chamfer、挤出等修窗框。黄字提醒过「我们选了错误的边」。
4. 需要看整体时进 UE 检查拼接和材质占位（仍可用 Frames / Glass 一类块面材质）。

#### 3.2 收束交叉幕墙（第 07 集，23:08）

1. 继续幕墙交叉和窗框收边。黄字出现「高度为 25」时，同帧 Create Box 为 **Width 400.0，Depth 25.0，Height 100.0**——不要用黄字覆盖 Depth／Height 字段。
2. 黄字「调整为 0.950706」时，同帧物体 Scale Z 为 **0.925848**。两者都记，实施时以面板为准，并同时保留口头值。
3. 第 07 集已核摄像机：Focal Length **50.0**，film-gate / 裁切约 **2.39:1**（画面可见 2.39）。用电影画幅看立面节奏，避免只在透视图里判断模块是否够用。
4. 这一阶段结束，块面应足以支撑后面的最终资产，而不是把所有倒角一次做完。

**本阶段验收清单：**

- [ ] `F-Window_*` 与 `F-Corner_*` 已按主线命名规则存在
- [ ] 网格间距按第 06 集已核面板，而不是口播 75
- [ ] 交叉幕墙在透视和电影机位下对齐，无明显错位
- [ ] 口头尺寸与面板冲突处已按面板实施，并记下差异

**未锁定：** 各窗框倒角的精确 Chamfer Amount；除已核外的变换值。

---

### 阶段 4：最终资产（第 08–13 集，P33–P38）

**目标：** 在块面几何上做出最终厚度、倒角、窗门细节和 UV，再导出进 UE。这一阶段仍然多次往返引擎，不要试图「全部做完再一次性导入」。

#### 4.1 窗框加厚、玻璃与第一次最终导出（第 08 集，37:45）

1. 按块面加厚框架。黄字出现宽度 25、长度 400 时，同帧有的物体 Length 为 **467.436cm**，不要改写成 400。
2. 边框厚度可见 Length 先为 8.053 再被改成 **8.0cm**，Width 5.176，Height 22.393。黄字倒角 2.5 与同帧某 Depth **0.5** 冲突，两者都记，不以 2.5 覆盖面板。
3. 玻璃材质见 `Glass_Black`，Constant Value **0.0**。
4. **透明不要交给 Nanite。** 黄字：「因为 Nanite 不支持透明效果」。做法是：静态网格与透明材质分开，再在蓝图里合并。
5. 黄字出现 `mm00252-g_window_01`（小写、下划线）以及路径 Blueprints；与正式资源名 `MM00252-G-Window_01` 同时保留，不要互相覆盖。
6. 黄字「好的 我们现在进入虚幻引擎」出现时，该帧**仍可能停在 Max 的导出对话框**。先完成导出，再切引擎。
7. 导出习惯同前：「通常默认设置就完全没问题」，「请确保不导出比例参考」。

#### 4.2 继续框架、倒角与标识（第 09 集，40:49）

1. 时长以画面为准：**40:49**。
2. 继续修边和倒角。需要时「开启吸附功能 只在 x 轴吸附到顶点」，处理顶部框架时「只需关闭吸附功能」。
3. 黄字「Naiad」照录，不要改写成 Nanite。
4. 标识／LOGO 类细节按该集操作走，未锁定的尺寸不要补。

#### 4.3 底层门窗继续（第 10 集，19:29；本集全程 Max）

1. 继续门窗最终网格。Chamfer：黄字「零点五」与 Edge Properties 的 Depth **0,5** 对齐，**不要**写成已经锁定的 Chamfer Amount 0.5cm。
2. 黄字把 Ctrl+I 说成清除平滑或删掉其余部分时，只记录黄字，不要写成已核到的删除／清组结果。

#### 4.4 变换检查、对称与习惯对照（第 11 集，17:36）

1. 场景文件名本集可见 `MM00252-Building_Final.max`（下划线）。
2. 检查物体是否在原点、尺度是否被意外缩放。
   - 黄字「变为 200」出现时，同帧变换是 **0,0,0**，不要写成已输入 200。
   - 黄字「不是 0 0 0」出现时，同帧约 **X 315,63 / Y 375,89 / Z 791,10**。
   - 黄字「四百」出现时，同帧 Z 约 **399cm**，不要改成整数 400。
3. 需要时做对称、桥接。清理变换是好习惯：黄字在**仍然是 Max 的画面**里对照「在 Blender 中重新设置变换／应用变换」「在 Maya 中则称为删除历史记录」。不要写成已经切换软件。

#### 4.5 顶层窗、饰条与更多倒角（第 12 集，47:58）

1. 本集口播与面板多次不一致，实施时一律以面板为准：
   - 口头网格 10，后来面板 Grid = **10,0cm**（21:21 前后）——这一处后来对上了，但前面不要提前当已设。
   - 口头 50 cm 与同帧 0,0,0 冲突。
   - 口头「50 处」与同帧 Z **25,0cm** 冲突。
   - 口头 400 与 Y ≈ **199,865**、Grid 100 冲突。
   - 口头 0.6 chamfer 与 Depth **0,5** 冲突。
2. 「重置归零」可与变换 0,0,0 对上，但 Grid 仍可能是 **100,0cm**，不要假定网格也被清零。
3. 开始做饰条时，名称必须按已核写法：`T-Trim_Straight_4m`、`T-Trim-Corner_01`、`T-Trim-Corner_01_Inv`。

#### 4.6 门、再次导出与回到 Max 保存（第 13 集，51:08）

1. 本集片单 Part 编号被截断，**不要**写成已确认的 Part 6。场景文件名可见 `MM00252-Building_Final.max`（下划线）。
2. 口头「400x25x400 的立方体」不要写入变换。同帧已核：**X 110,175cm / Y 301,627cm / Z 0,00cm**，Grid = **100,0cm**。
3. 做门时可用复制。Ctrl+C / Ctrl+V 那一帧，高亮的是 **`MM00252-G-Door_01`**，`G-Door_02` 在旁边——不要写成「高亮的是 Door_02」。
4. 本集明确讲过 UVW：约 05:06 黄字「这里被称为 UVW 映射」「主要来说 UVW 映射就是在这里进行展开」。约 09:16「在我的 UVW 贴图中就能看到 主要的就是设置为零」——「设置为零」只作黄字，命令面板微调器未核到具体数字。
5. 需要挖掉不可见面时，可用复合对象 **Pro Boolean**。黄字：「所以我可以去我的复合对象 Pro Boolean 移除所有不可见的」。
6. 黄字「这里已经保存了一个门」。约 **19:52** 回到 Max 并 Ctrl+S。
7. 在 UE 里可用 Shift+E 选择「角落零一号」一类对象（该快捷键浮层出现在 UE，不是 Max）。「角落零一号」只作黄字。
8. 再次导出 FBX，进 UE 检查最终资产是否对齐、是否漏光。黄字再次说进入 Unreal 时，仍要看该帧是不是还停在导出对话框。

**本阶段验收清单：**

- [ ] 最终窗、门、转角、饰条名称与主线已核表一致
- [ ] 玻璃／透明件与不透明网格分开，未把透明材质交给 Nanite
- [ ] UVW 已做（具体通道值未锁定的不要编）
- [ ] 变换异常已按面板而不是口播修正；保存过场景
- [ ] FBX 再次导入后，在 UE 里检查接缝、漏光、命名

**未锁定：** 多数 Chamfer Amount 的厘米值；UVW 的精确长度／宽度／通道；Reset XForm 是否以该菜单名被点过；FBX 导入的 Combine Meshes／Nanite 勾选；第 13 集 Part 编号。

---

### 阶段 5：材质（第 14 集，P39，52:46）

**目标：** 只做一套可复用材质（黄字：「而这次我们只需要制作一种材质就够了」），在 Max 里准备可平铺平面，到 Substance Painter 画出金属／划痕，再回 UE 做成世界对齐的主材质，派生框架、饰条和玻璃实例。本集**不是全程单一软件**：开场 UE → 约 00:28 进 Max → 不晚于 03:34 已在 Substance Painter → 不晚于 18:39 回到 UE；约 25:59 再次进入 Painter 导出 TARGA。Max→Painter、Painter→UE 的精确切点分别落在缓冲或未加密到秒的间隙里，不要写成已经对到某一秒。

**步骤（已核对的部分）：**

1. 开场在 UE 说明思路：将使用「一些智能材质」「也就是着色器」，「在 Unreal 中」会变成所有的材质。黄字还提到多数人会「更多地使用 Substance Painter 而不是 Substance Designer」。
2. 约 00:28 进入 3ds Max。黄字「现在 我们需要一件简单的东西 一个平面」——这里的「平面」是黄字，**不是**资源名 PlaneWall。准备一张可平铺平面。00:36 已打开 **Edit UVWs** 棋盘格，黄字「这样角就会正好在边缘位置」「这样我们就只有一个正方形」。
3. 不晚于 03:34 进入 **Adobe Substance 3D Painter**。黄字「但我只需要找些非常细微的划痕」。约 15:39 的保存对话框里，File name 是 **`Plain_Metal`**，类型 `*.spp`。标题栏可见 `Adobe Substance 3D Painter - ASM - PBS Metallic Roughness (Read only)`。黄字「之所以称它为‘试玩金属’」只是口播叫法，**不要把 Play_Metal 写成 .spp 文件名**。
4. 约 18:39 黄字「我们就可以进入虚幻引擎 将这些纹理放进来」。按已核文件名使用：`Plain_metal_Basecolor`、`Plain_metal_Normal`、`Plain_metal_ORM`、`Plain_metal_Roughness`。
5. 在 `Building_Master` 材质图里做世界对齐。28:59 黄字：「所以这个节点叫做世界对齐的纹理」。同帧高亮 **`T_Orange_T`**，同一行还可见 Generic_Noise，以及 Grunge／Orange Leaks 和其它 `T_Orange_*`。不要把 `T_Orange_H` / `T_Orange_S` / `T_Orange_N` 写成已从该帧逐字母确认。
6. 约 25:59 再次进入 Painter，导出见过 TARGA；图层里可见 Orange 相关层。不要补写未读清的导出预设勾选。
7. 收尾 Materials 栏（52:44）已见：`M_Building_Master`、`M_SnowMarble_Gloss`、`M_Black_Frames`、`M_Black_Trim`（高亮，Material Instance）、`M_Black_Window`、`M_Glass_SeeThrough`、`M_Plain_Metal`、`M_White_Frames`。通看里的 M_WhiteMarble_Gloss、M_Wood_Trim 与该帧不符，不要写入资产表。最后一句黄字：「然后下一章继续」。

**验收：** 框架、饰条、金属平面和玻璃已经可以赋给多件模块，而不是每件模型各画一套独特材质；主图使用世界对齐纹理，模块接缝处贴图应对齐。

**未锁定：** Painter 完整图层栈与导出预设细项；Max→Painter、第一次 Painter→UE 的精确切秒；主材质图表里未读清的节点与数值；`T_Orange_*` 除已高亮 `T_Orange_T` 之外的完整后缀。


---

### 阶段 6：假内饰着色器（第 15–17 集，P40–P42）

**目标：** 用窗后图集和遮罩做出可调的室内幻觉，而不是把每个房间建成真实几何。角落通常不显示内部。

![假内饰着色器实施要点](images/06_fake_interior_f104.png)

#### 6.1 生成室内图、拼图集（第 15 集，24:55）

本集是 Fake Interior Shader 的 Part1（Part 只出现在片单／悬停提示，黄字未说出 Part 1）。**本集没有做完材质图**，只把两张纹理带进 UE。第一句黄字附近有「接下来我们要处理的是」。最后一句是「我们将专注于制作最终素材」。

1. 先进入 Photoshop。打开 `perspective.jpg`（页签可见 `perspective.jpg @ 100% (RGB/8#)`）：画布是红／蓝／绿／橙四色三角形围住白方块的透视色块。黄字：「我们只要检查这里 而不是那边」。随后打开 `Living_Rooms.jpg`，画面是**四乘四**室内图格子。黄字提到「并使用 AI 生成技术来生成它们」，并说会把这些设计随机分布到每个窗户上。
2. 约 02:01 切到 Chrome，打开 **Gemini**（地址栏 `gemini.google.com/app`）。黄字：「我们先切换到这边的金牛座」。不要写成打开了名叫金牛座的软件。画面可见「Hi emiel!」「Where should we start?」，并附上那张透视色块图。输入框可见未写完的提示：`Attached is an image that uses colors to indicate perspective, I need you to generate a hyper realistic image of an interior matching a st…`（后半被截断，**不要补写**）。之后多轮出图；提示气泡里已能读到的要求包括：匹配所附图像的透视／FOV、不要使用附图颜色、从外侧看进去、不要窗框或玻璃、单间房间。14:49 界面写过 `Loading Nano Banana..`；黄字「看看能不能有一个带一些椅子」，提示是 `make a completely different variation and this time with chairs except of a sofa`。
3. 约 15:31 回到 Photoshop，把生成图放进四乘四格子。约 15:53 黄字「因为需要是 125x125 的大小」（该尺寸是黄字，不要升格成已核的纹理导入分辨率）。16:57 黄字「因为我们接下来要进行一些数学计算来细分它」；「我是指电脑」在约 17:00，不要把两句写成同一时刻。19:12 黄字「合并图层」，右键菜单可见 Merge Layers。21:22 黄字「不过无论如何 它已经完成了」，然后做黑白遮罩。
4. 约 24:14 用 Photoshop **Save a Copy**：路径 `FastTrackTutorials > Tutorial_Files > Creating Modular Buildings for Games Vol1 > SourceFiles > Textures > Interior`；文件夹里可见 Interiors、`T_curtain.PNG`、`T_Living_Rooms.png`、`T_Living_Rooms_01.png`。File name 栏可见 `T_Living_Rooms_01_Mas…`（末尾被挡住，不要把 `_Mask` 写成对话框里已经完整露出的字母），Save as type 为 PNG。
5. 回到 UE 后，黄字「建立一个名为 Interior 的文件夹」：在 `Content / MM00252 / Textures` 下新建 **Interior**。再把 **`T_Living_Rooms_01`** 与 **`T_Living_Rooms_01_Mask`** 拖进去。第 21 集才会见到 `T_Living_Rooms_02`，不要提前写进本集资产表。

#### 6.2 做成 Interior 主材质（第 16 集，18:50）

时长以画面为准：**18:50**，不是 16:25。本集**也不是全程 UE**：正片在 UE 做材质图，**16:25 进入 Photoshop**，**18:03 进入 3ds Max 2025**，直到 18:50；尾段没有再回到 UE，也没有再出现黄字。场景文件名可见 `MM00252-Building Final.max`（中间是空格）。打开本集时若先播进材质图再跳回开头，那是假开场，实施以跳回之后的正片为准。

1. Content Browser 停在 `Content / MM00252 / Materials`。先建名为「内部_主」的文件夹，再右键新建名为「实例」的文件夹（英文界面对应 `Interior_Master` 与 `Instances`）。
2. 打开 **Interior_Master** 材质图，接入上一集的室内格纹理。Details 里 Texture Sample 已核使用 `T_Living_Rooms_01` 和 `T_Living_Rooms_01_Mask`。图里用 **Divide、Floor、Append、Multiply、Add、Frac** 等节点做格子 UV；黄字有「和纹理坐标相加」。约 01:14 还提到要再导出一张备用地图以防万一。未读清的节点数值不要编。
3. 中段做成材质实例 **Interior_Glass_01**（11:38 在 Materials 里与 Interior_Master、Instances 并列）。15:43 视口已能透过幕墙玻璃看到室内图。实例参数组名已核到：`Global Scale Parameter`、`Curtain_Brightness`、`Glass_Bleed`、`Interior_Amount`、`Roughness_Amount`、`Scaled_UV`、`Glass_Color`（个别拼写不够清楚的不要另写死）。同栏还可见 `M_Building_Master`、`M_ScansMatter_Glass`。
4. 正片最后一句黄字（仍在 UE）是「然后启动慢镜头来做这几个元素」。16:25 切入 Photoshop：页签有 `perspective.jpg`、`T_Living_Rooms.png`，画布改成黑白阶梯遮罩。18:01 Save a Copy 的 File name **完整可读**为 `T_Living_Rooms_01_Mask.png`（本集对话框没有挡住末尾），随后可能弹出是否替换的确认。
5. 18:03 切入 Max，标题栏为 `MM00252-Building Final.max - Autodesk 3ds Max 2025`。这一段持续到 18:50，本集不再核到黄字，也不回到 UE。

#### 6.3 收束假内饰（第 17 集，06:18；本集全程 Unreal）

1. 检查 Assets 列表：可见 `MM00252-Door_01`（无 `F-` 前缀；第 16 集 15:43 已出现过这一名称）。开场缩略图上的玻璃类名称被水印挡住，**不要**写成 `G-Glass_01` / `G-Glass_02`。
2. 已核做法包括：UV 仍为 **400×400**；角落「通常 对于角落部分 我实际上不会显示内部」；已有「1 号内嵌玻璃」；复制后改名为不透明实例 `Interior_Glass_01_Opaque`（00:32 输入框里曾只读到 `Interior_Glass_01_`，完整名以 01:10 为准）；「把混合度调得非常高」；「把玻璃透明度调到零点零」。正片黄字是「零点零」，**不要**改成「零点零五」，也不要用面板上疑似 0.05／0.055 的字段覆盖黄字。
3. 本集较短，不要把未出现的步骤补进「完整 shader 教程」。

**本阶段验收清单：**

- [ ] 室内图集按四乘四格子拼好，并做出黑白遮罩
- [ ] 两张纹理已导入 `Content / MM00252 / Textures / Interior`，名称是 `T_Living_Rooms_01` 与 `T_Living_Rooms_01_Mask`
- [ ] `Interior_Master` 已用 Divide／Floor／Append 等节点处理格子 UV，并派生 `Interior_Glass_01` 与 `_Opaque`
- [ ] 不透明实例把透明度调到「零点零」，混合度很高；角落件默认不显示内部
- [ ] 从室外机位看，假内饰是窗后幻觉，楼内并没有建成完整房间

**未锁定：** Gemini 被截断的提示词后半、材质图表里未读清的节点数值、参数默认值、125x125 是否等于最终导入纹理的分辨率。第 17 集被水印挡住的玻璃资产名。

---

### 阶段 7：关卡美术、室内陈设、抛光与出片（第 18–21 集，P43–P46）

**目标：** 在模块建筑已经能站住之后，再铺地、摆道具、做室内关卡、补碰撞与抛光，最后用 Sequencer 出片。不要把这一阶段的 `MI_`、`BP_`、`SM_` 前缀倒推去改前集已经核对过的名字。

#### 7.1 附加关卡美术（第 18 集，21:38）

1. 铺地面、道路和周边环境。Instances 栏仍见 `M_…` 写法，包括 `M_Plain_Metal`（不是 M_Plus_Metal），以及 `Road_Master`、`Road_Master_Triplanar`。
2. 道具与扫描资源：黄字「资源都来自 Scansmatter.com」（该集拼写）。内容浏览器可见 `ScansMatter` 一类文件夹。
3. 摆放时继续用网格对齐，避免地面与墙脚翻面或漏缝。
4. 这一集是室外／附加环境为主，完整室内布置在下一集。

#### 7.2 室内关卡美术（第 19 集，06:34）

1. 在已有体量里布置可见的室内陈设，让从窗口或入口看进去时不空。它仍然不是把整栋楼做成可逐房探索的完整室内关。
2. 本集较短。黄字里出现过歌词式句子「我不是一直在逃的人」「我不是男人」，照录即可，不要解释成操作步骤。

#### 7.3 最终抛光与碰撞（第 20 集，21:37）

1. 材质实例栏切到 **`MI_` 前缀**：`MI_Black_Frames`、`MI_Black_Trim`、`MI_Black_Window`、`MI_Glass_Seethrough`、`MI_Interior_Glass_01`、`MI_Interior_Glass_01_Opaque`、`MI_Plain_Metal`、`MI_Plaster`。不要把 `MI_Plaster` 误读成 MI_Master。
2. 本集**打开过 Static Mesh Editor**（不要写「没有打开」）。Convex Decomposition 已核：Hull Count **4**，Max Hull Verts **16**。
3. 碰撞做完后，在关卡里检查角色或摄像机穿过墙、窗框卡死等问题。未锁定的碰撞预设名不要编。
4. 使用 `BP_` 蓝图封装带玻璃的窗／门／转角（已核名称见上文命名表），静态网格使用 `SM_` 前缀。不要写入未读清的 `SM_MM00252-G-Convex_01`。
5. 不要根据本集去断言 `LL_MM00252_Props`——该关卡名是第 21 集才确认的。第 20 集可见 `ScansMatter_Master`、Engine、Scene 下的 `_GENERATED`。

#### 7.4 收尾、摄像机与出片（第 21 集，26:49）

1. 大纲确认 **`LL_MM00252_Props`**。
2. Texture Editor 已核：`T_Plain_metal_Basecolor`，**4096×4096**，DXT1，Resource Size **10923 KB**。同系列还见 `T_Plain_metal_Normal` / `ORM` / `Roughness`，以及 `T_Grunges_Grunge_Leaks_01`、`T_Living_Rooms_01`、**`T_Living_Rooms_02`**。
3. 黄字「24.8」「496」照录，**不要**改写成 2048 或 4096。
4. Sequencer 可见 Cam_01 至 Cam_7，选中过 **Cam_3**。用这些机位检查建筑、环境和假内饰。
5. 出片界面可见 High Resolution Screenshot **2.0**。不要把未读清标题的导出窗写成 Movie Render Queue。
6. 预览用 **VLC** 播放已渲染的 `Cam_01.mp4`。

**本阶段验收清单：**

- [ ] 地面／道路／扫描道具已摆放，墙脚与地面没有明显缝
- [ ] 窗口可见的室内不是空盒子
- [ ] 需要碰撞的网格已在 Static Mesh Editor 里处理（Hull Count 4、Max Hull Verts 16 为已核示例，不是对每一件都已点名）
- [ ] 玻璃件走蓝图封装，透明未交给 Nanite
- [ ] 抛光阶段材质实例使用 `MI_` 名称
- [ ] Sequencer 机位能出片，预览文件能在外部播放器打开

**未锁定：** 各道具的变换与数量；完整碰撞预设名；Movie Render Queue 是否被使用；Cam_4–Cam_7 的具体帧设置；第 21 集黄字「24.8」「496」对应的精确界面字段含义。

---

### 阶段 8：Blender Bonus 重建路径（Bonus 1–4，P47–P50）

**目标：** 在 Blender 里用另一套前缀 `MM00225` 重做底层和一楼模块，作为对主线方法的软件迁移练习。全程不要切到 Max 或 UE。做完 Bonus 4 只是预告「进入 Unreal 完成建筑的细化」，细化本身不在这四集里。

#### 8.1 Bonus 1：从空白场景做底层窗与墙（55:13，Blender 3.5.1）

1. 确认版本：**3.5.1**，工作区 Layout。开场物体有 `Cube`、`Cube.001`、`Light`、`Camera`、`ScaleRef`。
2. 黄字开场「大家好 我是 Grzegorzyn」照录。
3. 按 网格／捕捉在 Edit Mode 里做墙和窗，复制后改名。目标名称属于 `MM00225_G_…` 家族（下划线）。
4. 后段曾选中 `Stats.001`，修改器 **WeightedNormal** 已核：Weighting Mode **Face Area**，Weight **50**，Threshold **0.01**，勾选 **Keep Sharp**。
5. Array Count、Bevel Width（通看曾写 Count 19、Width 0.0245 m，均未在修改器面板上读死）**不要写入实施步骤的确定值**。
6. 最后一句黄字：「而这将在下一章节中处理」。底层转角放到 Bonus 2 继续。

#### 8.2 Bonus 2：转角件，并切换到 Part 7（41:22，Blender 5.0.1）

1. 版本以该集更正为准：**5.0.1**，不是 3.5.1。
2. 开场文件：`Creating our ground floor corner pieces\Final\Part 6.blend`。后段改为 **`Part 7.blend`**。视口叠加见过 Top Orthographic、10 Centimeters。
3. 做转角与倒置转角。黄字「这将是地窗角 O1」「现在我们有了一个角 O2」「我们将称其为角部倒置 O2」按原样记录，不据此发明未核到的物体名。
4. 已核物体包括 `MM00225_G_Corner_Inv_01` / `_02`，以及 `Stairs` 等。比例参考仍是 `ScaleRef`。
5. 保存并继续使用 `Part 7.blend`，不要另存成未出现过的工程名。

#### 8.3 Bonus 3：一楼窗（12:51，Blender 5.0.1，`Part 7.blend`）

1. 继续在 5.0.1 的 `Part 7.blend` 里做一楼／上层模块（片内标题作 Creating our top-floor pieces）。标题栏中间一位是闭合的 0，不要写成 5.5.1。开场选中 `MM00225_G_Corner_Inv_02`；Final 下已有底层门、墙、窗和 `G_Window_Corner_01` / `_02`。
2. 第一句黄字：「在这一章节里 我们要制作一楼的部分」。随后：「之前做底层的时候是四米乘六米的」「一楼的部分这次要减小」「不要用内部窗户」。四米乘六米、减小后的尺寸都是黄字，**Transform 面板数值本集未锁死**，不要写成已经输入的米数。
3. 做法要点（按已核黄字，不要补未锁的修改器值）：先找地面部件放进集合，去掉不必要的部分；「对于这些窗户 我们打算用普通的玻璃」；装饰窗与直面玻璃分开，只留窗户和混凝土；降到四米线做成 4×4 的窗户，「然后确保窗户填满整个区域」；后方混凝土归零以挡光，并对齐顶部线。窗的设计提到三片横条、约五十厘米宽的板（「五十厘米」是黄字，未锁面板）。可用底层窗户作底部构件，复制后在 Y 轴镜像。后段把模块翻转 90 或 180 度，分开条形件并上移对齐，选择后应用所有变换，再拖到最终位置。
4. 最后两句：「至于实际的窗户部件」「那就是最后的结果了」。一楼件名称使用 `MM00225_F_Window_01` / `_02` / `_03` 以及 `MM00225_F_Window_Corner_01`（以该集能读清的物体名为准，不要把开场已有的 `G_` 件改写成 `F_`）。

#### 8.4 Bonus 4：门与收束（23:55，Blender 5.0.1，`Part 7.blend`）

1. 时长 **23:55**，不是 19:55。这是中文 Bonus 的最后一集。
2. 开场选中 **`MM00225_F_Window_03`**。
3. 做门并命名为 `MM00225_G_Door_01` / `_02` 家族。黄字出现「mm00225_door okay?」时照录。
4. 上一句黄字：「这就完成了这些建筑构件的 Blender 建模」。最后一句：「接下来我们要进入 Unreal 完成建筑的细化」。**停止在这里。** 不要把主线第 18–21 集的 UE 步骤抄过来，假装 Bonus 线已经进引擎。

**本阶段验收清单：**

- [ ] 版本：Bonus 1 用 3.5.1，Bonus 2–4 用 5.0.1
- [ ] 工程文件按 Part 6 再到 Part 7，没有混用主线 `.max` 文件
- [ ] 前缀是 `MM00225`，楼层是 `G_` / `F_`，不是 `GF_`，也不是 `MM00252-`
- [ ] WeightedNormal 按已核四项设置；未锁定的 Array／Bevel 数值留空
- [ ] 未自行补做 Bonus 里没有出现的 Unreal 细化

**未锁定：** Bonus 1 的 Array Count 与 Bevel Width；多数物体的精确尺寸与变换；Bonus 2 黄字「角 O1／O2」对应的最终物体名是否还有未读清的拼写；Bonus 4 之后的 Unreal 细化步骤。

---

## 主线往返习惯与已核快捷键

把下面当成操作纪律，而不是「每集都必须按同一顺序点一遍」。

### 导出与导入

1. 在 Max 里改完、命名、需要时重置变换并保存（Ctrl+S）。第 13 集约 19:52 的保存是一个明确例子。
2. 导出 FBX，目录常见 `Building`。Embed Media 可见；「通常默认设置就完全没问题」；「请确保不导出比例参考」。
3. 把 FBX 拖进 `Content / MM00252 / Assets`。新文件会弹出提示；已导入过的会再导入；没改动的什么也不做。
4. 在关卡里按网格拼装，看漏光、闪烁、「z 战斗」和透明件是否错误地走了 Nanite。
5. 不够就回 Max 改，不要在 UE 里硬改模块尺寸来「凑合」。黄字说进入 Unreal 时，先看该帧是不是还停在导出对话框。

### 已在黄字或画面中出现的快捷键／操作

只记录已出现的，不补「常用但本课没核到」的键。

| 操作 | 出处与注意 |
| --- | --- |
| Ctrl+S | 第 13 集约 19:52 回到 Max 后的保存浮层已核 |
| Ctrl+C / Ctrl+V | 复制粘贴。第 03、11 集有 Ctrl+V；第 13 集粘贴后高亮的是 `MM00252-G-Door_01` |
| Ctrl+Left Click | 第 11 集官方开场静帧浮层；第 12 集也出现过 |
| Ctrl+Z | 第 13 集已核。第 12 集约 09:19 曾被记成 Ctrl+Z，该帧实际是 Wheel Up，**不要写入已核快捷键** |
| Ctrl+Backspace | 第 07 集黄字「然后按下 Ctrl+Backspace 来删除它」；第 09 集「所以我们可以按住 Ctrl 然后按 Backspace」；第 12 集黄字「Ctrl+Backspace.」（带句点，照抄） |
| Ctrl+G | 第 07 集黄字「按下 Ctrl G 现在我们可以继续进行」，用于分组后继续放置 |
| Ctrl+E | 第 05 集右键菜单可见 `Edit LL_MM00252`（Ctrl+E）。不要写成已经点进了某一未展开的子命令 |
| Shift+拖拽边或面 | 第 02 集起多次演示，Max 里挤出 |
| Shift+E | 第 08、13 集。第 13 集在 **UE** 里：「所以我们按 Shift+E 来选择所有的角落零一号」 |
| Shift+M | 第 08 集约 34:16 画面上的提示条，只作已核浮层 |
| Alt+X | 第 09 集黄字：「有时候我会按 Alt + X 进入透明模式」；「再次提醒 我用 Alt X 键切换到 X 射线」 |
| Alt+W | 第 12、13 集浮层已核 |
| Alt + Middle Click | 第 12、13 集浮层已核 |
| `Affect Pivot Only` | 改轴心时打开，改完关闭 |
| Ctrl+I | **只作黄字记录**：第 10 集「按 Ctrl I 清除平滑组」，第 11 集「按 Ctrl I 删除其他一切」。常见 Max 快捷键是反选。不要写成已核的删除／清组结果 |

捕捉的键盘快捷键（例如有人口头说的 S）未在画面上用按键提示锁定，实施时用工具栏／按钮，不要把 S 写成本课已核快捷键。

---

## 压缩参考

### 两条轨道对照

| 项目 | 主线 | Bonus 线 |
| --- | --- | --- |
| 集数 | 01–21（P26–P46） | Bonus 1–4（P47–P50） |
| 软件 | 3ds Max 2025 + UE5（第 14 集 Painter，第 15–16 集 Photoshop／Gemini） | 全程 Blender：3.5.1 → 5.0.1 |
| 工程前缀 | `MM00252-` | `MM00225` |
| 底层／一楼 | `G-` / `F-` | `G_` / `F_` |
| 饰条 | `T-Trim_Straight_4m` 等 | 本四集未把主线饰条名原样搬过来 |
| 场景文件 | `MM00252-Building_Final.max` 或 `MM00252-Building Final.max` | `Part 6.blend` → `Part 7.blend` |
| 结束点 | 抛光、Sequencer、VLC 预览 | 预告再进 Unreal，细化不在这四集 |

### 尺寸与网格（只列已核或已强调）

- 模块尺寸以 1 米为单位；捕捉常按 100 理解
- 进出建筑墙厚 ≥ 25cm；第 05 集 Create Box Height `25.0`；第 06 集 Grid Spacing `25.0cm`，Major Lines 10，Grid Extent 7
- 转角大约 1 米
- 透明度黄字「零点零」
- WeightedNormal：Face Area，Weight 50，Threshold 0.01，Keep Sharp
- Convex Decomposition 示例：Hull Count 4，Max Hull Verts 16
- 第 21 集 `T_Plain_metal_Basecolor`：4096×4096，DXT1，10923 KB
- 第 07 集摄像机：Focal Length 50.0，裁切约 2.39:1

### 分集索引（中文线）

时长与标题以各集已核对画面为准。

| 集 | 合集 | 时长 | 阶段 | 备注 |
| --- | --- | --- | --- | --- |
| 01 | P26 | 26:07 | 参考与规划 | 开场／Intro |
| 02 | P27 | 26:55 | 底层块面 | Blockout P1，Max 为主 |
| 03 | P28 | 39:02 | 底层块面 | Blockout P2，第一次导出进 UE |
| 04 | P29 | 42:47 | 底层块面 | Blockout P3，倒置角与再导入 |
| 05 | P30 | 28:06 | 底层块面 | Blockout P4，几乎全程 UE |
| 06 | P31 | 36:47 | 标准层块面 | Blockout P5 |
| 07 | P32 | 23:08 | 标准层块面 | Blockout P6，电影机位 |
| 08 | P33 | 37:45 | 最终资产 | Final Assets P1，玻璃与 Nanite 限制 |
| 09 | P34 | 40:49 | 最终资产 | Final Assets P2 |
| 10 | P35 | 19:29 | 最终资产 | Final Assets P3，全程 Max |
| 11 | P36 | 17:36 | 最终资产 | Final Assets P4 |
| 12 | P37 | 47:58 | 最终资产 | Final Assets P5，饰条命名 |
| 13 | P38 | 51:08 | 最终资产 | 片单 Part 编号截断，未确认 Part 6 |
| 14 | P39 | 52:46 | 材质 | Substance Painter + UE 主材质 |
| 15 | P40 | 24:55 | 假内饰 | Fake Interior Shader Part1（Part 仅见于片单／工具提示） |
| 16 | P41 | 18:50 | 假内饰 | Part2，时长不是 16:25 |
| 17 | P42 | 06:18 | 假内饰 | Part3，全程 UE |
| 18 | P43 | 21:38 | 关卡美术 | Doing Additional Level Art |
| 19 | P44 | 06:34 | 关卡美术 | Doing Interior Level Art |
| 20 | P45 | 21:37 | 抛光 | Final Polish And Setup，`MI_` / 碰撞 |
| 21 | P46 | 26:49 | 收尾出片 | Outro，Sequencer 与 VLC |
| Bonus 1 | P47 | 55:13 | Blender 重建 | 3.5.1 |
| Bonus 2 | P48 | 41:22 | Blender 重建 | 5.0.1，Part 6 后改 Part 7 |
| Bonus 3 | P49 | 12:51 | Blender 重建 | 5.0.1，Part 7 |
| Bonus 4 | P50 | 23:55 | Blender 重建 | 5.0.1，Part 7；中文 Bonus 最后一集 |

---

## 本归纳仍未写入或无法写死的事项

这些不是「可有可无的细节」，而是本文尚未锁定、实施时必须留空或回看原课的部分。**不要为了让手册看起来完整而补上猜测值。**

1. Unreal Engine 的小版本号（5.1 / 5.3 / 5.4 等）全程未锁。
2. 第 03 集门的精确长宽、多数窗框和倒角的 Chamfer Amount（厘米）。第 10 集只能把黄字「零点五」对齐到 Edge Properties Depth 0,5，不能写成 Chamfer Amount 0.5cm。
3. 第 05 集口头的 10cm 内墙、16m、80°／40°；第 07 集口头 0.950706（面板 Scale Z 是 0.925848）。
4. FBX 导入选项（Combine Meshes、是否禁用 Nanite 等）和所谓 255 字符路径限制，都未作为已核界面结论。
5. Reset XForm 是否以该菜单名被点击；第 03 集疑似 `Origin to Pivot` 的按钮被挡住。
6. 网格捕捉的键盘快捷键（不要写 S）；Ctrl+I 的实际面板结果。
7. UVW 映射的精确长度、宽度、通道和排列方式。
8. Substance Painter 的完整图层栈与导出预设细项；第 14 集 Max→Painter、第一次 Painter→UE 的精确切秒；第 14–16 集材质图表里未读清的节点和默认值。假内饰图集在 Photoshop 里可见四乘四格子，125x125 只是第 15 集黄字，最终导入纹理的分辨率未在 Texture Editor 锁死。Gemini 提示词后半被截断，不得补写。
9. 第 17 集被水印挡住的玻璃类资产名（不得写 `G-Glass_01` / `_02`）。
10. 第 13 集片单被截断的 Part 编号；第 08 集黄字里的 `mm00252-g_window_01` 与正式资源名的对应关系只能并存，不能选边覆盖。
11. 第 20 集未读清的 `SM_MM00252-G-Convex_01`；完整碰撞预设名；Movie Render Queue 是否使用。
12. 第 21 集黄字「24.8」「496」与 Texture Editor 已核 4096 之间的关系，不能靠改写黄字来和解。
13. Bonus 1 的 Array Count 与 Bevel Width；Bonus 2 黄字「地窗角 O1／角 O2」是否还有未读清的最终物体名；Bonus 3 黄字「四米乘六米」「五十厘米」对应的 Transform／修改器面板值。
14. Bonus 4 之后「进入 Unreal 完成建筑的细化」的具体步骤（不在中文 Bonus 四集内）。
15. 英文线与中文线若有步骤差异，本文只覆盖中文线已核内容。

本文是公开实施手册。步骤、名称和数值只收录已核对的中文黄字或可读清的软件界面；文末列出的未锁定项，实施时不得补写或猜测。若日后修订，以本仓库中本指南的最新版本为准。
