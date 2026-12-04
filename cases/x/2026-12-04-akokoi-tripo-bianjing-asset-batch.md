---
title: Tripo 做「汴京」33 个模型的成本与参考图做法
source_url: https://x.com/akokoi1/status/2128787747196604562
source_label: 原帖
author: WY（@akokoi1）
published: '2026-12-04'
collected: '2026-12-04'
collected_from: X 建模帖助手「今晚的 3D 建模帖整理（2026-12-04）」第 8 条
summary: 33 个模型全部成功，约 1,970 credits（约 19.70 美元）；最稳管线是先 image-to-image 出概念图，再做 image-to-model。
use_cases: 场景批量资产。有机道具交给 Tripo，建筑主体仍用 Codex + Blender 按真实尺寸生成。
tags:
- Tripo
- 场景
- 游戏资产
- 工作流
group: x
slug: 2026-12-04-akokoi-tripo-bianjing-asset-batch
timezone: Asia/Shanghai
---

# Tripo 做「汴京」33 个模型的成本与参考图做法

**一句话要点：** 33 个模型全部成功，约 1,970 credits（约 19.70 美元）；最稳管线是先 image-to-image 出概念图，再做 image-to-model。

## 来源信息

- **来源链接：** [原帖](https://x.com/akokoi1/status/2128787747196604562)
- **作者：** WY（@akokoi1）
- **发布日期：** 整理未给出确切发布日，YAML published 使用收录日（Asia/Shanghai）
- **收录日期：** 2026-12-04（Asia/Shanghai）
- **收录来自：** X 建模帖助手「今晚的 3D 建模帖整理（2026-12-04）」第 8 条
- **适用场景：** 场景批量资产。有机道具交给 Tripo，建筑主体仍用 Codex + Blender 按真实尺寸生成。
- **标签：** `Tripo` · `场景` · `游戏资产` · `工作流`

## 版权与出处

本文整理自作者的公开内容，仅供学习与参考，**不是本仓库作者的原创作品**。转载、改编或商用请遵守原作者和平台的许可；完整原文以源链接为准。

## 可复制的提示词或关键步骤

成本、管线和参考图做法按整理原文抄录。没有编造未写出的提示词。

33 个模型全部成功，约 1,970 credits（约 19.70 美元）。

```text
关键步骤：
- Tripo 更适合有机、手工感物体：角色、驴、陶瓷、香炉、螭吻、灯笼、六角宫灯、垂布；不规则表面用纯代码很难做。
- 最稳管线：先出概念图（image-to-image，约 25 credits），再用这张图做 image-to-model（约 60 credits）。
- 近处高模、远处低模；宫灯远景版只有 2,388 面。尺寸换成米并吸附到桌面或地面，避免悬浮和穿模。每个 Tripo 模型准备一个代码生成的备用，加载失败就自动替换。
- 每批设 150–900 credits 上限；记录任务 ID、参数和花费。参考图要带侧面或 3/4 侧面，只给俯视时，Tripo 会把没看见的一半脑补成球。
```

## 备注

- 整理未给出确切发布日。文件名以及 YAML 的 `published`、`collected` 使用收录日 2026-12-04，不把收录日写成原帖发布时间。
- 整理没有写出可复制的提示词，这里不补写。
