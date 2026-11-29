---
title: Golem MCP：一次对话串起概念图、网格、绑定、服装和动作
source_url: https://x.com/cutetoxicguy/status/2126956835617812965
source_label: 原帖
author: CuteGuy（@cutetoxicguy）
published: '2026-11-29'
collected: '2026-11-29'
collected_from: X 建模帖助手「今晚的 3D 建模帖整理」2026-11-29 第 6 条
summary: Golem MCP 按阶段把概念图、网格、绑定、服装和动作接到不同工具，并支持正在运行的 Blender。它是编排框架，不是一键模型，本地复现成本不低。
use_cases: 游戏角色从概念到可动资产的自动编排。本地复现需要多套 Python 环境、模型和 GPU 服务，成本不低。
tags:
- 角色
- 工具链
- Blender
- MCP
- 绑骨
group: x
slug: 2026-11-29-cutetoxicguy-golem-mcp-character-pipeline
timezone: Asia/Shanghai
---

# Golem MCP：一次对话串起概念图、网格、绑定、服装和动作

**一句话要点：** Golem MCP 按阶段把概念图、网格、绑定、服装和动作接到不同工具，并支持正在运行的 Blender。它是编排框架，不是一键模型，本地复现成本不低。

## 来源信息

- **来源链接：** [原帖](https://x.com/cutetoxicguy/status/2126956835617812965)
- **相关链接：** [Ladvien/golem_mcp](https://github.com/Ladvien/golem_mcp)
- **作者：** CuteGuy（@cutetoxicguy）
- **发布日期：** 整理未给出确切发布日；YAML `published` 使用收录日 2026-11-29（Asia/Shanghai）
- **收录日期：** 2026-11-29（Asia/Shanghai）
- **收录来自：** X 建模帖助手「今晚的 3D 建模帖整理」2026-11-29 第 6 条
- **适用场景：** 游戏角色从概念到可动资产的自动编排。本地复现需要多套 Python 环境、模型和 GPU 服务，成本不低。
- **标签：** `角色` · `工具链` · `Blender` · `MCP` · `绑骨`

## 版权与出处

本文整理自作者的公开内容，仅供学习与参考，**不是本仓库作者的原创作品**。转载、改编或商用请遵守原作者和平台的许可；完整原文以源链接为准。golem_mcp 仓库为 GPL-3.0。

## 可复制的提示词或关键步骤

这是一个开源编排系统，不是一个全能模型，而是给 Agent 按阶段接不同工具。也支持接入正在运行的 Blender。整理没有给出安装命令或提示词，下面只保留已经写明的阶段、额外工具和多机分工，不补安装步骤。

完整流程：

```text
1. 用 FLUX.2 出角色参考，并可生成前、后、左、右一致视图。
2. 用 TRELLIS.2 重建带贴图网格，导出 GLB；支持单图或多视图。
3. 用 SkinTokens 和 TokenRig 生成骨骼和蒙皮权重。
4. 用现成动作，或用 Kimodo 文本驱动动作并重定向到该骨骼。
```

额外工具：

```text
SegviGen 做网格分件；单独生成服装并挂到身体上；MV-Adapter 出环绕参考视图；动作重定向；以及推理服务健康检查。
```

文档里的搭建是多机的：Apple Silicon 跑部分出图和绑定，RTX 3090 跑更重的 TRELLIS.2 和动作生成，再用 gpu-tenant 避免抢卡。作者强调：这是编排框架，不是装上就能一键跑的单一模型，需要多套 Python 环境、模型和 GPU 服务。

## 备注

- 整理未给出确切发布日。文件名以及 YAML 的 `published`、`collected` 使用收录日 2026-11-29，不把收录日写成原帖发布时间。当晚整理覆盖 2026-11-28 20:50 至 2026-11-29 20:50（Asia/Shanghai）。
- 这是编排框架，不是装上就能一键跑的单一模型。本地复现成本不低。
- 整理没有给出安装命令。本条不补写 Python 环境、模型下载或 gpu-tenant 的安装步骤。
