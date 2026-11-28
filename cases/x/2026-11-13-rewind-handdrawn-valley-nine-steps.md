---
title: 把手绘动画电影风格山谷做成可步行的 3D 世界：九步
source_url: https://x.com/rewind02/status/2121216070375612527
source_label: 原帖
author: rewind（@rewind02）
published: '2026-11-13'
collected: '2026-11-25'
collected_from: X 助手书签整理第 33 条
summary: 把二维手绘山谷做成可步行 3D 世界的九步流程。
use_cases: 风格化世界、手绘风关卡、把平面原画变成可走动的空间。
tags:
- 风格化
- 场景
- 工作流
- 手绘
group: x
slug: 2026-11-13-rewind-handdrawn-valley-nine-steps
timezone: Asia/Shanghai
cover: preview/media/2026-11-13-rewind-handdrawn-valley-nine-steps/cover.jpg
images:
  - preview/media/2026-11-13-rewind-handdrawn-valley-nine-steps/cover.jpg
video: preview/media/2026-11-13-rewind-handdrawn-valley-nine-steps/video.mp4
---

# 把手绘动画电影风格山谷做成可步行的 3D 世界：九步

**一句话要点：** 把二维手绘山谷做成可步行 3D 世界的九步流程。

## 来源信息

- **来源链接：** [原帖](https://x.com/rewind02/status/2121216070375612527)
- **作者：** rewind（@rewind02）
- **发布日期：** 2026-11-13（Asia/Shanghai）
- **收录日期：** 2026-11-25（Asia/Shanghai）
- **收录来自：** X 助手书签整理第 33 条
- **适用场景：** 风格化世界、手绘风关卡、把平面原画变成可走动的空间。
- **标签：** `风格化` · `场景` · `工作流` · `手绘`

## 版权与出处

本文整理自作者的公开内容，仅供学习与参考，**不是本仓库作者的原创作品**。转载、改编或商用请遵守原作者和平台的许可；完整原文以源链接为准。

## 可复制的提示词或关键步骤

下面是 X 助手抄录的原文：

```text
build a hand-painted animated-film valley you can walk through, with Fable 5.2 + Blender + Three.js..

the land and sky are made in code, and the painted look comes from how each part is drawn

here’s the workflow:

- step 1: claude code + fable 5.2: set up three.js and rapier with a third-person walker
- step 2: build the valley from a height map: meadow, river, lake, village
- step 3: pick one flat palette, with a lit and a shade tone per color
- step 4: paint the grass with brush strokes and make it bend underfoot
- step 5: bake the mountains and clouds once into painted textures
- step 6: build the houses from simple shapes, with details in the shader
step 7: blender + mcp: build the wanderer (straw hat, cloak), rig and animate him, export glb
- step 8: three.js: load the glb and cel-shade it with an ink outline
- step 9: add a kuwahara paint pass, time of day and sounds, then test fps with playwright

who does what:

> fable 5.2: the land, the shaders, the renderer
> blender: the character, the rig, the animations
> three.js + rapier: rendering and movement
you: the art direction

fewer tones, less detail. paint looks like paint because of what’s left out
```

## 备注

地景、着色器和渲染交给 Fable 5.2 做代码；角色、绑定和动画才进 Blender MCP；Three.js 与 Rapier 负责步行和画面。调色要少，手绘感来自省略。主帖是分步说明，不是一份总提示词。
