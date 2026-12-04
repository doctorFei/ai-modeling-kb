---
title: 开源 3D 城市沙盘创作 Skill（Codex + Blender MCP）
source_url: https://www.bilibili.com/video/BV13tkpzrEV8/
source_label: B站视频
author: Kyrie的AI实验室
published: '2026-12-04'
collected: '2026-12-04'
collected_from: B站视频分析助手「今日 B 站建模流程整理（2026-12-04）」第 1 条
summary: 把 city-sandbox 克隆到 .agents/skills/city-sandbox，在新的 Codex 会话输入 $city-sandbox。制作顺序是选区取数（OSM）、街区白模、试做一座地标、精模回填、整城美术，再交付可双击打开的 HTML。原片是成片与制作片段展示，未见逐步口播。
use_cases: 在本机 Blender 已能被 Agent 操作、并备好两张地标参考图时，用 $city-sandbox 做一座可旋转、缩放、切换昼夜并回到全景的 HTML 城市沙盘。
tags:
- Codex
- Blender
- MCP
- 城市生成
- 场景
- 提示词
group: bilibili
slug: 2026-12-04-kyrie-city-sandbox-blender-mcp
timezone: Asia/Shanghai
---

# 开源 3D 城市沙盘创作 Skill（Codex + Blender MCP）

**一句话要点：** 把 city-sandbox 克隆到 .agents/skills/city-sandbox，在新的 Codex 会话输入 $city-sandbox。制作顺序是选区取数（OSM）、街区白模、试做一座地标、精模回填、整城美术，再交付可双击打开的 HTML。原片是成片与制作片段展示，未见逐步口播。

## 来源信息

