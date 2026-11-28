---
title: 纯 Three.js + GLSL 做「被 LiDAR 扫描出来的淹水涩谷」，四条可抄经验
source_url: https://x.com/screenest_ai/status/2126584376364614123
source_label: 原帖
author: Tiger（@screenest_ai）
published: '2026-11-28'
collected: '2026-11-28'
collected_from: X 建模帖助手「今晚整理｜2026-11-28」第 3 条
summary: 用 Gemini 4 Neon 一次生成，无 Blender、无 UE、无外部资产：45 秒实时场景，扫描波把 12 万点云变成被雨水浸泡、植物蔓延的东京。
use_cases: 浏览器里的城市场景、程序化材质和镜头。
tags:
- Three.js
- GLSL
- 场景
- 程序化
- 着色器
group: x
slug: 2026-11-28-threejs-glsl-lidar-flooded-shibuya
timezone: Asia/Shanghai
---

# 纯 Three.js + GLSL 做「被 LiDAR 扫描出来的淹水涩谷」，四条可抄经验

**一句话要点：** 用 Gemini 4 Neon 一次生成，无 Blender、无 UE、无外部资产：45 秒实时场景，扫描波把 12 万点云变成被雨水浸泡、植物蔓延的东京。

## 来源信息

- **来源链接：** [原帖](https://x.com/screenest_ai/status/2126584376364614123)
- **作者：** Tiger（@screenest_ai）
- **发布日期：** 2026-11-28（Asia/Shanghai）
- **收录日期：** 2026-11-28（Asia/Shanghai）
- **收录来自：** X 建模帖助手「今晚整理｜2026-11-28」第 3 条
- **适用场景：** 浏览器里的城市场景、程序化材质和镜头。
- **标签：** `Three.js` · `GLSL` · `场景` · `程序化` · `着色器`

## 版权与出处

本文整理自作者的公开内容，仅供学习与参考，**不是本仓库作者的原创作品**。转载、改编或商用请遵守原作者和平台的许可；完整原文以源链接为准。

## 可复制的提示词或关键步骤

整理里没有给出那句提示词的原文，本库不编造提示词。下面只收录整理里已有的流程和四条经验。

用 Gemini 4 Neon 一次生成，无 Blender、无 UE、无外部资产：45 秒实时场景，扫描波把 12 万点云变成被雨水浸泡、植物蔓延的东京。

```text
流程：
一句提示词出完整三幕、着色器、贴图、音频和自动 lookdev。
再补「加相机运动」，得到倾斜 FPV 航线 + WASD 自由飞。
再补「录给 X」，用 Puppeteer + FFmpeg 锁帧导出。

四条经验：
1. 用场景内镜头增加真实感：无人机 FPV HUD、轻微桶形畸变、边缘色差、高 ISO 颗粒和扫描线，能让干净几何看起来像实拍。
2. 用 `onBeforeCompile` 把效果注入 PBR：不要从零写光照，挂上 Three.js 的 `MeshStandardMaterial`，阴影、粗糙度、雾和实例化都能留着，再用同一个扫描波 uniform 在线框/点云和真实感之间过渡。
3. 用 Canvas2D 做四通道程序化贴图（Albedo / Roughness / Bump / Emissive），并用实例化多叶片簇代替球形叶子，避免一看就是 low-poly。
4. 不要屏幕录制 WebGL：暴露 `?capture=1`，按帧推进时间线，用无头 Chrome 把 1080p 截图送进 FFmpeg（H.264）做确定性导出。
```

## 备注

- 一次生成用的那句提示词不在本次整理里。打开原帖才能核对原文，本库没有补写。
- 本条仍可照着做的部分，是上面的三步流程和四条经验。
