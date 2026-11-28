---
title: 参考图 + Blender Python：分件建模、先查碰撞再动关节的机械体管线
source_url: https://x.com/VedaAI00/status/2126510000302645562
source_label: 转述帖
author: 谁是藏镜人（@VedaAI00）
published: '2026-11-28'
collected: '2026-11-28'
collected_from: X 建模帖助手「可复用 3D 建模帖整理｜2026-11-28」第 10 条
summary: 转述用 Claude 在 Blender 里为多足液压机械体分件建模、绑骨和做动画，关节用 0–1 参数驱动，每步运动前做防碰撞检测。
use_cases: 机械体、载具、带活动关节的装置；借鉴「分件建模 + 关节约束 + Blender Python / Agent」，而不是一次生成整团网格。
tags:
- Blender
- Blender Python
- 机械
- 绑骨
- 碰撞检测
group: x
slug: 2026-11-28-part-based-mechanical-rig-pipeline
timezone: Asia/Shanghai
cover: preview/media/2026-11-28-part-based-mechanical-rig-pipeline/cover.jpg
images:
  - preview/media/2026-11-28-part-based-mechanical-rig-pipeline/cover.jpg
video: preview/media/2026-11-28-part-based-mechanical-rig-pipeline/video.mp4
---

# 参考图 + Blender Python：分件建模、先查碰撞再动关节的机械体管线

**一句话要点：** 转述用 Claude 在 Blender 里为多足液压机械体分件建模、绑骨和做动画，关节用 0–1 参数驱动，每步运动前做防碰撞检测。

## 来源信息

- **来源链接：** [转述帖](https://x.com/VedaAI00/status/2126510000302645562)
- **相关链接：** [转述中提到的开源仓库 anymachine](https://github.com/apekshik/anymachine)
- **作者：** 谁是藏镜人（@VedaAI00）
- **发布日期：** 2026-11-28（Asia/Shanghai）
- **收录日期：** 2026-11-28（Asia/Shanghai）
- **收录来自：** X 建模帖助手「可复用 3D 建模帖整理｜2026-11-28」第 10 条
- **适用场景：** 机械体、载具、带活动关节的装置；借鉴「分件建模 + 关节约束 + Blender Python / Agent」，而不是一次生成整团网格。
- **标签：** `Blender` · `Blender Python` · `机械` · `绑骨` · `碰撞检测`

## 版权与出处

本文整理自作者的公开内容，仅供学习与参考，**不是本仓库作者的原创作品**。转载、改编或商用请遵守原作者和平台的许可；完整原文以源链接为准。

## 可复制的提示词或关键步骤

这是对 @morsenxxx 帖子的转述（被转述的原帖不在当日整理窗口内）。X 建模帖助手写明：方法写在本帖线程和引用里。本条短帖本身主要是效果描述，下面步骤来自该次整理对线程 / 引用的归纳，不是本库另行编造。

整理中的关键步骤：

1. 先解析参考图和关节特写。
2. 再用 Blender Python 按零件独立建模。
3. 每一步运动前做干涉和防碰撞检测。
4. 关节用 0–1 的标准化参数驱动。

转述数据：步行机 160 个独立构件、104 根骨骼；直升机模型约 2 小时做到 31,477 三角面；机械体约 30 米高。引用中的开源仓库：[anymachine](https://github.com/apekshik/anymachine)。

## 备注

- 请把它当成转述，核对具体做法时应以 @morsenxxx 原帖和 anymachine 仓库为准。
- 本批未再展开引用帖的全部正文，因此不补写未出现在整理稿里的提示词。
