---
title: 可反复使用的城市微缩电影级 3D 动画提示词
source_url: https://x.com/Galo2027/status/2127472947363193219
source_label: 原帖
author: '@Galo2027'
published: '2026-12-01'
collected: '2026-12-01'
collected_from: X 建模帖助手「今晚的 3D 建模帖整理」2026-12-01 第 4 条
summary: 给 Claude Code、Codex 或 Cursor 的起步提示词，要求用代码建真实几何、材质、灯光、相机和动画，不用外部 AI 视频 API。
use_cases: 单点建筑/街道的电影级预览，而不是铺一整座城。
tags:
- 提示词
- Blender
- Three.js
- 城市生成
- 场景
group: x
slug: 2026-12-01-galo2027-cinematic-city-miniature
timezone: Asia/Shanghai
---

# 可反复使用的城市微缩电影级 3D 动画提示词

**一句话要点：** 给 Claude Code、Codex 或 Cursor 的起步提示词，要求用代码建真实几何、材质、灯光、相机和动画，不用外部 AI 视频 API。

## 来源信息

- **来源链接：** [原帖](https://x.com/Galo2027/status/2127472947363193219)
- **作者：** @Galo2027
- **发布日期：** 整理未给出确切发布日；YAML `published` 使用收录日 2026-12-01（Asia/Shanghai）
- **收录日期：** 2026-12-01（Asia/Shanghai）
- **收录来自：** X 建模帖助手「今晚的 3D 建模帖整理」2026-12-01 第 4 条
- **适用场景：** 单点建筑/街道的电影级预览，而不是铺一整座城。
- **标签：** `提示词` · `Blender` · `Three.js` · `城市生成` · `场景`

## 版权与出处

本文整理自作者的公开内容，仅供学习与参考，**不是本仓库作者的原创作品**。转载、改编或商用请遵守原作者和平台的许可；完整原文以源链接为准。

## 可复制的提示词或关键步骤

给 Claude Code、Codex 或 Cursor 的起步提示词，要求用代码建真实几何、材质、灯光、相机和动画，不用外部 AI 视频 API。工具链：Blender + Python 做场景和最终渲染，Three.js 做交互预览，FFmpeg 拼视频；贴图可用 Poly Haven。把 `[YOUR CITY]` 换成目标城市即可。

可复制提示词（原文）：

```text
Build a reusable cinematic 3D animation pipeline featuring a highly detailed miniature diorama inspired by [YOUR CITY]. Do not use external AI video generation APIs. Build real 3D geometry, materials, lighting, cameras and animations through code. Use Blender and Python for scene creation and final rendering, Three.js for interactive previews, and FFmpeg for video assembly. Follow these requirements:

ART DIRECTION
Focus on one visually interesting location instead of recreating an entire city. Include detailed architecture, vegetation, furnished interiors, street furniture and recognizable local elements.

VISUAL QUALITY
Use physically based materials, realistic reflections, global illumination, cinematic lighting and appropriately licensed textures.

ANIMATION
Create natural movements for vehicles, characters and environmental objects. Maintain consistency and realistic physical behavior.

CINEMATOGRAPHY
Design six cinematic shots with intentional camera movements, establishing shots, close-ups and smooth transitions.

RENDERING
Use fast previews before committing to the final render. Target 30 seconds, 1080p and 60 FPS, adapting settings to the available hardware.

OPTIMIZATION
Inspect available GPU, VRAM and RAM. Render representative test frames, estimate processing time and optimize before rendering the full sequence.

QUALITY CONTROL
Inspect textures, geometry, lighting, reflections, movement, camera framing and continuity. Identify and fix visual defects before final delivery.

DELIVERABLES
Provide the complete editable project, source code, reusable assets, rendering scripts, final MP4 and technical documentation.

The goal is a premium cinematic miniature, not a basic procedural city or a low-quality video game environment. Make the entire pipeline reusable for future animations.
```

## 备注

- 整理未给出确切发布日。文件名以及 YAML 的 `published`、`collected` 使用收录日 2026-12-01，不把收录日写成原帖发布时间。
- 作者按整理写 @Galo2027，整理未给出显示名。
- 完整英文提示词按原文抄，没有删节。
