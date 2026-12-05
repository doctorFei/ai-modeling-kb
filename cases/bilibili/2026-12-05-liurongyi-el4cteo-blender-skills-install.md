---
title: Blender Agent Skills：给 Codex / Claude 等装上 28 个建模技能
source_url: https://www.bilibili.com/video/BV1HWkhzjEY4/
source_label: B站视频
author: 刘榕易
published: '2026-12-05'
collected: '2026-12-05'
collected_from: B站视频分析助手「今日 B 站建模流程整理（2026-12-05）」第 4 条
summary: 按 EL4CTEO/blender-skills 官方安装命令，给 Codex 或 Claude Code 装上 28 个 Blender 建模技能，要求 Blender 5.2 LTS 或更新。README 给出三条示例指令。四轮实测的完整任务提示词没有出现，这里不编造。
use_cases: 给 Codex、Claude Code 或其他助手安装 EL4CTEO/blender-skills，并用 README 的箱子、绑定和雨夜街道示例试跑。
tags:
- Blender
- Codex
- 工具链
group: bilibili
slug: 2026-12-05-liurongyi-el4cteo-blender-skills-install
timezone: Asia/Shanghai
---

# Blender Agent Skills：给 Codex / Claude 等装上 28 个建模技能

**一句话要点：** 按 EL4CTEO/blender-skills 官方安装命令，给 Codex 或 Claude Code 装上 28 个 Blender 建模技能，要求 Blender 5.2 LTS 或更新。README 给出三条示例指令。四轮实测的完整任务提示词没有出现，这里不编造。

## 来源信息

- **来源链接：** [B站视频](https://www.bilibili.com/video/BV1HWkhzjEY4/)
- **相关链接：** [EL4CTEO/blender-skills](https://github.com/EL4CTEO/blender-skills)
- **作者：** 刘榕易
- **发布日期：** 2026-12-05（Asia/Shanghai）
- **收录日期：** 2026-12-05（Asia/Shanghai）
- **收录来自：** B站视频分析助手「今日 B 站建模流程整理（2026-12-05）」第 4 条
- **适用场景：** 给 Codex、Claude Code 或其他助手安装 EL4CTEO/blender-skills，并用 README 的箱子、绑定和雨夜街道示例试跑。
- **标签：** `Blender` · `Codex` · `工具链`

## 版权与出处

本文整理自作者的公开内容，仅供学习与参考，**不是本仓库作者的原创作品**。转载、改编或商用请遵守原作者和平台的许可；完整原文以源链接为准。

## 可复制的提示词或关键步骤

B站视频分析助手的整理写明：视频标题为「Astra 6.2装上 Blender Skills，能做到什么程度？四轮实测」。2 分 43 秒，2026-12-05 15:06（北京时间）发布。原片是四轮写实镜头实测（有参考图 / 无参考图、换模型与材质、局部流体）。结论写在简介里：能自动搭景、安排镜头和剪辑，但近景玩具感、轮胎卷水仍不理想；第三、四轮用了外部模型、FLIP Fluids 和后期，不能都算在 Skill 上。四轮任务的完整提示词没有完整出现在简介或清口号播里，这里不编造。可复用安装与示例来自简介指向的官方仓库，并已打开 README：[https://github.com/EL4CTEO/blender-skills](https://github.com/EL4CTEO/blender-skills)

仓库写成 EL4CTEO/blender-skills，不要写成 arjun988/blender-skills。

官方安装原文：

Codex：

```bash
codex plugin marketplace add EL4CTEO/blender-skills
codex plugin add blender-agent-skills@blender-agent-skills
```

Claude Code：

```text
/plugin marketplace add EL4CTEO/blender-skills
/plugin install blender-agent-skills@blender-agent-skills
```

也可用 `npx @el4cteo/blender-skills --agent all`，或克隆后运行 `install/install.sh`（Windows 为 `install/install.ps1`）。要求 Blender 5.2 LTS 或更新。

仓库 README 的示例指令原文：

```text
Make a game-ready crate for Unreal with baked normals and LODs.

Rig this character with Rigify and export it to Unity with a walk cycle.

Make this street a rainy night with puddles and lightning.
```

## 备注

- 四轮实测的完整任务提示词没有出现，没有编造。简介里的结论只说明实测范围：能自动搭景、安排镜头和剪辑，但近景玩具感、轮胎卷水仍不理想；第三、四轮用了外部模型、FLIP Fluids 和后期，不能都算在 Skill 上。
- 仓库是 [EL4CTEO/blender-skills](https://github.com/EL4CTEO/blender-skills)，不要写成 arjun988/blender-skills。
- 库里已有同一仓库的 X 案例 `cases/x/2026-12-04-superfang-el4cteo-blender-skills-recipes.md`（方知微）。那条整理未给出安装或调用命令。本条是另一条 B 站视频、另一位作者，没有并入或覆盖那条。安装命令以本条为准，配方坑以那条为准。
- 视频可免费观看，整理写明未见付费墙。
