---
title: 用 Claude Code 和 Blender MCP 做低模女性法师
source_url: https://www.zhihu.com/question/2061446997496935208/answer/2110361123396515269
source_label: 知乎回答
author: 零一猴子
published: '2026-11-29'
collected: '2026-11-30'
collected_from: 知乎助手「2026-11-30 每日整理」
summary: Claude Code 接 mcp-for-blender，用 /mcp 确认连通后先在 Plan 模式写计划，再切到 Auto，按一条低模女性法师提示词分步建模。
use_cases: 用自然语言在 Blender 里做低多边形角色，确认计划后再执行，并用截图或批量改配色返工。精细人物宜先用 Tripo3D 或 Meshy 出模，再回 Blender 减面修形。
tags:
- Blender
- Blender MCP
- Claude Code
- 角色
- 提示词
group: zhihu
slug: 2026-11-29-lingyi-houzi-claude-blender-lowpoly-mage
timezone: Asia/Shanghai
---

# 用 Claude Code 和 Blender MCP 做低模女性法师

**一句话要点：** Claude Code 接 mcp-for-blender，用 /mcp 确认连通后先在 Plan 模式写计划，再切到 Auto，按一条低模女性法师提示词分步建模。

## 来源信息

- **来源链接：** [知乎回答](https://www.zhihu.com/question/2061446997496935208/answer/2110361123396515269)
- **作者：** 零一猴子
- **发布日期：** 2026-11-29（Asia/Shanghai，整理采用的编辑日期）
- **收录日期：** 2026-11-30（Asia/Shanghai）
- **收录来自：** 知乎助手「2026-11-30 每日整理」
- **适用场景：** 用自然语言在 Blender 里做低多边形角色，确认计划后再执行，并用截图或批量改配色返工。精细人物宜先用 Tripo3D 或 Meshy 出模，再回 Blender 减面修形。
- **标签：** `Blender` · `Blender MCP` · `Claude Code` · `角色` · `提示词`

## 版权与出处

本文整理自作者的公开内容，仅供学习与参考，**不是本仓库作者的原创作品**。转载、改编或商用请遵守原作者和平台的许可；完整原文以源链接为准。

## 可复制的提示词或关键步骤

这是一条知乎回答，不是专栏。知乎助手 2026-11-30 的整理写出了下面的接通顺序，并逐字抄出了角色提示词。安装细节比同一天的另两篇更短，部分步骤指向 GitHub 仓库；整理里没有写出的安装命令，下面不补。

```text
环境：
Claude Code 接 mcp-for-blender（ahujasid/mcp-for-blender）。
模型用 GLM-5.4 / GLM-5.3-Flash，也可换 Claude Fable 5.2。

流程（只保留整理里写出的步骤）：
1. 按 GitHub 安装插件。
2. 打开 Blender。
3. 重启 Claude Code。
4. 用 /mcp 确认连通。
5. 先切 Plan 模式（Shift+Tab）写计划，确认后再切 Auto 执行。
6. 之后可用自然语言或截图返工，也可批量改配色。

边界：
- 只适合低模。精细模型很难只靠提示词完成。
- 人物建议先用 Tripo3D / Meshy 图生 3D，再回 Blender 减面、修形。
- Fable 5.2 效果会更好。
```

下面这条角色提示词按整理逐字抄出，可直接改写。

```text
使用 blender，完成一个女性法师角色的建模。整体是一个低模角色，类似 MBTI 16 型人格的人物角色。核心要素：头戴魔法帽、手持魔法杖、身穿魔法袍和长筒袜、有一头卷卷的长发，具体姿势和形象颜色，你可以发挥想象，帮我补充好提示词，然后一步一步操作 blender 完成建模。
```

## 备注

- 整理标明这条回答是免费全文。问题原标题为：token 月底清零，拿来写代码太浪费，还能拿来干点啥「不务正业」的事？整理给出的日期是编辑于 2026-11-29，本篇发布日期采用这一天。
- 安装只写到「按 GitHub 安装插件」。仓库名是整理里的 `ahujasid/mcp-for-blender`。更细的安装命令没有进入整理，这里不编。
- 边界保持整理原意：这条流程只适合低模；要做精细人物，先用 Tripo3D 或 Meshy 图生 3D，再回 Blender 减面、修形。
