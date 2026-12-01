# UE5 真实感光照：PBL 工作流图解指南

本指南根据 Arthur Tasquin 的官方 YouTube 两集教程整理，说明什么是 Physically Based Lighting（PBL，基于物理的照明），以及如何在 Unreal Engine 5 里把它落到项目中。配图全部来自官方成片静帧，放在对应步骤旁边，方便对照「界面长什么样、调完是什么效果」。

整理时只采用官方完整版，不以小红书再上传的剪辑为准。文中的步骤和数字，都来自讲师明确口述，或画面上清楚写出的内容。未口授的屏幕读数会单独标明，不当作推荐参数。

- 第一集：[Realistic and Physical Lighting in UE5: What is PBL ?](https://www.youtube.com/watch?v=JoxgvwNFc8g)（约 15:52，上传于 2025-07-16）
- 第二集：[Realistic and Physical Lighting in UE5: The PBL Workflow](https://www.youtube.com/watch?v=GsE0mDtxtiQ)（约 28:39，上传于 2026-06-03）
- 频道：[arthur tasquin](https://www.youtube.com/@arthurtasquin)

![第二集官方封面：东京巷道在真实感光照下的效果](images/cover.jpg)

> 第二集官方封面。讲师的演示场景来自 BMS: Tokyo Back Alleys 资源包。他的目标首先是电影感：希望在引擎里直接得到最好看的画面。

---

## 这套工作流在解决什么

灯光研究（lighting studies）是灯光师常见的练习：用**同一个环境**，做多种灯光变化（lighting scenarios）。只切换方案，注意力就会集中在光本身。

Arthur 有视效行业背景，想把片场里的反光板等手法带到 Unreal，并进一步追问：还能从真实世界再拿什么来改进灯光？最直接的答案是**光强（light intensities）**。

Unreal 里灯光用 lux、lumen 或 candela 表示。引擎默认值是：平行光（Directional Light）**10 lux**，本地光（Point / Spot 等）**8 candela**。问题随之而来：为什么要用不同单位？这些数字是什么意思？自己到底该填什么？

PBL 就是对这个问题的回答。它是一套工作流：**在 CG 灯光里使用真实世界的光值，并配上相应的曝光设置**。许多工作室已经在用，或至少部分使用物理灯光数值；但在专业环境之外，资料并不多。

![同一套东京巷道场景，在真实感光照下的完成效果](images/01-tokyo-alley-lighting-look.jpg)

> 第二集开场中的巷道完成图（约 00:00:30）。后面的四则 Lighting Study，都是在同一类场景里切换不同时间、天气和光源。

他特别强调两点：

1. **只把灯光填成物理值是不够的**，相机 / 曝光也必须匹配你想做的情景。
2. 有人会说：反正 Unreal 靠曝光，把曝光加倍、再把灯光减半，画面看起来还是一样。他认为真正的问题是：用任意数值时，**灯与灯之间会失去一致的尺度**。光强的范围非常大，稍不注意，比例就不真实。

第二集是实践篇。他会尽量说清楚自己在哪里按规矩做，在哪里为了画面偏离了物理。本集不展开调色、材质或 Local Exposure，但建议另外花时间学，因为它们同样关键。

---

## 第一集：什么是 PBL

### 先把四个单位搞清楚

灯光单位很多，数字灯光不必全学。可以收窄到四个：

| 名称 | 单位 | 它在考虑什么 | 现实中常出现的地方 | 在 Unreal 里主要给谁用 |
| --- | --- | --- | --- | --- |
| Luminous Intensity（发光强度） | candela（cd） | 某一方向、并计入扩散角 | 手电筒等（光束越宽，candela 往往越低） | 本地光 |
| Luminous Flux（光通量） | lumen（lm） | 光源发出的总光量，与扩散角无关 | 灯泡、灯具标称 | 本地光（他强烈建议把项目默认单位设为 lumens） |
| Illuminance（光照度） | lux | 有多少光打到一个表面上 | 建筑、电影、摄影里评估主体受光 | **通常只有太阳用的平行光以 lux 表示** |
| Luminance（亮度） | cd/m²，也称 nits | 某个表面朝某一方向发出或反射的光 | 屏幕规格 | 自发光物体、天穹（sky dome） |

画面上的换算关系是：`1 lm = 1 cd·sr`，`1 lux = 1 cd·sr/m²`，`1 nit = 1 cd/m²`。

![第一集总结表：四个光度单位及其在现实和 Unreal 中的对应](images/02-four-lighting-units.jpg)

> 第一集约 00:06:24 的总结表。建议对照这张表理解「单位之间的差别」，而不是背单个数字。

一个好记的对比是手电筒：candela 和光束有多集中有关；lumen 则是光源发出的光量本身，和扩散角无关。

![用光束示意图区分 candela 与 lumen](images/03-candela-lumen-beam.jpg)

> 第一集约 00:04:42。扩散角会被算进 candela，但不会改变 lumen。

### 数据从哪里来：用区间，不要只用一个绝对值

搞懂单位只是开始，接下来还要找到该填的数值。他调研数周后发现，当时**没有对公众开放的完整数据库**。网上能搜到的表格往往不一致、难以核实，也缺很多场景。于是他花大约一年，随身带着测光表自己采样。

常见测光表分两种：

- **入射式（incident）**，也叫 lux meter：读取落在白色半球传感器上的光，得到的是 illuminance。摄影师会把它放在主体正前方。
- **反射式（reflective）**，也叫 spot meter：测量从表面反射回来的光。现代相机几乎都有内置点测光。

他自己用的是 **MT912**：一种简单的入射式测光表，只采集 illuminance。Lumens 可以去零售商网站查；luminance 更麻烦，专业 spot meter 可能很贵，所以他这部分更多依赖网上数据。

采样之后，他意识到两件关键的事：

1. **光强范围非常大。** 正午晴空可以超过 **100,000 lux**；使用人工照明的室内客厅可能只有大约 **300 lux**。
2. **数字波动很大。** 天气、污染、一天中的时段、季节、地点、周围环境，甚至云的形状，都会影响结果。

因此，给一个场景只准备单个数值没有意义。每一种情景都应该有一个**区间（range）**，再从中迭代，去适应自己的场景。PBL 里真正重要的是事物的**尺度（the scale of things）**。

Unreal 里也有内置测光：**做 PBL 时，HDR Viewmode 是必要的**。它可以用校准方块 / 测光条读取场景的 illuminance 和 luminance，用来校验灯光。这一点在第二集里会展开。

### 曝光必须一起设置

Unreal 的工作方式像真实相机。场景很暗时，可以提高光强，也可以调整曝光。曝光指打到相机传感器上的光量，决定画面看起来有多亮或多暗。

在 Unreal 里可以用光圈、快门和 ISO 手动控制曝光，另外还有一套 **EV100（exposure value）** 系统，他认为更好用。摄影师长期积累了覆盖不同情景的指南，可用来估计合适曝光。他说的 “proper exposure”，只是指比较平衡的设置：尽量保留视觉信息，并避免过曝或欠曝。

---

## 第二集：在 UE5 里落地

第二集会演示理论如何变成实践，以及 PBL **在哪里有效、在哪里不够用**。他的演示依赖自己开发的付费插件 [PBL Database](https://www.fab.com/listings/fb781de3-8366-43d1-8e2c-dde61fc6ec9f)（当时画面页脚为 Version 1.1），但明确说了：**按物理方式打光并不需要插件，仍然可以跟着做**。简介里也提供了一份他在网上找到的[免费数据汇总表](https://docs.google.com/spreadsheets/d/13aK9tJQzl5aTxEnArc9Pefms1e8uzAW467Lu43PutLQ/edit?usp=sharing)。

### 插件怎么帮你取数

插件分成三个页签：**Natural / Artificial / Utilities**。Natural 和 Artificial 的用法相同：先选修饰符（modifiers）和情景，再取出用来校准灯光的数据。数据带有备注、采样时间，以及周围环境的照片或视频。因为影响采样的因素太多，他总是提供**区间而不是单值**，并提醒用户注意变化因素。

取数步骤固定为三步：灯光类型 → 单位 → 地点。都选好之后，再进入匹配的情景。例如要查太阳的值：到 Natural 页签，选 **lux** 和 **Outdoors**，再选天气和时间，并查看他称为 “proof of capture” 的采样依据。

![PBL Database 插件：Natural 页签中按 lux、户外、天气与时段取数](images/04-pbl-database-plugin.jpg)

> 第二集约 00:02:12。这里选的是 Natural、lux、Outdoors，情景为 Clear Sky 与 Early Morning。表格给出 VALUE / MIN / MAX 和 EV100 区间，并列出影响因素与采样时间。画面里的具体数字是该条情景的数据库内容；后面 Lighting Study 01 口述用到的直射阳光区间（9,700–67,900 lux）与此表 MIN / MAX 一致。不要把某一格 VALUE 单独当成「唯一正确答案」。

### 项目设置：只有一项是强制的

为了得到更好的画面，需要相应调整引擎。大部分相关选项在 **Project Settings → Engine → Rendering**。注意：改这些设置会强制重新编译整个项目，可能耗时；如果项目非常看重性能，这套配置不一定理想。

就 PBL 而言，**真正强制的只有一项**：Auto Exposure 设置里的 **Extend default luminance range**。它也在 Rendering 的 Default Settings 里。近几个版本的 Unreal 里，这项默认已勾选并锁定，以免误关；但升级或迁移项目时仍可能出问题，所以最好再确认一次勾选状态。

![Epic 文档中「Extend Default Luminance Range for EV100」的说明与对比](images/05-extend-luminance-range.jpg)

> 第二集约 00:03:35，讲师打开的是 Epic 官方 Auto Exposure 文档。左边是默认的 Min / Max Brightness，右边是开启扩展范围后的 Min / Max EV100。文档说明：若要使用物理准确的光强范围，需要勾选这项，才能用正确的 lux 值，而不把画面爆掉。

另外几条他明确要求或强烈建议的做法：

- 迁移项目时，检查 `DefaultEngine.ini`，对不认识、却可能干扰 PBL 的项多加留意。
- 把 **Allow Static Lighting** 设为 **true**。
- 把默认灯光单位设为 **lumen**，让所有本地光统一用 lumens 而不是 candela。
- 本集主要用到的插件是 **PBL Database** 和 **HDRI Backdrop**（口述为 HDR Backdrop）。

### HDR Viewmode：场景里的两只测光表

在进入具体案例前，先要会用工具。**HDR (Eye Adaptation) Viewmode 是做 PBL 时最重要的帮手**。它的主用途是监视自动曝光，但里面还有两个小方块，作用相当于测光表。入口在视口眼睛（Show）菜单的 **Visualize** 下。

这两个测光表看起来很像，测的却完全不是一回事，对应现实里两种不同设备：

- **Illuminance meter**：采样打到一个表面的光（lux）。
- **Luminance meter**：采样一个表面发出的光（cd/m² / nits）。

理解二者差别，对使用物理值至关重要。后面的练习都会用它们来测量不同灯对场景的贡献。

![HDR Viewmode 中的灰球、Illuminance / Luminance 测光读数和 EV 直方图](images/06-hdr-viewmode-meters.jpg)

> 第一集约 00:08:48。球上同时叠了 Illuminance meter 与 Luminance meter，下方是 EV100 直方图。这一帧的具体 lux / nit 读数并未在第一集口述中作为推荐值读出，这里只用来认界面。

HDR Viewmode 也有限制：两只测光表会抖动，因为它们绑定在不断重新校准的 Auto Exposure 上。按他的经验，**在极端 EV100 下，测光表可能不可靠**。

### Unreal 的限制：物理值并不能直接「原样」进引擎

灯光本身的亮度和它在场景里造成的影响，在 Unreal 里是两件分开的事。这在游戏引擎里很常见，却和现实不符。Epic 后来用 Lumen 让自发光物体也能向周围打出反弹光，但默认情况下你几乎无法控制它——这意味着，自发光会在你已经设好的灯光 Actor 之上**再叠加一份光**。

自发光在 Unreal 里用 cd/m² 表示，通常用 Luminance Meter 来校验，例如天穹、电脑屏幕、LED。真正容易出问题的是自发光灯泡：灯丝极亮、极热，若把真实数值直接当作 emissive intensity，结果可能不稳定、难以预料。

自然光里也有类似的分裂：太阳和天空被拆开了。用测光表在户外采样时，你测到的并不是太阳本身的强度，而是阳光穿过大气和云层之后**到达你这里的剩余部分**，其中还包含整个天空的贡献，并受污染、周围环境等因素影响。

Unreal 里唯一在模拟这套过程的，是 **Sky Atmosphere**。使用它时，太阳强度由太阳旋转和大气参数驱动，你**不应该再改平行光强度**。按 Epic 文档，应把它设为 **120,000 lux**。这个值来自太阳常数：可以理解为阳光进入大气层之前的功率。

但 Sky Atmosphere 的代价是：你会失去对阳光颜色、强度以及天空亮度的控制。天空是周围最重要、也最大的光源之一，它在强度和颜色上的多样性，对有冲击力的灯光至关重要。Arthur 更喜欢用 HDRI，也不太喜欢 Sky Atmosphere 和体积云的外观。虽然二者可以结合，但并不完美，而且会损失 HDRI 对间接光的影响。他的取向是做出最好看的画面，所以通常选择更简单的 HDRI 工作流——**不一定最物理精确，但对他有效**。

---

## 关键流程（按步骤做）

下面把两集串成一条可跟随的流程。前半是通用准备，后半是第二集里的便利店示例和四则 Lighting Study。四则研究都使用 BMS: Tokyo Back Alleys 包；他说用 Path Tracer 做了实验，但内容对 Deferred 同样成立。参考来自电影、游戏、CG，以及他在日本拍的照片——**一定要有未经大改的实拍，才能感觉到真实世界的光是怎么走的**。

### 第 1 步：统一单位，再开始填数字

先理解 candela、lumen、lux、cd/m² 的差别，以及它们在 Unreal 里分别给谁用。本地光尽量统一到 lumens；太阳用的平行光用 lux；自发光和天空用 cd/m²。

### 第 2 步：按「类型 → 单位 → 地点 → 情景」取区间

不要只搜一个绝对值。人工光室内通常需要两样数据：灯具本身的 lumen，以及同类场景的整体 illuminance（lux）。自然光则按天气、时段、是否户外等缩小范围，并查看采样环境（proof of capture），再决定取区间的哪一端。

### 第 3 步：检查项目设置

确认 **Extend default luminance range** 已勾选；把 **Allow Static Lighting** 设为 true；默认灯光单位设为 lumen。迁移项目时看一眼 `DefaultEngine.ini`。

### 第 4 步：打开 HDR Viewmode，用灰球采样

在 Show → Visualize 里打开 HDR (Eye Adaptation)。用插件快捷方式或手动放置灰球，分别读 illuminance 和 luminance。读数会抖动，把它当作「落在哪个区间」的依据，而不是追到某一个整数。

### 第 5 步：先做一个人工光室内例（便利店）

这一段出现在第二集的 HDR Viewmode 章节（约 00:05:24–00:10:07），还不是后面的 Lighting Study 01。场景是一家日式便利店，主光源是天花板上的荧光灯管。

他通常会把静态网格和灯光 Actor 打进蓝图，尤其是灯很多的时候，改一处就能全部更新。如果性能预算允许，他会让光源形状贴近灯具网格；对于灯管，调整 Point Light 的 Source Radius 和 Source Length 即可。

取数：

- 在 Artificial 下，用 lumen 修饰符找到 Household, Fluorescent & CFL。这类灯常见区间是 **500–5,000 lm**，平均值 **2,000 lm**，也可以查看色温范围和外部链接。他先把所有灯管设为 **2,000 lm**。
- 改光强时，曝光会跟着自动适应。自动曝光对游戏很有用，但电影感制作需要完整控制。很多教程会让人把 MinEV100 和 MaxEV100 都设成 1；他会做类似的事，**但不用 1 这个值**。因为 EV100 = 1 对应的是现实里的蓝调时刻（blue hour），用在明亮的室内会彻底过曝。人工室内比较合理的范围是 **EV100 = 5 到 7**。勾选 PPV 的 Unbound，把曝光设进这个区间，画面会合适得多。
- 再用 lux 修饰符看 Shop / Store。他有 Local Shop 和 Supermarket 两个样本，场景并不完全相同，于是取二者的共同区间。根据区间和采样位置，场景 illuminance 应落在 **80–1,600 lux**。

![在便利店场景中放置灰球，用 HDR Viewmode 读取 illuminance](images/07-store-greyball-sampling.jpg)

> 第二集约 00:09:18。视口里是 `PBL_GreyBall`，并打开了 HDR Viewmode。讲师把 Illuminance meter 的说明和读数放大，方便看清。测光表会抖动，所以静帧上的数字不必和口述的 1,550 lux 完全一致；这一步的目的是确认读数落在商店区间的高端。

他先读到约 **1,550 lux**（区间高端），于是减灯、把剩下的灯沿货架过道布置，来到约 **1,000 lux**，仍觉得灯管偏强。参考里每盏灯是一根灯管，场景里是两根，于是把强度再除以 2，最后在测光表上得到约 **550 lux**，他认为可以用。也可以再用建筑照明标准做交叉检查（这类文件通常是专业且收费的，但网上能找到针对具体场景或更一般的摘录）。最后再按口味微调色温、Indirect Light Intensity 和 Exposure Compensation。

### 第 6 步：Lighting Study 01 — 清晨侧窗的暖色自然光

官方章节从 00:13:52 开始。因为这个资源包里的店铺多在一楼、层高较低，他选择**低角度的清晨阳光**作为唯一光源，模拟从侧窗进来的暖色自然光。需要的 Actor 很少：一盏平行光和一个 PPV。

取数：Natural、lux，假设晴空且已过日出。直射阳光的区间是 **9,700–67,900 lux**。差异来自描述里列出的变化因素，尤其是采样角度。查看采样依据后，他决定取**区间高端**，因为那是测光表充分接到直射阳光时的值。把 PPV 设为 Unbound 后，可在插件的 Edit 区试不同光强和曝光。平行光先设为最大样本，再用 HDR Viewmode 校验：场景里只有这一盏灯时，到达灰球的光几乎等于太阳强度。

部分样本还带推荐 EV100，可与工具栏里的 EV CheatSheet 对照。这个场景介于夜与日之间，肯定不低于 11、也不高于 14。因为取了高样本，他先把基础 EV 设为 **13**。这时店铺外部曝光合适，但进去以后太暗——原因包括材质响应、间接光不足，以及阳光穿过半透明布料后的扩散。表格只是指南，多数时候不会有和你完全一样的情景，需要按场景改。

此外，曝光平衡只是第一步。像摄影师一样，你还要决定为高光还是为阴影曝光。这里他希望阳光看起来很亮，于是把 EV 改到 **10**。色温设为 **3,500 K**：要暖，但又不能太橙，因为这时只是日出之后不久。最后加一点点体积雾，给室外更多层次，并让窗边出现变化。

![Study 01：清晨侧窗暖光打在室内灶台上的效果](images/08-study01-morning-window.jpg)

> 第二集约 00:17:10。同一帧的插件 Edit 区里，可以看到平行光被设到区间最大值、PPV 为 EV100 = 10，与口述一致。

### 第 7 步：Lighting Study 02 — 晴朗午后的 HDRI

从 00:17:23 起，目标是 sunny afternoon，首先需要一张合适的 HDRI。他很推荐 [locationtextures.com](https://locationtextures.com/panoramas/free-panoramas/)：有大量可免费下载、供非商业使用的 HDRI，而且每张都带采样时间和地点。本则研究使用 [Sunny Cloud 8489](https://locationtextures.com/panoramas/sunny-clouds-8489-30k-hdri/?search=8489)，拍摄于 **2019 年 8 月 1 日**。

有了时间和地点，他会到 [timeanddate.com](https://www.timeanddate.com/sun/uk/london?month=8&year=2019) 查当天太阳高度。当天英国时间 **下午 4:26**，太阳高度为 **39°**。他建数据库时也用这个网站，把每天从 Dawn 到 Dusk 分段；由此判断这张 HDRI 属于 **Early Afternoon**。

场景需要太阳、PPV，以及天空球。他多数时候用 **HDRI Backdrop**：选天空图、加大穹顶、降低地面、再调天空强度，很快就能搭好。

天空强度比较难定：公开的 luminance 数据少（部分因为需要昂贵的 spot meter）；而且 HDRI 本身动态范围很宽，地平线、云和太阳的读数完全不同，最后很可能还是要靠眼睛微调。他在 Natural 页签选 **cd/m²** 和 Sky。若对 Clear Sky、又去匹配画面里的蓝色部分，这条样本其实采自地平线；而他的天空在太阳周围和地平线有大量扩散，于是改用 **White Illuminated Cloud** 做参考，把 HDRI Backdrop 的强度加到亮度测光表在云上读出相近的值。

为了让太阳位置和 HDRI 对齐，他会临时放一个 Sky Atmosphere 来看太阳该在哪，对好后**务必删掉** Sky Atmosphere。太阳的 lux 数据用「A few clouds + Early Afternoon」来取。区间很宽，但较低的值采自森林；这里太阳没有被云挡住，所以他试 **75,000 lux**。EV 区间同样宽，对照 CheatSheet 后需要大约 **EV 13 或 14**，先从 13 做底，再用 Exposure Compensation 微调。最后同样微调色温，并加一点很轻的 Exponential Fog。

![Study 02：晴朗午后，巷道建筑与明亮天空](images/09-study02-sunny-afternoon.jpg)

> 第二集约 00:20:40。调完 HDRI、太阳位置和基础曝光之后，从街面抬头看建筑与天空。

### 第 8 步：Lighting Study 03 — 不用 HDRI Backdrop 的日落

从 00:20:47 起。HDRI Backdrop 并非永远可靠：例如用 Path Tracer 时，Epic 建议寻找替代方案；他自己在 Sequencer 里也遇到过问题。于是改用手工天空球。

做法：从引擎目录拖入 **`Sphere_inversenormals`**，缩放到 **15,000**，并在 Details 里关闭投射阴影。天空材质的 Shading Model 设为 **Unlit**，勾选 **isSky**；用 Texture Sample Parameter Cube 乘一个标量参数来控制强度。其余 UV 处理他是从 HDRI Backdrop 的主材质里「抄」来的，可以打开该蓝图找到主材质。这样就能控制 HDRI 的方位。最后还要放一盏 **Skylight** 来发出天空的间接光。因为没有 Sky Atmosphere，**每次改灯光后都要 Recapture Skylight**。

本则使用 Dramatic Sunset 2155 HDRI，拍摄于日落前 25 分钟。导入并接到天空材质后，放置平行光和勾了 Unbound 的 PPV，同步太阳与 HDRI，再校准天空强度。

这一次他没有沿用上一则的 luminance 数据：Stormy Sunset 的天空值差异太大，改用 illuminance 来评估天空对场景的影响。日落类样本里，没有一条是直射阳光。阴天天空给出的区间是 **50–600 lux**；他后来找到一段和这张 HDRI 非常像的实拍，读数在 **150–270 lux**。那段天空里太阳已经落下，所以可以把天空材质强度再略推高。强度设到 **300** 时，测光表读到 **380 lux**，他认为可以作为起点。

还要理解：日出日落前后几分钟，到达地面的 illuminance 可以从数万降到数百，推荐 EV100 也会很快变。他通常先记住晴天、夜晚、室内等大概区间，再往下微调。这里先把 EV100 设为 **6**，建筑曝光相对平衡，但希望太阳能穿过云层，天空也丢失了很多细节。于是继续提高曝光，到 **EV100 = 9** 时，HDRI 看起来更连贯，对场景的影响也更自然。

太阳还需要一个值。因为没有直射阳光的日落样本，这里只能估计。他找到的最接近值是一条 **49.3k lux** 的傍晚样本，于是从 **50k** 起往下减，直到满意。最后再调阴影和太阳色温。

![Study 03：多云日落，阳光打在巷道立面上](images/10-study03-sunset-alley.jpg)

> 第二集约 00:20:59。这一则的完成气氛：阳光从侧面打亮墙面，天空是多云的日落。

### 第 9 步：Lighting Study 04 — 反过来，从照片的曝光倒推

从 00:24:42 起。前面都是先找灯光数据，再适配曝光；这一则做相反的事。这是他在日本拍的一张照片。他不太满意构图，但喜欢光，以及阴影如何框住主体。他想在 Unreal 里复现，却没有天空信息。好在照片是 RAW，可以读出拍摄日期、时间和相机参数，从而估计曝光，再把太阳调到和参考相近。

![Study 04 的实拍参考：硬边阴影切过巷道](images/11-study04-photo-reference.jpg)

> 第二集约 00:25:00。这是讲师自己在日本拍的 RAW 照片，也是这一则研究的出发点。

有两种做法。

第一种：把相机参数换算成 EV100。插件 Utilities 页签里有转换工具。他的快门是 **50**、光圈是 **14**，但这两个值对那台相机是特定组合，下拉菜单里没有完全相同的选项。于是用最接近的组合来估计：**60 和 16 得到 EV100 = 14**，**30 和 11 得到 EV100 = 12**，因此假定 **EV100 = 13**。

第二种：让这些相机参数直接驱动曝光。这样能得到和参考完全相同的曝光，但对景深的控制会变少。做法是把 Post Process Volume 的 **Metering Mode 设为 Manual**；此后 Exposure 区的改动不再影响画面，必须到 Camera 区改设置。

还可以用拍摄日期在 timeanddate 上查太阳高度。当天太阳已经相当高，拍摄时间刚好落在 early morning 和 late morning 的分界线上。先用这些数字开始，再调到合适。

最后还要处理间接光。参考照片右侧的反弹光很蓝——不一定是天空造成的，也可能是附近另一栋楼——但他仍然需要用天穹把这些阴影补亮一些。

![Study 04：在引擎里复现参考照片的阳光与阴影](images/12-study04-engine-match.jpg)

> 第二集约 00:26:22。引擎里的侧街：硬边阳光切过路面，阴影很重。这是「先锁定曝光、再调太阳」之后的状态，不是和参考照片逐像素对位的最终精修。

---

## 他在结尾里强调的态度

Unreal 和所有游戏引擎一样，靠近似来模拟现实。使用物理数据时，必须清楚工具和模型的漏洞。数值离开上下文本身没有意义；按物理方式打光远谈不上精确，**追求完美精度是陷阱**。更重要的是：物理上正确、曝光也平衡，并不等于画面好看。但它会是一个技术上可靠的底子，供你再做创造性的迭代。

如果只从这支视频带走一件事，那就是：**学习来自实验**。理解各部分如何咬合，才能做出有意识的决定。自己拍照并尝试复现灯光，买一只便宜的测光表、采集自己的数据——这样才是真正在学。

---

## 视频中明确出现、已核对的数值

只列出讲师口述，或画面写出且已与讲解核对过的内容。静帧上未口授的抖动读数，不当作配方。

| 内容 | 数值 | 出处 |
| --- | --- | --- |
| Unreal 平行光默认强度 | 10 lux | 第一集口述 |
| Unreal 本地光默认强度 | 8 candela | 第一集口述 |
| 单位换算 | 1 lm = 1 cd·sr；1 lux = 1 lm/m² = 1 cd·sr/m²；1 nit = 1 cd/m² | 第一集画面 / 讲解 |
| 正午晴空 illuminance | 可超过 100,000 lux | 第一集口述 |
| 人工照明室内客厅 illuminance | 大约 300 lux | 第一集口述 |
| 他使用的测光表 | MT912（入射式，只测 illuminance） | 第一集口述 |
| Sky Atmosphere 下的平行光（按 Epic 文档） | 120,000 lux（来自太阳常数） | 第二集口述 |
| 荧光灯管常见区间 / 平均值 | 500–5,000 lm，平均 2,000 lm | 第二集口述 |
| 人工室内较合理的 EV100 | 5–7（不要用 EV100 = 1） | 第二集口述 |
| 商店类场景 illuminance 参考区间 | 80–1,600 lux | 第二集口述 |
| 便利店校准过程（口述） | 约 1,550 lux → 约 1,000 lux → 强度再除以 2 后约 550 lux | 第二集口述 |
| Study 01 直射阳光区间 | 9,700–67,900 lux；取高端；先 EV 13，再改为 EV 10；色温 3,500 K | 第二集口述 |
| Study 02 HDRI 与太阳位置 | Sunny Cloud 8489，2019-08-01；英国时间 16:26，太阳高度 39° | 第二集口述 |
| Study 02 太阳强度与曝光 | 试 75,000 lux；EV 先用 13（也可 14） | 第二集口述 |
| Study 03 天空球 | `Sphere_inversenormals`，缩放 15,000，关闭投射阴影 | 第二集口述 |
| Study 03 阴天 / 类 HDRI 实拍 illuminance | 表格区间 50–600 lux；相近实拍 150–270 lux；天空强度 300 时测到 380 lux | 第二集口述 |
| Study 03 曝光与太阳 | 先 EV100 = 6，再提到 9；太阳从 50k lux 起往下减（最接近样本 49.3k lux） | 第二集口述 |
| Study 04 相机参数与 EV 估计 | 快门 50、光圈 14；60 + 16 → EV100 = 14；30 + 11 → EV100 = 12；假定 EV100 = 13 | 第二集口述 |

---

## 官方简介里的主要资源

插件与数据：

- PBL Database（Fab）：https://www.fab.com/listings/fb781de3-8366-43d1-8e2c-dde61fc6ec9f
- 外部来源的公开数据表：https://docs.google.com/spreadsheets/d/13aK9tJQzl5aTxEnArc9Pefms1e8uzAW467Lu43PutLQ/edit?usp=sharing

Epic 文档：

- [Auto Exposure](https://dev.epicgames.com/documentation/unreal-engine/auto-exposure-in-unreal-engine)
- [Physical Lighting Units](https://dev.epicgames.com/documentation/unreal-engine/using-physical-lighting-units-in-unreal-engine)
- [Sky Atmosphere](https://dev.epicgames.com/documentation/unreal-engine/sky-atmosphere-component-in-unreal-engine)
- [HDRI Backdrop](https://dev.epicgames.com/documentation/unreal-engine/hdri-backdrop-visualization-tool-in-unreal-engine)
- [Path Tracer](https://dev.epicgames.com/documentation/unreal-engine/path-tracer-in-unreal-engine)

建筑照明与 HDRI / 太阳位置：

- DIN EN 12464-1（室内工作场所照明）等标准，以及简介中列出的网上摘录
- [Location Textures 免费全景](https://locationtextures.com/panoramas/free-panoramas/)
- [Sunny Clouds 8489](https://locationtextures.com/panoramas/sunny-clouds-8489-30k-hdri/?search=8489)
- [Time and Date：伦敦 2019 年 8 月的太阳位置](https://www.timeanddate.com/sun/uk/london?month=8&year=2019)
- [BMS: Tokyo Back Alleys](https://www.bigmediumsmall.com/tokyo-back-alley)

作者主页： [arthurtasquin.com](https://arthurtasquin.com/) · [ArtStation](https://www.artstation.com/arthurtasquin)

---

## 说明

本文是学习笔记，不是原作者教程的替代，也不是插件说明书。完整讲解、语气和演示过程以 YouTube 原片为准。PBL Database 是作者的付费插件；按物理方式打光并不强制购买。

配图是从官方视频中截取的静帧，仅用于对照步骤和效果。请勿把完整成片重新上传或当作自己的素材分发。转载或商用请遵守原作者和 YouTube 的许可。场景资产来自 BMS: Tokyo Back Alleys，HDRI 来自 Location Textures 等原片中标明的来源。
