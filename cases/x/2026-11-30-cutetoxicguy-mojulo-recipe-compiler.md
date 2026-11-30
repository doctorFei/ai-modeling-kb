---
title: mojulo：用可复现配方编译 3D 世界
source_url: https://x.com/cutetoxicguy/status/2127301256213323853
source_label: 原帖
author: CuteGuy（@cutetoxicguy）
published: '2026-11-30'
collected: '2026-11-30'
collected_from: X 建模帖助手「今晚的 3D 建模帖整理」2026-11-30 第 6 条
summary: Agent 把描述写成结构化 recipe，mojulo 再编译成可导出的 3D。需要 Node.js 22.14+，安装命令是 npx mojulo init。它不是新训练的 3D 基础模型。
use_cases: 可编辑、可重建的室内外、城市和可玩场景。把空间写成配方，而不是只拿到一张图转一次模。复杂结果仍需美术和玩法验收。
tags:
- 工具链
- 场景
- 城市生成
- Codex
- Godot
- Unity
group: x
slug: 2026-11-30-cutetoxicguy-mojulo-recipe-compiler
timezone: Asia/Shanghai
---

# mojulo：用可复现配方编译 3D 世界

**一句话要点：** Agent 把描述写成结构化 recipe，mojulo 再编译成可导出的 3D。需要 Node.js 22.14+，安装命令是 npx mojulo init。它不是新训练的 3D 基础模型。

## 来源信息

- **来源链接：** [原帖](https://x.com/cutetoxicguy/status/2127301256213323853)
- **相关链接：** [zombico/mojulo](https://github.com/zombico/mojulo)
- **作者：** CuteGuy（@cutetoxicguy）
- **发布日期：** 整理未给出确切发布日；YAML `published` 使用收录日 2026-11-30（Asia/Shanghai）
- **收录日期：** 2026-11-30（Asia/Shanghai）
- **收录来自：** X 建模帖助手「今晚的 3D 建模帖整理」2026-11-30 第 6 条
- **适用场景：** 可编辑、可重建的室内外、城市和可玩场景。把空间写成配方，而不是只拿到一张图转一次模。复杂结果仍需美术和玩法验收。
- **标签：** `工具链` · `场景` · `城市生成` · `Codex` · `Godot` · `Unity`

## 版权与出处

本文整理自作者的公开内容，仅供学习与参考，**不是本仓库作者的原创作品**。转载、改编或商用请遵守原作者和平台的许可；完整原文以源链接为准。[zombico/mojulo](https://github.com/zombico/mojulo) 为 Apache-2.0。

## 可复制的提示词或关键步骤

这是 agent-native 的 3D 编译和编排系统，不是新训练的 3D 基础模型。recipe 是真相来源，改一句可以一致地重生所有依赖物。开发者称可做到字节级可复现。

方法：

```text
你描述物体、角色、环境或游戏 → Agent 写成结构化 recipe → mojulo 编译成 3D。
```

导出 Godot、Unity、Unreal、Blender，以及 GLB、OpenUSD、STL、3MF。本地有 MCP 和仪表盘。需要 Node.js 22.14+。

安装：

```bash
npx mojulo init
```

可选接 Blender、ComfyUI 或外部出模，那些要另装。复杂结果仍需美术和玩法验收。

## 备注

- 整理未给出确切发布日。文件名以及 YAML 的 `published`、`collected` 使用收录日 2026-11-30，不把收录日写成原帖发布时间。
- 这是另一条帖（status 2127301256213323853），与已收录的 Golem MCP 角色管线（status 2126956835617812965）不是同一篇。
- 可选的 Blender、ComfyUI 或外部生成器需要另外安装。整理没有给出这些安装命令，本条不补写。复杂结果仍需美术和玩法验收。
