---
title: Fable 5.2 在 Unreal 5.8 重建雨夜街头：9 步工作流
source_url: https://x.com/rewind02/status/2127733426195247188
source_label: 原帖
author: rewind（@rewind02）
published: '2026-12-01'
collected: '2026-12-01'
collected_from: X 建模帖助手「今晚的 3D 建模帖整理」2026-12-01 第 3 条
summary: 场景在 RTX 4090 上实时运行。核心原则是让 Claude 走 Python 脚本，不要靠点击；脚本可重跑、可改，屏幕操控只留给脚本到不了的少数设置。
use_cases: 写实城市街道、雨夜/霓虹场景、要在 Unreal 里实时跑的关卡。
tags:
- Unreal
- Blender
- 场景
- 工作流
- 城市生成
group: x
slug: 2026-12-01-rewind02-fable-ue5-rainy-street
timezone: Asia/Shanghai
---

# Fable 5.2 在 Unreal 5.8 重建雨夜街头：9 步工作流

**一句话要点：** 场景在 RTX 4090 上实时运行。核心原则是让 Claude 走 Python 脚本，不要靠点击；脚本可重跑、可改，屏幕操控只留给脚本到不了的少数设置。

## 来源信息

- **来源链接：** [原帖](https://x.com/rewind02/status/2127733426195247188)
- **作者：** rewind（@rewind02）
- **发布日期：** 整理未给出确切发布日；YAML `published` 使用收录日 2026-12-01（Asia/Shanghai）
- **收录日期：** 2026-12-01（Asia/Shanghai）
- **收录来自：** X 建模帖助手「今晚的 3D 建模帖整理」2026-12-01 第 3 条
- **适用场景：** 写实城市街道、雨夜/霓虹场景、要在 Unreal 里实时跑的关卡。
- **标签：** `Unreal` · `Blender` · `场景` · `工作流` · `城市生成`

## 版权与出处

本文整理自作者的公开内容，仅供学习与参考，**不是本仓库作者的原创作品**。转载、改编或商用请遵守原作者和平台的许可；完整原文以源链接为准。

## 可复制的提示词或关键步骤

场景在 RTX 4090 上实时运行。核心原则：让 Claude 走 Python 脚本，不要靠点击；脚本可重跑、可改，屏幕操控只留给脚本到不了的少数设置。

步骤（按原文）：

```text
1. Seedream：为载具、街道家具、招牌等道具出参考图
2. Tripo：参考图转 3D 道具
3. Blender + MCP：Fable 建建筑、立面和街道部件
4. Unreal 5.8 + Python：Fable 写脚本，用这些部件搭关卡
5. Unreal 5.8 + Python：灯光、材质、相机全部脚本化
6. Unreal 5.8：Fable 用屏幕操控微调脚本到不了的烟雾参数
7. Fable 5.2：雨系统——地面水花、玻璃和车身的雨痕、被风吹起的碎屑
8. Suno + Fable 5.2：音乐和声音
9. 你来对比参考静帧并给修改意见
```

## 备注

- 整理未给出确切发布日。文件名以及 YAML 的 `published`、`collected` 使用收录日 2026-12-01，不把收录日写成原帖发布时间。
- 这不是已收录的 rewind 手绘山谷九步（`cases/x/2026-11-13-rewind-handdrawn-valley-nine-steps.md`，status 2121216070375612527）。九步按原文抄，没有补脚本。
- 整理写到同一思路也可收到 Godot / Unity，只是第 4–6 步要换成对应引擎的脚本接口。本条不补那些接口。
