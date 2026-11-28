---
title: 概念图到上架：ComfyUI → TripoSR → Blender → Godot 的开源链
source_url: https://x.com/octopusaia/status/2126392558431723633
source_label: 原帖
author: 章鱼爪铺（@octopusaia）
published: '2026-11-28'
collected: '2026-11-28'
collected_from: X 建模帖助手「可复用 3D 建模帖整理｜2026-11-28」第 4 条
summary: 用 10 个开源工具串起「概念图转 3D、修模绑骨、搭玩法、配音、优化」的一人游戏链，并写了每个工具的第一步。
use_cases: 独立游戏从概念图到可玩原型的工具选型；3D 段可作为「图生 3D 后再进 Blender 修」的参考。
tags:
- ComfyUI
- TripoSR
- Blender
- Godot
- 工具链
- 独立游戏
group: x
slug: 2026-11-28-comfyui-triposr-blender-godot-chain
timezone: Asia/Shanghai
---

# 概念图到上架：ComfyUI → TripoSR → Blender → Godot 的开源链

**一句话要点：** 用 10 个开源工具串起「概念图转 3D、修模绑骨、搭玩法、配音、优化」的一人游戏链，并写了每个工具的第一步。

## 来源信息

- **来源链接：** [原帖](https://x.com/octopusaia/status/2126392558431723633)
- **作者：** 章鱼爪铺（@octopusaia）
- **发布日期：** 2026-11-28（Asia/Shanghai）
- **收录日期：** 2026-11-28（Asia/Shanghai）
- **收录来自：** X 建模帖助手「可复用 3D 建模帖整理｜2026-11-28」第 4 条
- **适用场景：** 独立游戏从概念图到可玩原型的工具选型；3D 段可作为「图生 3D 后再进 Blender 修」的参考。
- **标签：** `ComfyUI` · `TripoSR` · `Blender` · `Godot` · `工具链` · `独立游戏`

## 版权与出处

本文整理自作者的公开内容，仅供学习与参考，**不是本仓库作者的原创作品**。转载、改编或商用请遵守原作者和平台的许可；完整原文以源链接为准。

## 可复制的提示词或关键步骤

原帖没有给出可直接粘贴的建模提示词，但把整条链和每个工具的「第一步」写清楚了。下面按原文整理。

### 整条链（6 步）

概念图（ComfyUI）→ 转 3D（TripoSR）→ 修模绑骨（Blender）→ 搭玩法（Godot）→ 配音（OpenVoice / RVC）→ 最后优化（Antigravity）。

声音和交互可以并行：Whisper 做语音控制，Stable Baselines3 和 Unity ML-Agents 训练 NPC。作者提到用 Antigravity + Opus 5.5 做过优化。

### 10 个开源工具与第一步

1. **Godot**（MIT）— 游戏引擎。第一步：在 http://godotengine.org 下载编辑器，新建项目，选 2D 或 3D，语言默认 GDScript。仓库：https://github.com/godotengine/godot
2. **Ren'Py** — 视觉小说 / 互动剧情。第一步：在 http://renpy.org 创建新工程，剧本是带缩进的纯文本。仓库：https://github.com/renpy/renpy
3. **ComfyUI**（GPL-3.0）— AI 游戏美术，可批量出图。第一步：GitHub 下整合包，浏览器打开 `127.0.0.1:8188`，先跑通自带的文生图基础工作流，出一张角色概念图。仓库：https://github.com/Comfy-Org/ComfyUI
4. **TripoSR**（MIT）— 一张图生成 3D 模型。第一步：先看仓库在线演示，传一张 ComfyUI 刚出的概念图，满意再装本地版。仓库：https://github.com/VAST-AI-Research/TripoSR
5. **Blender** — 修模型、绑骨骼、做动画。第一步：把 TripoSR 导出的模型拖进来，先修穿帮，再绑骨骼做几个基础动作。仓库：https://github.com/blender/blender
6. **OpenVoice**（MIT）— 克隆声音、控制语气。第一步：按 README 建环境，准备几秒参考音频，先克隆第一个角色的声音。仓库：https://github.com/myshell-ai/OpenVoice
7. **RVC**（MIT）— 把自己的录音转成目标音色。第一步：下载整合包，录一段自己的声音，选预训练模型先转一句。仓库：https://github.com/RVC-Project/Retrieval-based-Voice-Conversion-WebUI
8. **Whisper**（MIT）— 语音识别 / 语音控制。第一步：`pip install -U openai-whisper`，再跑 `whisper 录音.mp3 --model base --language zh`。仓库：https://github.com/openai/whisper
9. **Stable Baselines3**（MIT）— 强化学习训练游戏 AI。第一步：`pip install stable-baselines3`，先跑通仓库示例再套到自己的玩法。仓库：https://github.com/DLR-RM/stable-baselines3
10. **Unity ML-Agents** — 训练 NPC。第一步：用 Package Manager 安装 ml-agents，按官方示例先让一个 NPC 学会走路。仓库：https://github.com/Unity-Technologies/ml-agents

### 作者的三个提醒

1. 导出成微信小游戏之前，先在真机上把整条链路跑通。
2. 声音克隆要用自己的声音，或拿到授权的声音。
3. 若做内购，要提前了解版号等相关政策。

作者还强调：先跑通一个小游戏到上线，不要等完美再上线。

## 备注

- 原帖是工具链导览，不是某一场景的逐步建模教程。星标数字会过时，以各仓库当时页面为准。
- 配音、语音克隆涉及授权与法律问题，使用时需自行遵守。
