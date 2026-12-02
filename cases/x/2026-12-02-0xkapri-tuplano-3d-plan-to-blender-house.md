---
title: 把带尺寸的平面图变成可改尺寸的 Blender 房子
source_url: https://x.com/0xKapri/status/2127910304243937579
source_label: 原帖
author: Kapri（@0xKapri）
published: '2026-12-02'
collected: '2026-12-02'
collected_from: X 建模帖助手「今晚的 3D 建模帖整理」2026-12-02 晚间第 1 条
summary: 把一张 12×10 m、带院子和泳池的住宅平面交给 Claude Code，在 Blender 里按真实施工逻辑搭出 4,748 个独立物件（1,772 块砌块、围栏、家具等都分开计数）。
use_cases: 平面约束、分件搭建、真实材质和可改尺寸，可借鉴到入口、院子、餐厅这类空间。
tags:
- Blender
- Claude
- 建筑
- 场景
- 工作流
group: x
slug: 2026-12-02-0xkapri-tuplano-3d-plan-to-blender-house
timezone: Asia/Shanghai
---

# 把带尺寸的平面图变成可改尺寸的 Blender 房子

**一句话要点：** 把一张 12×10 m、带院子和泳池的住宅平面交给 Claude Code，在 Blender 里按真实施工逻辑搭出 4,748 个独立物件（1,772 块砌块、围栏、家具等都分开计数）。

## 来源信息

- **来源链接：** [原帖](https://x.com/0xKapri/status/2127910304243937579)
- **相关链接：** [Convierte tus Planos en una Casa 3D Interactiva](https://x.com/i/article/2125411319738425344)
- **相关链接：** [ecapri-dev/tuplano-3D](https://github.com/ecapri-dev/tuplano-3D)
- **作者：** Kapri（@0xKapri）
- **发布日期：** 整理未给出确切发布日，YAML published 使用收录日（Asia/Shanghai）
- **收录日期：** 2026-12-02（Asia/Shanghai）
- **收录来自：** X 建模帖助手「今晚的 3D 建模帖整理」2026-12-02 晚间第 1 条
- **适用场景：** 平面约束、分件搭建、真实材质和可改尺寸，可借鉴到入口、院子、餐厅这类空间。
- **标签：** `Blender` · `Claude` · `建筑` · `场景` · `工作流`

## 版权与出处

本文整理自作者的公开内容，仅供学习与参考，**不是本仓库作者的原创作品**。转载、改编或商用请遵守原作者和平台的许可；完整原文以源链接为准。整理写明这份 skill 开源（MIT）。

## 可复制的提示词或关键步骤

关键方法（房子当代码，不靠文生图“看一眼就出渲染”）。整理写了安装哪些东西，没有写出安装命令。下面 8 步按整理原文抄录。

```text
1. 安装 Blender 4.2+（作者用 5.3）、Claude Code skill `/simulab-arqui`，以及 Python / ffmpeg。
2. 准备带尺寸、房间名和门窗的平面（纸、照片或 PDF 均可）。
3. 先把每面墙、洞口、房间写成米制数字，再开建；门窗不要让自动识别随便放，按 1 m 网格手核。
4. 用 CC0 扫描纹理和 `--strict`，缺贴图就停，避免平面色“游戏感”。草地用 Geometry Nodes 撒扫描草丛，并避开泳池、木平台和路。
5. `build.py` 按真实砌法排块：每皮 20 cm，砌块 40 cm，上下皮错半块；先挖门窗和构造柱洞，再落块。
6. 小图多轮让 Claude 当评审，清单清空后再出成片。色管用 Khronos PBR Neutral（AgX 容易把黄昏橘光弄成米色）。
7. 剖面彩铅草图必须从同一套 3D 场景出，墙和块才对得上线。
8. 渲染队列一次只跑一个；Windows/NVIDIA 用 OptiX，Mac 用 Metal；用 ffmpeg 查黑帧和冻帧。
```

作者还总结了 7 个最耗时的坑，例如绝对贴图路径换机后失效、没烘好倒角就开运动模糊、用完整成片试改（应先出 8 张 still）。

## 备注

- 整理未给出确切发布日。文件名以及 YAML 的 `published`、`collected` 使用收录日 2026-12-02，不把收录日写成原帖发布时间。
- 完整指南：[Convierte tus Planos en una Casa 3D Interactiva](https://x.com/i/article/2125411319738425344)。skill 仓库：[ecapri-dev/tuplano-3D](https://github.com/ecapri-dev/tuplano-3D)（MIT）。
- 整理说作者总结了 7 个最耗时的坑，正文只保留已经写出的 3 个例子（绝对贴图路径换机后失效、没烘好倒角就开运动模糊、用完整成片试改应先出 8 张 still）。其余坑没有列出，本条不补写，也不编造安装命令。
