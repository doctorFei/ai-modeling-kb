---
title: 一张照片到 Unity 地形植物笔刷：照片 → 风格化 → 网格 → LOD → 笔刷
source_url: https://x.com/bussypoyx/status/2126459215975715233
source_label: 转述帖
author: bussy poy（@bussypoyx）
published: '2026-11-28'
collected: '2026-11-28'
collected_from: X 建模帖助手「可复用 3D 建模帖整理｜2026-11-28」第 5 条
summary: 转述 r/TopologyAI 上的流程：用一张照片做出可刷到 Unity 地形上的游戏植物，并说明可换成蘑菇、珊瑚等配方。
use_cases: Unity 场景植被、风格化生物群系、环境笔刷资产；给建筑外景或独立游戏补一套「参考照片 → 游戏可用植物」的方法。
tags:
- Unity
- 植物
- LOD
- 环境资产
- Meshy
- Blender
group: x
slug: 2026-11-28-photo-to-unity-foliage-pipeline
timezone: Asia/Shanghai
cover: preview/media/2026-11-28-photo-to-unity-foliage-pipeline/cover.jpg
images:
  - preview/media/2026-11-28-photo-to-unity-foliage-pipeline/cover.jpg
video: preview/media/2026-11-28-photo-to-unity-foliage-pipeline/video.mp4
---

# 一张照片到 Unity 地形植物笔刷：照片 → 风格化 → 网格 → LOD → 笔刷

**一句话要点：** 转述 r/TopologyAI 上的流程：用一张照片做出可刷到 Unity 地形上的游戏植物，并说明可换成蘑菇、珊瑚等配方。

## 来源信息

- **来源链接：** [转述帖](https://x.com/bussypoyx/status/2126459215975715233)
- **相关链接：** [原作者指南（Reddit，本帖所指向）](https://reddit.com/r/TopologyAI/comments/1y1xp6n/i_built_a_workflow_that_turns_photos_into/)
- **作者：** bussy poy（@bussypoyx）
- **发布日期：** 2026-11-28（Asia/Shanghai）
- **收录日期：** 2026-11-28（Asia/Shanghai）
- **收录来自：** X 建模帖助手「可复用 3D 建模帖整理｜2026-11-28」第 5 条
- **适用场景：** Unity 场景植被、风格化生物群系、环境笔刷资产；给建筑外景或独立游戏补一套「参考照片 → 游戏可用植物」的方法。
- **标签：** `Unity` · `植物` · `LOD` · `环境资产` · `Meshy` · `Blender`

## 版权与出处

本文整理自作者的公开内容，仅供学习与参考，**不是本仓库作者的原创作品**。转载、改编或商用请遵守原作者和平台的许可；完整原文以源链接为准。

## 可复制的提示词或关键步骤

本条是 @bussypoyx 对他人工作流的转述，不是原作者亲手写在本帖里的逐步操作手册。下面只保留转述帖写明的工具栈、结果数据和可替换配方。

### 工具栈（转述）

- Fable 5.2，经 Hermes Agent 跑完整条流程
- Nano Banana Pro 做风格化
- Meshy AI · Smart Low Poly · 2.5T 建网格
- Blender 烘焙 LOD 和贴图
- Unity 6 URP 把植物刷到地形上

### 转述中的结果

- 18 个植物模型；一片草叶 18 个三角面，仍能随风弯曲
- 每种植物 3 档 LOD，例如郁金香 500 → 250 → 100 三角面
- 法线、透射（光线穿过叶片）、风遮罩、共享图集
- 一张随机水仙花照片在第一轮就变成了能用的 3D 植物
- 花费：1K 图像约 4 美元；Fable 5.2 Extra High 约 8 小时

### 可替换配方（转述）

同一条配方可换成：发光蘑菇洞穴、珊瑚礁、水晶田、外星植被。路径是：照片 → 风格化 → 网格 → LOD → 笔刷。

## 备注

- 完整操作请看 Reddit 原作者指南，不要把本转述帖当成已经核过的逐步教程。
- 原帖有宣传口吻（「一个三明治的价钱」等），本库只保留方法信息。
- 本批未再打开 Reddit 原文核对细节。
