---
title: 用 Claude Code + Blender MCP 做 16 秒竖屏短片的「3D 导演」提示词要点
source_url: https://x.com/adiix_official/status/2128831802638795052
source_label: 原帖
author: AdiiX（@adiix_official）
published: '2026-12-04'
collected: '2026-12-04'
collected_from: X 建模帖助手「今晚的 3D 建模帖整理（2026-12-04）」第 1 条
summary: 先装 Claude Code、Blender 5.2+、FFmpeg 和 Blender MCP，再按「3D 导演」要点做 16 秒竖屏（1080×1920、30fps、483 帧），分阶段验收后用 blender -b 后台出片。
use_cases: 用 Agent 驱动 Blender 做短片或场景动画。分阶段验收和后台渲染规则可以直接改主题复用。
tags:
- Blender
- Claude
- 提示词
- 场景
- 工作流
group: x
slug: 2026-12-04-adiix-claude-blender-mcp-vertical-short
timezone: Asia/Shanghai
---

# 用 Claude Code + Blender MCP 做 16 秒竖屏短片的「3D 导演」提示词要点

**一句话要点：** 先装 Claude Code、Blender 5.2+、FFmpeg 和 Blender MCP，再按「3D 导演」要点做 16 秒竖屏（1080×1920、30fps、483 帧），分阶段验收后用 blender -b 后台出片。

## 来源信息

- **来源链接：** [原帖](https://x.com/adiix_official/status/2128831802638795052)
- **相关链接：** [mcp-for-blender](https://github.com/ahujasid/mcp-for-blender)
- **相关链接：** [blender-skills](https://github.com/arjun988/blender-skills)
- **相关链接：** [video-to-blender](https://github.com/gokayfem/video-to-blender)
- **相关链接：** [claude-video](https://github.com/bradautomates/claude-video)
- **相关链接：** [FFmpeg](https://github.com/FFmpeg/FFmpeg)
- **作者：** AdiiX（@adiix_official）
- **发布日期：** 整理未给出确切发布日，YAML published 使用收录日（Asia/Shanghai）
- **收录日期：** 2026-12-04（Asia/Shanghai）
- **收录来自：** X 建模帖助手「今晚的 3D 建模帖整理（2026-12-04）」第 1 条
- **适用场景：** 用 Agent 驱动 Blender 做短片或场景动画。分阶段验收和后台渲染规则可以直接改主题复用。
- **标签：** `Blender` · `Claude` · `提示词` · `场景` · `工作流`

## 版权与出处

本文整理自作者的公开内容，仅供学习与参考，**不是本仓库作者的原创作品**。转载、改编或商用请遵守原作者和平台的许可；完整原文以源链接为准。

## 可复制的提示词或关键步骤

整理只给出安装命令和「提示词原文要点」，没有抄出可整段粘贴的完整 PROMPT。下面按整理原文抄录，不补写完整 PROMPT。

先装 Claude Code、Blender 5.2+、FFmpeg 和 Blender MCP，再把整段 PROMPT 丢进空文件夹，让模型自己灰盒、预览、后台渲染到成片。

```text
安装：
- Mac/Linux：`curl -LsSf https://www.mcp-for-blender.com/install.sh | sh`
- Windows：`irm https://www.mcp-for-blender.com/install.ps1 | iex`
- 重启 Claude Code，打开 Blender，再粘贴提示词。

提示词原文要点：你是 3D 导演；做 16 秒竖屏视频（1080×1920、30fps、483 帧）；暗桌上的笔记本正在播放一段 90 年代少年房间、时间崩坏的 Blender 动画；笔记本和桌子也要在 Blender 里建，相机固定，屏幕光照亮键盘；内片 1920×1080、Cycles、运动模糊和景深。先检查 Blender、ffmpeg 和 Blender MCP，并把技能装进 `.claude/skills`；缺东西就停下来说明。然后分阶段：灰盒静帧 → 一张成品质检帧并估渲染时间 → 低分辨率预览 → 成片；每阶段写出最大的 3 个问题再修。渲染必须存成 Python 脚本，不要经 MCP 渲染，用 `blender -b` 后台出 PNG（跳过已有帧），再用 ffmpeg 合成，最后用 ffprobe 检查 `final.mp4`。素材只能是原创或 CC0。
```

## 备注

- 整理未给出确切发布日。文件名以及 YAML 的 `published`、`collected` 使用收录日 2026-12-04，不把收录日写成原帖发布时间。
- 整理只给出「提示词原文要点」，没有抄出可整段粘贴的完整 PROMPT，这里不补写，也没有去原帖补抄。
- 仓库链接按整理列出。其中 blender-skills 是 https://github.com/arjun988/blender-skills ，不要和第 2 条的 EL4CTEO/blender-skills 搞混。
