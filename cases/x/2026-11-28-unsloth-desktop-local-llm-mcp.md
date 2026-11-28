---
title: 用 Unsloth Desktop 让本地模型经 MCP 操作 Blender / UE / Unity
source_url: https://x.com/NFT_Chen/status/2126382718783205672
source_label: 原帖
author: SuSu_酥酥（@NFT_Chen）
published: '2026-11-28'
collected: '2026-11-28'
collected_from: X 建模帖助手「可复用 3D 建模帖整理｜2026-11-28」第 3 条
summary: 把 Unsloth Desktop 与本地 GGUF 模型接到 Blender、Unreal、Unity、Godot 的 MCP，用自然语言在本地驱动引擎。
use_cases: 想在本地、离线条件下让编码助手或本地 LLM 操作 3D 引擎；适合先打通接线，再套用其他案例里的建模提示词。
tags:
- MCP
- Blender
- Unreal
- Unity
- Godot
- 本地模型
- 工具链
group: x
slug: 2026-11-28-unsloth-desktop-local-llm-mcp
timezone: Asia/Shanghai
cover: preview/media/2026-11-28-unsloth-desktop-local-llm-mcp/cover.jpg
images:
  - preview/media/2026-11-28-unsloth-desktop-local-llm-mcp/cover.jpg
video: preview/media/2026-11-28-unsloth-desktop-local-llm-mcp/video.mp4
---

# 用 Unsloth Desktop 让本地模型经 MCP 操作 Blender / UE / Unity

**一句话要点：** 把 Unsloth Desktop 与本地 GGUF 模型接到 Blender、Unreal、Unity、Godot 的 MCP，用自然语言在本地驱动引擎。

## 来源信息

- **来源链接：** [原帖](https://x.com/NFT_Chen/status/2126382718783205672)
- **相关链接：** [Unsloth Desktop 下载页（原帖给出）](https://unsloth.ai/download)
- **作者：** SuSu_酥酥（@NFT_Chen）
- **发布日期：** 2026-11-28（Asia/Shanghai）
- **收录日期：** 2026-11-28（Asia/Shanghai）
- **收录来自：** X 建模帖助手「可复用 3D 建模帖整理｜2026-11-28」第 3 条
- **适用场景：** 想在本地、离线条件下让编码助手或本地 LLM 操作 3D 引擎；适合先打通接线，再套用其他案例里的建模提示词。
- **标签：** `MCP` · `Blender` · `Unreal` · `Unity` · `Godot` · `本地模型` · `工具链`

## 版权与出处

本文整理自作者的公开内容，仅供学习与参考，**不是本仓库作者的原创作品**。转载、改编或商用请遵守原作者和平台的许可；完整原文以源链接为准。

## 可复制的提示词或关键步骤

原帖是接线与上手说明，**没有给出一条完整的建模提示词**。下面保留原文中的引擎范围和 5 步上手流程。

支持的引擎（原文）：Blender 5.1+、Unity 2021.3+、Unreal 5.8+、Godot 4、Roblox Studio，以及只读的 Figma。举例提到可用自然语言生成岛屿、村庄、预制体，并举了 Blender 岛屿、Unreal 村庄、Godot Pong。

硬件方面，原文写 Inkling 2 Mini 4-bit 约 17–18GB，可在普通显卡或统一内存设备上运行。

快速上手（原文 5 步）：

1. 下载并安装 Unsloth Desktop（Win / Mac / Linux）。
2. 在 Model Hub 加载 Inkling 2 Mini（或 Qwen3.8 等强工具调用模型）的 Unsloth GGUF。
3. 安装目标软件的 MCP 插件并启动服务器（Blender 官方插件、Unity MCP、Unreal 内置插件等）。
4. 在 Unsloth 聊天界面的 MCP 菜单中选择对应应用，测试连接后启用。
5. 直接发自然语言提示，看本地 LLM 自主操作引擎。

## 备注

- 本条价值在工具链，不在具体场景做法。要做建筑或道具，请搭配库里其他带完整提示词的案例。
- 原帖引用了其他帖和 Unsloth 官方视频，此处不把引用帖当作已核对的逐步教程。