- **来源链接：** [B站视频](https://www.bilibili.com/video/BV13tkpzrEV8/)
- **相关链接：** [city-sandbox（MIT）](https://github.com/Kyrie11123/city-sandbox)
- **相关链接：** [prompts/creation-prompts.md](https://github.com/Kyrie11123/city-sandbox/blob/main/prompts/creation-prompts.md)
- **作者：** Kyrie的AI实验室
- **发布日期：** 2026-12-04（Asia/Shanghai）
- **收录日期：** 2026-12-04（Asia/Shanghai）
- **收录来自：** B站视频分析助手「今日 B 站建模流程整理（2026-12-04）」第 1 条
- **适用场景：** 在本机 Blender 已能被 Agent 操作、并备好两张地标参考图时，用 $city-sandbox 做一座可旋转、缩放、切换昼夜并回到全景的 HTML 城市沙盘。
- **标签：** `Codex` · `Blender` · `MCP` · `城市生成` · `场景` · `提示词`

## 版权与出处

本文整理自作者的公开内容，仅供学习与参考，**不是本仓库作者的原创作品**。转载、改编或商用请遵守原作者和平台的许可；完整原文以源链接为准。city-sandbox 仓库为 MIT 许可。

## 可复制的提示词或关键步骤

B站视频分析助手的整理写明：原片本身是深圳南山等地沙盘的成片与制作片段展示，未见官方字幕，也没有逐步操作口播。52 秒，2026-12-04 18:30（北京时间）发布。可复用方法来自官方简介指向的开源仓库。下面按整理原文抄录安装命令、ZIP 安装说明、第一次提问、六步顺序和已抄出的分阶段提示词。不编造 SKILL.md 全文、未出现在整理里的提示词，或 Blender MCP 的具体安装步骤。

简介原话：「上一期深圳·南山的城市沙盘吸引了不少朋友的关注，本期我就将创作流程Skill开源，Github搜索city-sandbox即可安装」

安装（README 原文）：

```sh
git clone https://github.com/Kyrie11123/city-sandbox.git .agents/skills/city-sandbox
```

或在仓库页选择 Code → Download ZIP，将解压后直接包含 `SKILL.md` 的文件夹改名为 `city-sandbox`，放进目标项目的 `.agents/skills/`。安装后应能找到 `.agents/skills/city-sandbox/SKILL.md`。在该项目打开一个新的 Codex 会话，输入 `$city-sandbox` 即可选择。

准备建模工具和参考图（README 归纳）：

1. 本机安装 Blender，并安装、连接适配你的 Agent 的 Blender MCP。打开一个新 Blender 工程，让 Agent 读取当前场景、创建一个 1 米参照物并回读尺寸，确认它能操作你的 Blender。
2. 为第一座地标准备两张看得清轮廓的参考图，例如正面和街角的实拍；也可以使用有权使用的照片、图纸，或即梦、火山方舟 Seedream 等。

第一次可以这样问（README 原文）：

```text
使用 $city-sandbox，帮我做广州越秀区中山纪念堂周边的三维沙盘。我有两张自己拍的照片，一张正面、一张侧面。先做纪念堂和附近两个路口，让我看一圈地标的独立环绕，再看它放回街区后的样子。最后交付可以在我的电脑上双击打开的 HTML，我希望能旋转、缩放、切换昼夜并回到全景。
```

制作顺序（`SKILL.md`）：1 选区取数（OSM）→ 2 街区白模 → 3 试做一座地标 → 4 精模回填 → 5 整城美术 → 6 HTML 交付。

分阶段创作提示词见仓库 [`prompts/creation-prompts.md`](https://github.com/Kyrie11123/city-sandbox/blob/main/prompts/creation-prompts.md)，方括号换成自己的城市与素材。核心几段原文如下：

```text
使用 city-sandbox，在我的新项目中制作[城市／街区]的可交互 HTML 沙盘。目标观众是[文旅观众／汇报听众／市民]。优先让人看懂[街巷与山脊／广场与地标／河道与老城]的关系。先找 OSM 数据，写清范围、日期和楼高可信度，做出能对照真实路口的 Blender 白模。选[地标或让 Agent 推荐]试做，先把独立环绕和回填街区的画面给我，再扩展余下地标。网页需要[双击离线／本地服务]，目标设备是[设备]。
```

```text
地标是[全名、位置、年代]。请以[资料编号]为依据，锁定[屋脊、开口、台基或悬挑]。输出相同比例、相同朝向约定、同一地面线的正侧立面，第三张选能看清[尚未解决的空间关系]的屋顶或侧后视图。画面边缘保留完整轮廓，使用均匀中性光。单张图的细节要达到能数清[关键构件]的程度。分别交付可解码原图，逐张说明证据和推定范围。如各视图窗数或层线冲突，指出冲突并只返修该张。
```

```text
对照[参考编号]的实景，把[建筑]拆成决定轮廓的体块、影响镂空和侧视的构件、近景表面细节。先按相同相机比轮廓，再分别处理[石材、瓦、玻璃、涂层等]；请用相应部位的实景解释用色、粗糙度和反射。用白天中性光和夜景各渲一张近景，并展示从正面绕到侧面的实际模型。将无法核实的背面写在工作卡中。
```

```text
地标对应[底图 ID]，理应落在[地面／台基／平台]。检查重复占位，把入口、角点和支脚到该承托面的高差记下来。用移动镜头检验建筑与相邻道路的交界。再比较[三种街区或楼型]，每种从当地真实建筑提取一个屋顶、一个立面节奏与一套材料特征，输出同机位昼夜对照。
```

```text
为[城市]安排一段从[起点]沿[街道／地形]传播的灯光秀，全城建筑按各自立面构造参与，保留居住街区的基础窗光。相同机位截取起势、传播、回落三个时刻。[按地貌选湖浪、沿岸浪组或鸟群迁飞。] 网页初始视角要看清[两处空间关系]。请实际测试旋转、缩放、定位、昼夜和恢复全景，给我可打开的 HTML、对应工程、可复查的网页画面与实测范围。
```

## 备注

- 原片本身是成片与制作片段展示，未见官方字幕，也没有逐步操作口播；可复用方法来自官方简介指向的开源仓库。
- 没有编造 SKILL.md 全文、未出现在整理里的提示词，或 Blender MCP 的具体安装步骤。
- 视频可免费观看，整理写明未见付费墙。
