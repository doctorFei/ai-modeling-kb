---
title: 本地 ComfyUI 用 Hunyuan3D-2 mini 出封闭 GLB，并可经 MCP 投递
source_url: https://x.com/cutetoxicguy/status/2128368639556657624
source_label: 原帖
author: CuteGuy（@cutetoxicguy）
published: '2026-12-03'
collected: '2026-12-03'
collected_from: X 建模帖助手「今晚的 3D 建模帖整理」2026-12-03 晚间第 10 条
summary: 本地 ComfyUI 用 Hunyuan3D-2 mini 出封闭 GLB。在 16 GB 统一内存的 Apple Silicon 上测过，模型文件约占 12 GB 磁盘，推理在本机，不必走云端 API。
use_cases: 本地道具草稿、游戏资产预研、不想把模型送上云端 API 时。
tags:
- ComfyUI
- Blender
- MCP
- 工具链
- 游戏资产
group: x
slug: 2026-12-03-cutetoxicguy-hy3d-local-comfyui
timezone: Asia/Shanghai
---

# 本地 ComfyUI 用 Hunyuan3D-2 mini 出封闭 GLB，并可经 MCP 投递

**一句话要点：** 本地 ComfyUI 用 Hunyuan3D-2 mini 出封闭 GLB。在 16 GB 统一内存的 Apple Silicon 上测过，模型文件约占 12 GB 磁盘，推理在本机，不必走云端 API。

## 来源信息

- **来源链接：** [原帖](https://x.com/cutetoxicguy/status/2128368639556657624)
- **相关链接：** [oartemios/Hy3D-Local](https://github.com/oartemios/Hy3D-Local)
- **作者：** CuteGuy（@cutetoxicguy）
- **发布日期：** 整理未给出确切发布日，YAML published 使用收录日（Asia/Shanghai）
- **收录日期：** 2026-12-03（Asia/Shanghai）
- **收录来自：** X 建模帖助手「今晚的 3D 建模帖整理」2026-12-03 晚间第 10 条
- **适用场景：** 本地道具草稿、游戏资产预研、不想把模型送上云端 API 时。
- **标签：** `ComfyUI` · `Blender` · `MCP` · `工具链` · `游戏资产`

## 版权与出处

本文整理自作者的公开内容，仅供学习与参考，**不是本仓库作者的原创作品**。转载、改编或商用请遵守原作者和平台的许可；完整原文以源链接为准。

## 可复制的提示词或关键步骤

流程、参数和硬件说明按整理原文抄录。整理没有给出 git clone、安装或 CLI 命令，下面不补。

```text
仓库：[oartemios/Hy3D-Local](https://github.com/oartemios/Hy3D-Local)，在 16 GB 统一内存的 Apple Silicon 上测过，模型文件约占 12 GB 磁盘，推理在本机，不必走云端 API。

流程：SDXL 出概念图（也可跳过、直接加载自己的图）→ 去背并裁成 518×518 → Hunyuan3D-2 mini 默认 30 步出形 → 写出封闭 GLB（默认上限 4 万面），图里可用 Preview3D 旋转查看。英文提示词可直接进图像模型。本机示例：背包约 5 分 53 秒；灯笼全流程约 10 分钟，其中网格阶段 2 分 46 秒。生成不一定要开 Blender；仓库用 Blender 做四边重网格和校验。也提供 Python MCP 服务器和 CLI，可从别的项目拉起同一套图，并把成品直接放到调用方目录。
```

## 备注

- 整理未给出确切发布日。文件名以及 YAML 的 `published`、`collected` 使用收录日 2026-12-03，不把收录日写成原帖发布时间。
- 这是新帖，status 2128368639556657624。不要与已收录的 Golem MCP（status 2126956835617812965）、Tripo Studio MCP（status 2127148203275419826）或 mojulo（`cases/x/2026-11-30-cutetoxicguy-mojulo-recipe-compiler.md`）合并或覆盖。
- 数字只保留整理已写出的：518×518、默认 30 步、默认上限 4 万面、背包约 5 分 53 秒、灯笼全流程约 10 分钟、网格阶段 2 分 46 秒、16 GB 统一内存、约 12 GB 磁盘。
- 整理没有给出 git clone、安装或 CLI 命令。本条不补写。
