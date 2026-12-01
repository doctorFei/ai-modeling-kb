---
title: 一张参考图：Codex 用 Tripo Studio MCP 出资产并在 Blender 里拼场景
source_url: https://x.com/tripoai/status/2127417373447831842
source_label: 原帖
author: Tripo（@tripoai）
published: '2026-12-01'
collected: '2026-12-01'
collected_from: X 建模帖助手「今晚的 3D 建模帖整理」2026-12-01 第 2 条
summary: 一张参考图加一条提示词，生成约 8 个带贴图 3D 资产，再由 Codex 调用 Tripo Studio MCP 生成、Blender MCP 组装并做多视图检查。
use_cases: 室内静物、桌面、多物件参考图还原成可编辑 Blender 场景。
tags:
- Tripo
- Blender
- MCP
- Codex
- 场景
group: x
slug: 2026-12-01-tripoai-codex-studio-mcp-scene-assembly
timezone: Asia/Shanghai
---

# 一张参考图：Codex 用 Tripo Studio MCP 出资产并在 Blender 里拼场景

**一句话要点：** 一张参考图加一条提示词，生成约 8 个带贴图 3D 资产，再由 Codex 调用 Tripo Studio MCP 生成、Blender MCP 组装并做多视图检查。

## 来源信息

- **来源链接：** [原帖](https://x.com/tripoai/status/2127417373447831842)
- **相关链接：** [官方教程](https://www.tripo3d.ai/tutorials/codex-tripo-studio-mcp)
- **相关链接：** [安装页](https://studio.tripo3d.ai/mcp)
- **相关链接：** [Tripo-Developer/Tripo-Studio-MCP](https://github.com/Tripo-Developer/Tripo-Studio-MCP)
- **相关链接：** [ahujasid/mcp-for-blender](https://github.com/ahujasid/mcp-for-blender)
- **作者：** Tripo（@tripoai）
- **发布日期：** 整理未给出确切发布日；YAML `published` 使用收录日 2026-12-01（Asia/Shanghai）
- **收录日期：** 2026-12-01（Asia/Shanghai）
- **收录来自：** X 建模帖助手「今晚的 3D 建模帖整理」2026-12-01 第 2 条
- **适用场景：** 室内静物、桌面、多物件参考图还原成可编辑 Blender 场景。
- **标签：** `Tripo` · `Blender` · `MCP` · `Codex` · `场景`

## 版权与出处

本文整理自作者的公开内容，仅供学习与参考，**不是本仓库作者的原创作品**。转载、改编或商用请遵守原作者和平台的许可；完整原文以源链接为准。完整步骤在[官方教程](https://www.tripo3d.ai/tutorials/codex-tripo-studio-mcp)。

## 可复制的提示词或关键步骤

一张参考图加一条提示词，生成约 8 个带贴图 3D 资产，再由 Codex 调用 Tripo Studio MCP 生成、Blender MCP 组装并做多视图检查。

需要：Tripo Studio 账号和积分、Codex、已接通的 Blender MCP（教程指向 [ahujasid/mcp-for-blender](https://github.com/ahujasid/mcp-for-blender)）、一张物体分得开的参考图（PNG / JPEG / WebP，小于 20 MiB）。MCP 消耗的是 Studio 同一套积分。教程里 8 个物体大约 2 小时、约 360 积分；模型生成不到半小时，大部分时间花在拼场景。

Codex 安装提示（请到 [studio.tripo3d.ai/mcp](https://studio.tripo3d.ai/mcp) 复制最新片段，不要手改地址）：

```text
Install Tripo Studio MCP for me. Install the Skill from https://github.com/Tripo-Developer/Tripo-Studio-MCP and connect to https://msapi.tripo3d.ai/mcp.
Use OAuth client studio-mcp with PKCE S256 and no client secret. Open the browser for sign-in, then verify the tools are available.
```

授权后先用只读句确认（不耗积分）：

```text
Can you check how many model I have in my tripo account
```

可复制提示词（原文，需同时附上参考图）：

```text
Analyze the reference image. First use tripo_split_image, then generate all 5–8 isolated subjects with textured HD tripo_image_to_model assets. Poll every task until successful and verify each model download URL. Do not call any Blender tool or create placeholders until every Tripo model is ready and retrievable. Then assemble in Blender base on reference image, preserving proportions with translation, rotation, and uniform scale only; match materials, lighting, camera, background, and verify front/right/three-quarter/top views. Do not use tripo_text_to_model unless I explicitly approve it.
```

关键约束：先切图再出模；全部下载成功之前不要让 Blender 用方块占位；只允许平移、旋转和等比缩放；检查前、右、四分之三和顶视图；未经允许不要改走 text-to-model。

## 备注

- 整理未给出确切发布日。文件名以及 YAML 的 `published`、`collected` 使用收录日 2026-12-01，不把收录日写成原帖发布时间。
- 这不是已收录的 CuteGuy Tripo Studio MCP 介绍（status 2127148203275419826）。本条是官方「一张参考图拆资产并在 Blender 里拼场景」教程。
- 安装提示和场景提示词按整理原文抄，包括原文里的英文措辞（如 "how many model I have"、"base on reference image"），没有改写。
- 请到 [studio.tripo3d.ai/mcp](https://studio.tripo3d.ai/mcp) 复制最新片段，不要手改地址。
