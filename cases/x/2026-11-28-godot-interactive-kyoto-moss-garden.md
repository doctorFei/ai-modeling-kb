---
title: 在 Godot 里用代码生成可交互的京都苔庭
source_url: https://x.com/Vexo200/status/2126369030248243423
source_label: 原帖
author: Vexo（@Vexo200）
published: '2026-11-28'
collected: '2026-11-28'
collected_from: X 建模帖助手「可复用 3D 建模帖整理｜2026-11-28」第 7 条
summary: Gemini 4 Carbon 把整座园子写成代码，踏石、石墙、茶室和水面都用 GDScript 与着色器完成，并让画线和走完路径去驱动场景变化。
use_cases: Godot 程序化场景、风格化庭园、用交互驱动场景变化；适合把建筑 / 庭院做成可玩关卡，而不是只出静帧。
tags:
- Godot
- 程序化
- 庭园
- 交互
- 着色器
group: x
slug: 2026-11-28-godot-interactive-kyoto-moss-garden
timezone: Asia/Shanghai
cover: preview/media/2026-11-28-godot-interactive-kyoto-moss-garden/cover.jpg
images:
  - preview/media/2026-11-28-godot-interactive-kyoto-moss-garden/cover.jpg
video: preview/media/2026-11-28-godot-interactive-kyoto-moss-garden/video.mp4
---

# 在 Godot 里用代码生成可交互的京都苔庭

**一句话要点：** Gemini 4 Carbon 把整座园子写成代码，踏石、石墙、茶室和水面都用 GDScript 与着色器完成，并让画线和走完路径去驱动场景变化。

## 来源信息

- **来源链接：** [原帖](https://x.com/Vexo200/status/2126369030248243423)
- **作者：** Vexo（@Vexo200）
- **发布日期：** 2026-11-28（Asia/Shanghai）
- **收录日期：** 2026-11-28（Asia/Shanghai）
- **收录来自：** X 建模帖助手「可复用 3D 建模帖整理｜2026-11-28」第 7 条
- **适用场景：** Godot 程序化场景、风格化庭园、用交互驱动场景变化；适合把建筑 / 庭院做成可玩关卡，而不是只出静帧。
- **标签：** `Godot` · `程序化` · `庭园` · `交互` · `着色器`

## 版权与出处

本文整理自作者的公开内容，仅供学习与参考，**不是本仓库作者的原创作品**。转载、改编或商用请遵守原作者和平台的许可；完整原文以源链接为准。

## 可复制的提示词或关键步骤

原帖没有给出可整段粘贴的大模型提示词，但写清了 5 步工作流和一条规则。按原文：

1. 用 Gemini 4 Carbon 把整座园子写成代码，每一块石头都包含在内。零导入 3D 模型。
2. 用 GDScript + 着色器做踏石、石墙、茶室和水面。
3. 相机移动时，苔藓和水面涟漪实时生长 / 出现。
4. 玩家画一条线，石头会弹跳就位，连成石桥。
5. 踏石连成路径后，石灯笼点亮。

作者归纳的规则：给世界一个可反应的输入——一条线变成桥，一条走完的路点亮灯笼。

## 备注

- 本条是程序化与交互设计方法，不是静态建筑建模提示词。作者未在本帖公开完整源码。
