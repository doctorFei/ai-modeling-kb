---
title: Omni3D Studio：一个 Skill 接入 18 套三维引擎（开源仓库）
source_url: https://www.bilibili.com/video/BV1cukezWExU/
source_label: B站视频
author: 不吃苹果的赫萝
published: '2026-12-05'
collected: '2026-12-05'
collected_from: B站视频分析助手「今日 B 站建模流程整理（2026-12-05）」第 3 条
summary: Omni3D Studio 不是视频生成模型，而是用 Skill 驱动真实 3D 管线，接入 Blender、Houdini、UE5、Godot 4、After Effects 等。安装命令按官方 README 抄录，规划任务调用 o3d route 并带 enrich 与 tier。原片那句具体 brief 没有出现，这里不补写。
use_cases: 在 Windows 或跨平台按官方命令安装 holoiallo/omni3d-studio，再用 o3d route 把一句 brief 交给已接入的三维引擎。
tags:
- Blender
- 工具链
- 提示词
group: bilibili
slug: 2026-12-05-holoiallo-omni3d-studio-skill
timezone: Asia/Shanghai
---

# Omni3D Studio：一个 Skill 接入 18 套三维引擎（开源仓库）

**一句话要点：** Omni3D Studio 不是视频生成模型，而是用 Skill 驱动真实 3D 管线，接入 Blender、Houdini、UE5、Godot 4、After Effects 等。安装命令按官方 README 抄录，规划任务调用 o3d route 并带 enrich 与 tier。原片那句具体 brief 没有出现，这里不补写。

## 来源信息

- **来源链接：** [B站视频](https://www.bilibili.com/video/BV1cukezWExU/)
- **相关链接：** [omni3d-studio（MIT）](https://github.com/holoiallo/omni3d-studio)
- **作者：** 不吃苹果的赫萝
- **发布日期：** 2026-12-05（Asia/Shanghai）
- **收录日期：** 2026-12-05（Asia/Shanghai）
- **收录来自：** B站视频分析助手「今日 B 站建模流程整理（2026-12-05）」第 3 条
- **适用场景：** 在 Windows 或跨平台按官方命令安装 holoiallo/omni3d-studio，再用 o3d route 把一句 brief 交给已接入的三维引擎。
- **标签：** `Blender` · `工具链` · `提示词`

## 版权与出处

本文整理自作者的公开内容，仅供学习与参考，**不是本仓库作者的原创作品**。转载、改编或商用请遵守原作者和平台的许可；完整原文以源链接为准。omni3d-studio 仓库为 MIT 许可。

## 可复制的提示词或关键步骤

B站视频分析助手的整理写明：视频标题为「一句话生成3D视频的上限在哪？一个skill接入18套软件引擎！」。43 秒，2026-12-05 17:41（北京时间）发布。原片本身是夜雨公路跑车的成片展示，画面没有打出那句「一句话」的原文，也未见官方字幕。可复用方法来自简介和 UP 主本人评论指向的 MIT 仓库，并已打开仓库 README 与 SKILL 说明。原片那句具体 brief 没有出现在简介、评论或画面里，这里不补写。

仓库：[https://github.com/holoiallo/omni3d-studio](https://github.com/holoiallo/omni3d-studio)

官方 README 写明：这不是视频生成模型，而是用 Skill 驱动真实 3D 管线；接入 Blender、Houdini、UE5、Godot 4、After Effects，以及 Project Chrono、Genesis、MuJoCo、Hunyuan3D-2mini、Build123d 等。Windows 安装原文如下。

PowerShell 一键向导：

```powershell
irm https://raw.githubusercontent.com/holoiallo/omni3d-studio/main/scripts/install-windows.ps1 | iex
```

克隆后静默安装：

```powershell
git clone https://github.com/holoiallo/omni3d-studio.git
cd omni3d-studio
.\scripts\install-windows.ps1 -NonInteractive -Profile standard -Software "core" -Assets "studio-hdri,pbr-essentials"
```

跨平台手动安装：

```bash
git clone https://github.com/holoiallo/omni3d-studio.git
cd omni3d-studio
python -X utf8 -m o3d setup --profile standard --add-to-path
python -X utf8 install.py --target all --detected-only
o3d doctor --smoke --json
```

SKILL 说明里，规划任务的调用是 `o3d route "<user brief>" --enrich --tier <lite|pro|ultra>`，也可注册到 Codex、Claude Code、Cursor、Antigravity、WorkBuddy 等。

## 备注

- 安装命令与整理中的代码块逐字一致。
- 原片那句具体 brief 没有出现，没有补写。调用式里的 `<user brief>` 只是 SKILL 说明中的占位符。
- 与已收录的 city-sandbox 案例同类，都是用 Skill 接入本机三维流程，但是另一条视频、另一个仓库，没有合并。
- 视频可免费观看，整理写明未见付费墙。
