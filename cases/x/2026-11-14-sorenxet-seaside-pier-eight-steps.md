---
title: Blender 道具导出到 Three.js：海边码头八步
source_url: https://x.com/sorenxet/status/2121370624362786932
source_label: 原帖
author: sorenxet（@sorenxet）
published: '2026-11-14'
collected: '2026-11-25'
collected_from: X 助手书签整理第 28 条
summary: 从 Blender 道具做到导出进 Three.js 的八步，并带一句可复制的 Three.js 指令。
use_cases: 把在 Blender 里做好的码头、道具或小场景接到浏览器里展示或游玩。
tags:
- Blender
- Three.js
- 导出
- 场景
- 道具
group: x
slug: 2026-11-14-sorenxet-seaside-pier-eight-steps
timezone: Asia/Shanghai
cover: preview/media/2026-11-14-sorenxet-seaside-pier-eight-steps/cover.jpg
images:
  - preview/media/2026-11-14-sorenxet-seaside-pier-eight-steps/cover.jpg
video: preview/media/2026-11-14-sorenxet-seaside-pier-eight-steps/video.mp4
---

# Blender 道具导出到 Three.js：海边码头八步

**一句话要点：** 从 Blender 道具做到导出进 Three.js 的八步，并带一句可复制的 Three.js 指令。

## 来源信息

- **来源链接：** [原帖](https://x.com/sorenxet/status/2121370624362786932)
- **作者：** sorenxet（@sorenxet）
- **发布日期：** 2026-11-14（Asia/Shanghai）
- **收录日期：** 2026-11-25（Asia/Shanghai）
- **收录来自：** X 助手书签整理第 28 条
- **适用场景：** 把在 Blender 里做好的码头、道具或小场景接到浏览器里展示或游玩。
- **标签：** `Blender` · `Three.js` · `导出` · `场景` · `道具`

## 版权与出处

本文整理自作者的公开内容，仅供学习与参考，**不是本仓库作者的原创作品**。转载、改编或商用请遵守原作者和平台的许可；完整原文以源链接为准。

## 可复制的提示词或关键步骤

下面是 X 助手抄录的原文：

```text
Build a full 3D browser scene with Blender + Three.js + Opus 5.5.

A seaside quay with a cherry tree, a lantern and a bench.

The order:

Step 1 -> Generate one concept image of the scene and lock the mood with it.

Step 2 -> Let Opus 5.5 build every prop in Blender through Python scripts.

Step 3 -> Render each prop from 3 angles and fix what looks wrong before you touch the next one.

Step 4 -> Export a single GLB, merge the materials and keep the triangle count low.

Step 5 -> Ask Opus 5.5 for the Three.js scene: "Load the GLB, add a water plane with sun glints and a sky."

Step 6 -> Add 4 light presets: day, dusk, blue hour and night. Each one changes sun angle, sky, fog and lantern glow.

Step 7 -> Add a DSLR toggle with depth of field and bloom.

Step 8 -> Open it in the browser, let Opus 5.5 read the console and fix the FPS.

The split:

> Opus 5.5: Blender scripts, Three.js code and bug fixes.
> Blender: Modeling and GLB export.
> Three.js: Water, lighting, camera and post.
> You: Direction and review.

Lock the layout first. Light it last.

(dev: Chetan Ankola)
```

## 备注

用 Opus 5.5 在 Blender 里按概念图逐件脚本建模，三角度检查后再导出单个 GLB，最后在 Three.js 里加水、天空和四套灯光。文中给 Three.js 的指令句是：Load the GLB, add a water plane with sun glints and a sky. 没有更长的总提示词。
