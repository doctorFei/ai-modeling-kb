---
title: 先用 Blender 锁机位，再用 Kling 把灰模画成分镜镜头
source_url: https://x.com/CurieuxExplorer/status/2128075554100514884
source_label: 原帖
author: Dev Khanna（@CurieuxExplorer）
published: '2026-12-02'
collected: '2026-12-02'
collected_from: X 建模帖助手「今晚的 3D 建模帖整理」2026-12-02 晚间第 6 条
summary: 一张迪士尼《生命的幻象》分镜页，用 Claude Opus 5.5 + Blender 5.2 + Kling 4.0 + Higgsfield，大约 2 小时 10 分钟做成 57 秒短片。
use_cases: 把 Blender 当作导演椅来锁构图和连续性，再交给生成模型画皮。适合建筑漫游和场景叙事。
tags:
- Blender
- 提示词
- 场景
- 工作流
group: x
slug: 2026-12-02-curieuxexplorer-blender-kling-storyboard
timezone: Asia/Shanghai
---

# 先用 Blender 锁机位，再用 Kling 把灰模画成分镜镜头

**一句话要点：** 一张迪士尼《生命的幻象》分镜页，用 Claude Opus 5.5 + Blender 5.2 + Kling 4.0 + Higgsfield，大约 2 小时 10 分钟做成 57 秒短片。

## 来源信息

- **来源链接：** [原帖](https://x.com/CurieuxExplorer/status/2128075554100514884)
- **作者：** Dev Khanna（@CurieuxExplorer）
- **发布日期：** 整理未给出确切发布日，YAML published 使用收录日（Asia/Shanghai）
- **收录日期：** 2026-12-02（Asia/Shanghai）
- **收录来自：** X 建模帖助手「今晚的 3D 建模帖整理」2026-12-02 晚间第 6 条
- **适用场景：** 把 Blender 当作导演椅来锁构图和连续性，再交给生成模型画皮。适合建筑漫游和场景叙事。
- **标签：** `Blender` · `提示词` · `场景` · `工作流`

## 版权与出处

本文整理自作者的公开内容，仅供学习与参考，**不是本仓库作者的原创作品**。转载、改编或商用请遵守原作者和平台的许可；完整原文以源链接为准。

## 可复制的提示词或关键步骤

核心步骤按整理原文抄录。整理只写出两句提示原则，其余提示词没有出现，这里不补。

```text
1. 先让 Claude 读完全部分镜，写出 34 格 → 18 镜的处理方案、时间表和预算，再选定“移动分镜、墨水木炭素描”风格。
2. 用一份 Python 在 Blender 里锁导演工作：灰盒森林、简单角色块、18 台相机和 timeline marker；Workbench 约 5 分钟渲 1,200 帧。镜头穿树、站位不对，先在 3D 里改，不把问题留给视频模型。
3. 再用 Kling Image 4.0 出三张统一风格的角色设定，后续所有帧都回指这些设定。
4. 关键技巧：每镜的 Blender 灰帧作为 image 1 进 Kling Image 4.0 的图生图，角色设定作 image 2、3。提示词要求：keep the exact camera, framing and positions of image 1, and redraw it as an ink-and-charcoal story sketch。原则是：Blender 决定相机在哪，Kling 决定它长什么样。
5. 18 帧里有 6 帧“3D 泄漏”（灰模棱线透出来）。补救是把坏帧再送回去，要求 keep the boy exactly, redraw the forest by hand。教训：你堵出来的形最后都会透出来，灰盒尽量简单，或预留清理轮。
6. 通过的关键帧再进 Kling Video 4.0 做 3–4 秒镜头；对白写进提示词。声音用 Higgsfield，对白用 whisper.cpp 校对，混音在 Python 里做（人声下压音乐 9 dB，-14 LUFS）。
```

## 备注

- 整理未给出确切发布日。文件名以及 YAML 的 `published`、`collected` 使用收录日 2026-12-02，不把收录日写成原帖发布时间。
- 可复制的提示原则只有整理写出的这两句：keep the exact camera, framing and positions of image 1, and redraw it as an ink-and-charcoal story sketch；以及 keep the boy exactly, redraw the forest by hand。没有编造其余提示词。
- 工具与数字只保留整理已写的：34 格到 18 镜、Workbench 约 5 分钟渲 1,200 帧、Kling Image 4.0、Kling Video 4.0、Higgsfield、whisper.cpp、人声下压音乐 9 dB、-14 LUFS、大约 2 小时 10 分钟、57 秒。
