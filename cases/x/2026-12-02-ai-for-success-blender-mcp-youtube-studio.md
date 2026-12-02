---
title: 用 Blender MCP 搭真实进深的室内演播室
source_url: https://x.com/ai_for_success/status/2127795005586845900
source_label: 原帖
author: Ashutosh / AI for Success（@ai_for_success）
published: '2026-12-02'
collected: '2026-12-02'
collected_from: X 建模帖助手「今晚的 3D 建模帖整理」2026-12-02 晚间第 2 条
summary: 用 Gemini 4 Neon + Google Antigravity + Blender MCP，在 Blender 里建出整间摄影棚，再站在它前面拍。
use_cases: 室内建筑场景，让房间看起来像真房间而不是渲染图。Blender MCP 也可以接到 Codex 工作流里。
tags:
- Blender
- MCP
- 室内
- 场景
- 工作流
group: x
slug: 2026-12-02-ai-for-success-blender-mcp-youtube-studio
timezone: Asia/Shanghai
---

# 用 Blender MCP 搭真实进深的室内演播室

**一句话要点：** 用 Gemini 4 Neon + Google Antigravity + Blender MCP，在 Blender 里建出整间摄影棚，再站在它前面拍。

## 来源信息

- **来源链接：** [原帖](https://x.com/ai_for_success/status/2127795005586845900)
- **相关链接：** [同日讲解帖](https://x.com/ai_for_success/status/2127936310212219221)
- **相关链接：** [Blender MCP 3D YouTube Studio](https://ashutoshai.com/showcase/guides/blender-mcp-3d-youtube-studio)（约 17 分钟，后几章需邮箱解锁）
- **作者：** Ashutosh / AI for Success（@ai_for_success）
- **发布日期：** 整理未给出确切发布日，YAML published 使用收录日（Asia/Shanghai）
- **收录日期：** 2026-12-02（Asia/Shanghai）
- **收录来自：** X 建模帖助手「今晚的 3D 建模帖整理」2026-12-02 晚间第 2 条
- **适用场景：** 室内建筑场景，让房间看起来像真房间而不是渲染图。Blender MCP 也可以接到 Codex 工作流里。
- **标签：** `Blender` · `MCP` · `室内` · `场景` · `工作流`

## 版权与出处

本文整理自作者的公开内容，仅供学习与参考，**不是本仓库作者的原创作品**。转载、改编或商用请遵守原作者和平台的许可；完整原文以源链接为准。

## 可复制的提示词或关键步骤

主帖与同日讲解帖并成这一条。`source_url` 用主帖。公开指南约 17 分钟，后几章需邮箱解锁。下面只抄整理已写出的公开要点。

```text
- 五层进深（约 6–7 m 视线）：主体区 1.0–1.4 m；前景左右锚点（木格栅/灯/植物）2.2–3.6 m；头后方约 1 m 宽的哑光平静墙 4.0–4.8 m，不要把亮缝或书脊放在耳朵后面；墙后还要再露一层过道/凹龛 4.8–7.0 m；体积雾只包室内，`volume_bounces = 0`。
- 一套 master `.blend` 非破坏切换暖木色和冷炭灰两套光，几何和 32-bit OpenEXR 深度图共用。
- 五台相机，含 9:16 竖版；Blender 5.2 里竖版要设 `sensor_fit=VERTICAL`，不要用 `AUTO`（否则会像长焦）。深度走 `scene.compositing_node_group` 出针孔 Z-depth，避免背景看上去是贴上去的。
- 材质用 Poly Haven / AmbientCG 的 CC0 4K PBR；用 Object Info 打散木纹平铺，边做微倒角吃高光。
```

## 备注

- 整理未给出确切发布日。文件名以及 YAML 的 `published`、`collected` 使用收录日 2026-12-02，不把收录日写成原帖发布时间。
- 同日讲解帖是 https://x.com/ai_for_success/status/2127936310212219221 ，写在来源信息里，不另立案例。
- 公开指南后几章需邮箱解锁。本条只抄整理里已经写出的公开要点，没有补写未解锁章节。
