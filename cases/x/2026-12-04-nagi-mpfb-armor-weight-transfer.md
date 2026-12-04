---
title: 图生 3D 骑士绑骨：用 MPFB 人体给铠甲做权重中转
source_url: https://x.com/nagi_aiwatch/status/2128801979262718238
source_label: 原帖
author: ナギ｜海外AIウォッチ（@nagi_aiwatch）
published: '2026-12-04'
collected: '2026-12-04'
collected_from: X 建模帖助手「今晚的 3D 建模帖整理（2026-12-04）」第 5 条
summary: 在 M4 Pro 24GB 上，用 Claude Code + Blender 5 MCP，从一张概念图做到带绑定和 PBR、可进 UE5 的骑士；胳膊沉进胸甲时，用 MPFB 人体做权重中转。
use_cases: 图生 3D 角色进游戏引擎前的修型、绑骨和布料。
tags:
- Blender
- 角色
- 游戏资产
- Unreal
- 工作流
group: x
slug: 2026-12-04-nagi-mpfb-armor-weight-transfer
timezone: Asia/Shanghai
---

# 图生 3D 骑士绑骨：用 MPFB 人体给铠甲做权重中转

**一句话要点：** 在 M4 Pro 24GB 上，用 Claude Code + Blender 5 MCP，从一张概念图做到带绑定和 PBR、可进 UE5 的骑士；胳膊沉进胸甲时，用 MPFB 人体做权重中转。

## 来源信息

- **来源链接：** [原帖](https://x.com/nagi_aiwatch/status/2128801979262718238)
- **相关链接：** [Jee8825/3d-model-lab](https://github.com/Jee8825/3d-model-lab)
- **作者：** ナギ｜海外AIウォッチ（@nagi_aiwatch）
- **发布日期：** 整理未给出确切发布日，YAML published 使用收录日（Asia/Shanghai）
- **收录日期：** 2026-12-04（Asia/Shanghai）
- **收录来自：** X 建模帖助手「今晚的 3D 建模帖整理（2026-12-04）」第 5 条
- **适用场景：** 图生 3D 角色进游戏引擎前的修型、绑骨和布料。
- **标签：** `Blender` · `角色` · `游戏资产` · `Unreal` · `工作流`

## 版权与出处

本文整理自作者的公开内容，仅供学习与参考，**不是本仓库作者的原创作品**。转载、改编或商用请遵守原作者和平台的许可；完整原文以源链接为准。 整理写明代码 MIT，模型和贴图 CC BY-NC 4.0。

## 可复制的提示词或关键步骤

铠甲权重中转、布料表里两层、关闭自碰撞和风力抵消，按整理原文抄录。带编号的 Python 脚本正文未抄出，这里不补写。

记录来自 [Jee8825/3d-model-lab](https://github.com/Jee8825/3d-model-lab)：在 M4 Pro 24GB 上，用 Claude Code + Blender 5 MCP，从一张概念图做到带绑定和 PBR、可进 UE5 的骑士。网格是本地 TRELLIS.2 一类图生 3D。

```text
关键步骤：
- 胳膊沉进胸甲，是因为 AI 网格的手指、躯干等零件粘在一起，铠甲会像皮肤一样被带动。做法是在铠甲下面放 MPFB 人体，从人体传递权重；每块甲片只绑到一根骨头，权重 100%。
- 披风和腰布试了 6 种布料方案，按拉伸过度的边数比较。采用「保留布的表里两层、关掉自碰撞」：站立 18 条问题边，走路 357 条。单层布会撕到 600–2000 条。关掉自碰撞是因为 AI 布片本身是重叠的，碰撞会互相打架。
- 表里两层布时，Blender 风力即使从 0 加到 1500 也可能完全不动，因为两侧受力会抵消。
- 工序写成带编号的 Python 脚本，可重跑。代码 MIT，模型和贴图 CC BY-NC 4.0。
```

## 备注

- 整理未给出确切发布日。文件名以及 YAML 的 `published`、`collected` 使用收录日 2026-12-04，不把收录日写成原帖发布时间。
- 整理写工序做成了带编号的 Python 脚本，但脚本正文未抄出，这里不补写。代码 MIT，模型和贴图 CC BY-NC 4.0。
- 作者名按整理写作 ナギ｜海外AIウォッチ，没有改字或漏掉竖线后的部分。
