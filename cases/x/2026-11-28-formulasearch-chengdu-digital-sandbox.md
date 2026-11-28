---
title: 用公开地理数据复刻成都中心城区数字孪生沙盘（公开流程 + Codex 任务书）
source_url: https://x.com/Formulasearch/status/2125505245614891124
source_label: 原帖
author: 阿哲Phil（@Formulasearch）
published: null
collected: '2026-11-28'
collected_from: X 助手根据公开流程整理，并写成可粘贴给 Codex 的总任务书
summary: 原作是 Fable + Opus / Astra 的公开城市沙盘流程：拉公开地理数据、校准楼高、搭白膜、精做地标、夜景和交互。源码和原文提示词未公开；X
  助手据此写了一份分阶段 Codex 任务书。
use_cases: 城市白膜、数字沙盘、地标级场景：先用真实路网和轮廓搭底座，地标单独精做，一次只改一件，并用同一帧新旧对照验收。不要指望一条提示得到原作成品。
tags:
- 城市生成
- 数字沙盘
- Three.js
- Codex
- 白膜
- 地理数据
group: x
slug: 2026-11-28-formulasearch-chengdu-digital-sandbox
timezone: Asia/Shanghai
cover: preview/media/2026-11-28-formulasearch-chengdu-digital-sandbox/cover.jpg
images:
  - preview/media/2026-11-28-formulasearch-chengdu-digital-sandbox/cover.jpg
video: preview/media/2026-11-28-formulasearch-chengdu-digital-sandbox/video.mp4
---

# 用公开地理数据复刻成都中心城区数字孪生沙盘（公开流程 + Codex 任务书）

**一句话要点：** 原作是 Fable + Opus / Astra 的公开城市沙盘流程：拉公开地理数据、校准楼高、搭白膜、精做地标、夜景和交互。源码和原文提示词未公开；X 助手据此写了一份分阶段 Codex 任务书。

## 来源信息

- **来源链接：** [原帖](https://x.com/Formulasearch/status/2125505245614891124)
- **相关链接：** [在线演示（需 WebGL 2，作者建议用电脑）](https://digital-twin-sandbox.pages.dev/)
- **相关链接：** [本库收录的 Codex 总任务书](../../references/chengdu-codex-brief.md)
- **作者：** 阿哲Phil（@Formulasearch）
- **发布日期：** 未在整理记录中核对
- **收录日期：** 2026-11-28（Asia/Shanghai）
- **收录来自：** X 助手根据公开流程整理，并写成可粘贴给 Codex 的总任务书
- **适用场景：** 城市白膜、数字沙盘、地标级场景：先用真实路网和轮廓搭底座，地标单独精做，一次只改一件，并用同一帧新旧对照验收。不要指望一条提示得到原作成品。
- **标签：** `城市生成` · `数字沙盘` · `Three.js` · `Codex` · `白膜` · `地理数据`

## 版权与出处

本文整理自作者的公开内容，仅供学习与参考，**不是本仓库作者的原创作品**。转载、改编或商用请遵守原作者和平台的许可；完整原文以源链接为准。

## 可复制的提示词或关键步骤

X 助手核对后写明：**原作者没有公开源码、原文提示词或楼高校准公式**。原作是 Fable 编排、Opus + Astra 调研建模，不是 Codex 实测。可以跟做的是同一条公开流水线，而不是把演示包当成开源工程拷走。

公开流程（据 X 助手整理）：

1. 拉公开地理数据（任务书指定需遵守 OSM、CMAB、CNBH-10m 等许可与署名）。
2. 校准楼高，并为每一栋楼标记高度来源，禁止编造缺失楼高。
3. 先搭白膜底座，通过验收后再精做地标。
4. 建构件库，补贴图和夜景。
5. 再做交互与验收。普通楼靠程序挤出；地标单独精做。一次只改一件，并用同一帧新旧对照验收。

任务书里写明的几条硬约束（摘录，不是原作者提示词）：

- 参考演示必须反复对照：https://digital-twin-sandbox.pages.dev/
- 坐标系：局部米制，1 个场景单位 = 10 米，原点在天府广场附近；核心区 bbox 先用 `30.632, 104.02, 30.692, 104.105`
- 技术栈按原作公开方案：Python + Node.js 处理数据，Three.js 渲染，打成可离线打开的静态包，并用无头浏览器自动出图做回归
- 预计墙钟 40 到 60 小时，分阶段落盘和验收，不要为赶工跳过校准、地标审查、夜景检查或截图回归

完整、可整份粘贴给 Codex 的任务书见本库 [`references/chengdu-codex-brief.md`](../../references/chengdu-codex-brief.md)。那是助手根据公开流程写的衍生文档，文首已注明这一点。

## 备注

- 效果标准是对照参考演示做功能与观感验收，不是像素级或网格级一模一样。
- 不要把评论区其他人的仓库当成原作源码。
- 原帖精确发布时间在本批未再核对，请以原帖页面为准。
