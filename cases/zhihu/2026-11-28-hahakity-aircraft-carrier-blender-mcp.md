---
title: 用 AI 控制 Blender 造一艘 3D 航空母舰：参考图对照与参数化脚本
source_url: https://zhuanlan.zhihu.com/p/2082224642601792765
source_label: 知乎专栏原文
author: hahakity
published: null
collected: '2026-11-28'
collected_from: 知乎助手首批「有明确操作流程以及提示词」的免费帖，2026-11-28
summary: DeepSeek + Blender MCP 的参数化对照流程：先搭骨架再细化，正交视图和参考图叠比，并写清官方/社区 MCP 混用会连不上。
use_cases: 大型硬表面载具或舰船：按参考图用 bpy 脚本分阶段建模，并用正交叠图验收。
tags:
- Blender
- Blender MCP
- DeepSeek
- 硬表面
- 参考图验收
group: zhihu
slug: 2026-11-28-hahakity-aircraft-carrier-blender-mcp
timezone: Asia/Shanghai
---

# 用 AI 控制 Blender 造一艘 3D 航空母舰：参考图对照与参数化脚本

**一句话要点：** DeepSeek + Blender MCP 的参数化对照流程：先搭骨架再细化，正交视图和参考图叠比，并写清官方/社区 MCP 混用会连不上。

## 来源信息

- **来源链接：** [知乎专栏原文](https://zhuanlan.zhihu.com/p/2082224642601792765)
- **作者：** hahakity
- **发布日期：** 未在整理记录中核对
- **收录日期：** 2026-11-28（Asia/Shanghai）
- **收录来自：** 知乎助手首批「有明确操作流程以及提示词」的免费帖，2026-11-28
- **适用场景：** 大型硬表面载具或舰船：按参考图用 bpy 脚本分阶段建模，并用正交叠图验收。
- **标签：** `Blender` · `Blender MCP` · `DeepSeek` · `硬表面` · `参考图验收`

## 版权与出处

本文整理自作者的公开内容，仅供学习与参考，**不是本仓库作者的原创作品**。转载、改编或商用请遵守原作者和平台的许可；完整原文以源链接为准。

## 可复制的提示词或关键步骤

知乎助手写明：这篇流程完整，但主要是参考图对照加参数化 bpy 脚本，**不是大段聊天提示词**。对话里没有抄录脚本原文。下面只保留已整理的步骤。

1. 先搭骨架，再细化。
2. 用正交视图和参考图叠比验收。
3. 工具路径是 DeepSeek + Blender MCP。
4. 坑：官方 MCP 和社区 MCP 混用会连不上。

## 备注

- 完整 bpy 脚本和对照截图在原文中。专栏页在本批抓取时返回 403，未补录脚本。
- 知乎助手首批里另外提到的「用 Codex 连接 Blender，我做了一块可以走进楼宇的大屏」「从一帧《鸣潮》到 UE 工程」「使用 Codex 来进行 UE5 的开发」在按「有明确操作流程以及提示词」收窄后，没有作为优先篇目展开，本批暂不收入，以免写成只有链接的空案例。
