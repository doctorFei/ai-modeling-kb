---
title: 一张原画做成可编辑 3D 模型：Forge3d（Codex Skill）
source_url: https://www.bilibili.com/video/BV1JUs86EESC/
source_label: B站视频
author: 究极凯文
published: '2026-11-19'
collected: '2026-11-29'
collected_from: B站视频分析助手「今日 B 站建模流程整理（2026-11-29）」第 1 条
summary: 用开源的 Forge3d Codex Skill，把正侧背三视图或机甲原画做成可编辑的 Blender 模型或 Blockbench 方块模型；安装、起始提示词和五步分件路径抄自置顶评论与仓库说明。
use_cases: 有正侧背三视图或机甲设定图时，把 Forge3d 装成 Codex Skill，按参考测量、列部件、blockout、反复分件，再交付可编辑的 .blend 或 .bbmodel。复杂任务优先 GPT-6.2-Astra 主控、GPT-6.2-Sol 分件。
tags:
- Forge3d
- Codex
- Blender
- Blockbench
- 提示词
group: bilibili
slug: 2026-11-19-jijikaiwen-forge3d-codex-skill
timezone: Asia/Shanghai
---

# 一张原画做成可编辑 3D 模型：Forge3d（Codex Skill）

**一句话要点：** 用开源的 Forge3d Codex Skill，把正侧背三视图或机甲原画做成可编辑的 Blender 模型或 Blockbench 方块模型；安装、起始提示词和五步分件路径抄自置顶评论与仓库说明。

## 来源信息

- **来源链接：** [B站视频](https://www.bilibili.com/video/BV1JUs86EESC/)
- **相关链接：** [forge3d（MIT）](https://github.com/quasar2333/forge3d)
- **作者：** 究极凯文
- **发布日期：** 2026-11-19（Asia/Shanghai）
- **收录日期：** 2026-11-29（Asia/Shanghai）
- **收录来自：** B站视频分析助手「今日 B 站建模流程整理（2026-11-29）」第 1 条
- **适用场景：** 有正侧背三视图或机甲设定图时，把 Forge3d 装成 Codex Skill，按参考测量、列部件、blockout、反复分件，再交付可编辑的 .blend 或 .bbmodel。复杂任务优先 GPT-6.2-Astra 主控、GPT-6.2-Sol 分件。
- **标签：** `Forge3d` · `Codex` · `Blender` · `Blockbench` · `提示词`

## 版权与出处

本文整理自作者的公开内容，仅供学习与参考，**不是本仓库作者的原创作品**。转载、改编或商用请遵守原作者和平台的许可；完整原文以源链接为准。Forge3d 仓库为 MIT 许可。

## 可复制的提示词或关键步骤

B站视频分析助手的整理写明：可复用方法来自作者 2026-11-20 的置顶评论，以及当时打开的仓库 README 与 `forge3d/SKILL.md`。下面按整理原文抄录，不展开 Skill 全文。

置顶评论（2026-11-20）：

```text
复杂的活推荐 6.2 Astra 主控、6.2 Sol 分件。全程用 6.2 Sol 也能跑。源码、安装方法和实测对比都在 GitHub（MIT）： https://github.com/quasar2333/forge3d 求 star
```

仓库 README 中的安装步骤：

```bash
git clone https://github.com/quasar2333/forge3d.git
cd forge3d
python3 forge3d/scripts/f3d.py doctor
```

复制 Skill 文件夹（README 原文）：

```text
再把内层 forge3d/ 文件夹（带 SKILL.md 的那层）复制到项目里的 .agents/skills/forge3d/，或放到 ~/.agents/skills/forge3d/ 供多个项目使用。本地需要 Python 3 和 uv（或带 pip 的 Python 3.13）。启动脚本会单独安装 headless Blender 的 Python 运行环境；本地建模不要求先装 Blender 桌面版。
```

起始提示词（README 原文）：

```text
用 $forge3d 照这张正侧背三视图做一个 Blender 模型。请交付可编辑的 .blend、三视图和一张斜视渲染。

用 $forge3d 把这张机甲图做成 Blockbench 方块模型，分件保留，输出 .bbmodel。
```

推荐配置与置顶一致（README）：

```text
复杂、有明确参考图的任务，优先用 GPT-6.2-Astra 主控 + GPT-6.2-Sol 分件；只用 Sol 也能走完整流程。
```

分件主路径（来自 `forge3d/SKILL.md`，不是视频原话）：

```text
按顺序 (1) f3d ref 测量参考图；(2) 列出部件；(3) 写 blockout.py 并 f3d blockout；(4) 反复 f3d next，由子代理做分件与评审；(5) model.py、f3d build 后交付。完整指令以仓库为准。
```

## 备注

- 这条 38 秒视频本身是效果展示，简介只有交流群号。可复用方法来自作者置顶评论，以及整理时打开的仓库 README 与 Skill 说明。
- Forge3d 的代码和流程可免费获取（MIT），Codex 的模型用量走自己的账户。
- 复杂角色的骨骼、动画和生产级拓扑需要另外约定。
