---
title: Tripo Studio MCP：在 Codex 里用已有 Studio 积分出模
source_url: https://x.com/cutetoxicguy/status/2127148203275419826
source_label: 原帖
author: CuteGuy（@cutetoxicguy）
published: '2026-11-30'
collected: '2026-11-30'
collected_from: X 建模帖助手「今晚的 3D 建模帖整理」2026-11-30 第 7 条
summary: 两条 Codex 命令把已有 Tripo Studio 积分接到 MCP，浏览器里完成授权。生成资产仍消耗积分，不要和 CLI、本地 MCP、插件或开发者 API 搞混。
use_cases: 在写游戏或场景代码的同一会话里出资产，再接到本地 Blender 质检。生成资产仍消耗 Tripo Studio 积分。
tags:
- Tripo
- MCP
- Codex
- 工具链
- 游戏资产
group: x
slug: 2026-11-30-cutetoxicguy-tripo-studio-mcp
timezone: Asia/Shanghai
---

# Tripo Studio MCP：在 Codex 里用已有 Studio 积分出模

**一句话要点：** 两条 Codex 命令把已有 Tripo Studio 积分接到 MCP，浏览器里完成授权。生成资产仍消耗积分，不要和 CLI、本地 MCP、插件或开发者 API 搞混。

## 来源信息

- **来源链接：** [原帖](https://x.com/cutetoxicguy/status/2127148203275419826)
- **相关链接：** [官方说明](https://www.tripo3d.ai/blog/ai-mcp)
- **作者：** CuteGuy（@cutetoxicguy）
- **发布日期：** 整理未给出确切发布日；YAML `published` 使用收录日 2026-11-30（Asia/Shanghai）
- **收录日期：** 2026-11-30（Asia/Shanghai）
- **收录来自：** X 建模帖助手「今晚的 3D 建模帖整理」2026-11-30 第 7 条
- **适用场景：** 在写游戏或场景代码的同一会话里出资产，再接到本地 Blender 质检。生成资产仍消耗 Tripo Studio 积分。
- **标签：** `Tripo` · `MCP` · `Codex` · `工具链` · `游戏资产`

## 版权与出处

本文整理自作者的公开内容，仅供学习与参考，**不是本仓库作者的原创作品**。转载、改编或商用请遵守原作者和平台的许可；完整原文以源链接为准。官方说明见 [Tripo AI MCP](https://www.tripo3d.ai/blog/ai-mcp)。

## 可复制的提示词或关键步骤

不需要另开开发者 API Key，走已有 Tripo Studio 积分。Codex、Claude Code、Cursor 都可以按官方说明调用。下面只抄整理里给出的 Codex 安装和一条示例指令。

Codex 安装（原文）：

```bash
codex mcp add tripo --url https://msapi.tripo3d.ai/mcp --oauth-client-id studio-codex
codex mcp login tripo
```

浏览器里完成 Studio 授权。

示例指令：

```text
Create a stylized medieval treasure chest, generate the model, and show me the result before adding it to my game
```

生成资产仍消耗积分，MCP 本身不免费。不要和 Tripo CLI、CLI 自带的本地 MCP、Codex Tripo 插件、开发者 API 搞混，认证和工作流都不一样。

## 备注

- 整理未给出确切发布日。文件名以及 YAML 的 `published`、`collected` 使用收录日 2026-11-30，不把收录日写成原帖发布时间。
- 生成资产仍消耗积分，MCP 本身不免费。不要和 Tripo CLI、CLI 自带的本地 MCP、Codex Tripo 插件、开发者 API 搞混。
- 整理建议和本地 Blender 质检串起来。同批 Terry L. 的网格质检与自动 LOD 是另一篇，见 `cases/x/2026-11-30-terrylinooo-blender-skills-tripo-qa-lod.md`。
