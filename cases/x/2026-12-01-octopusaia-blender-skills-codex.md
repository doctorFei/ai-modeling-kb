---
title: 94 个 Blender 技能包：让 Codex 直接在 Blender 里做游戏资产
source_url: https://x.com/octopusaia/status/2127727158064038163
source_label: 原帖
author: 章鱼8爪铺（@octopusaia）
published: '2026-12-01'
collected: '2026-12-01'
collected_from: X 建模帖助手「今晚的 3D 建模帖整理」2026-12-01 第 1 条
summary: 这些技能不是插件、也不是点菜单教程，而是写给代码助手的指令包，必须先接通 Blender MCP；仓库是 arjun988/blender-skills（MIT，当前 1.3.0）。
use_cases: 用 Codex / Cursor 在 Blender 里做游戏资产、场景、风格化或按图还原。
tags:
- Blender
- Codex
- 工具链
- 游戏资产
- 场景
group: x
slug: 2026-12-01-octopusaia-blender-skills-codex
timezone: Asia/Shanghai
---

# 94 个 Blender 技能包：让 Codex 直接在 Blender 里做游戏资产

**一句话要点：** 这些技能不是插件、也不是点菜单教程，而是写给代码助手的指令包，必须先接通 Blender MCP；仓库是 arjun988/blender-skills（MIT，当前 1.3.0）。

## 来源信息

- **来源链接：** [原帖](https://x.com/octopusaia/status/2127727158064038163)
- **相关链接：** [arjun988/blender-skills](https://github.com/arjun988/blender-skills)
- **作者：** 章鱼8爪铺（@octopusaia）
- **发布日期：** 整理未给出确切发布日；YAML `published` 使用收录日 2026-12-01（Asia/Shanghai）
- **收录日期：** 2026-12-01（Asia/Shanghai）
- **收录来自：** X 建模帖助手「今晚的 3D 建模帖整理」2026-12-01 第 1 条
- **适用场景：** 用 Codex / Cursor 在 Blender 里做游戏资产、场景、风格化或按图还原。
- **标签：** `Blender` · `Codex` · `工具链` · `游戏资产` · `场景`

## 版权与出处

本文整理自作者的公开内容，仅供学习与参考，**不是本仓库作者的原创作品**。转载、改编或商用请遵守原作者和平台的许可；完整原文以源链接为准。整理写明该仓库为 MIT 许可。

## 可复制的提示词或关键步骤

这些技能不是插件、也不是点菜单教程，而是写给代码助手的指令包，必须先接通 Blender MCP 才能跑。仓库开源（MIT），2026 年 7 月建仓，当前 1.3.0，带 175 个以上参考文件；Cursor、Claude Code、Kiro、Codex 共用一套。帖文没贴仓库链接；对照「94 个技能、四个助手、1.3.0、175 个参考、插件上架审核中」等描述，核实为 [arjun988/blender-skills](https://github.com/arjun988/blender-skills)。

安装分三步（按原帖）：

1. 克隆仓库，把技能文件夹拷进项目：Claude Code → `.claude/skills`；Cursor → `.cursor/skills`；Kiro 拷到技能目录后重启；Codex 拷到技能路径或做软链。
2. 装 `uv`；Blender 里装 BlenderMCP 插件；侧边栏按 N，点 Connect to Claude；重启代码助手。
3. 直接用中文下指令。助手会先出生产简报，再按序调技能，最后做导出检查。

可复制提示词（原文）：

```text
做一个能进游戏的科幻板条箱，1500面，真实质感，导出FBX
做一把能进游戏的科幻步枪，3000面
把这个生物雕塑重拓扑到15000面，能绑骨骼做动画
导出到虚幻引擎
按低多边形风格做，参考PS1时代游戏
按这张图还原，工业飞船，先分析再建
```

现成三条链：科幻步枪 3000 面（硬表面→UV→材质→优化→导出）；恐怖走廊（风格→环境→灯光→导出）；生物重拓扑 15000 面预算（重拓扑→UV→贴图→绑定）。还支持几何节点散布，以及 FBX / GLTF / OBJ / USD / Alembic，另有 Unity、Unreal、Godot 专用出口。作者提醒：先装「总指挥」再加你要的那一组，用小道具跑通再上大场景；这篇是按文档整理的，作者没有替你跑完整条链。

## 备注

- 整理未给出确切发布日。文件名以及 YAML 的 `published`、`collected` 使用收录日 2026-12-01，不把收录日写成原帖发布时间。
- 这是 [arjun988/blender-skills](https://github.com/arjun988/blender-skills)（94 个技能，1.3.0）。不要和已收录的 EL4CTEO/blender-skills（28 个技能，如 tanp9jo / terrylinooo 案例）搞混。整理说明帖文没贴仓库链接，是对照描述核实的。
- 作者按文档整理，没有替读者跑完整条链。上面的提示词按原文抄，没有补写。
- 这是另一条帖（status 2127727158064038163），不是已收录的概念图到上架开源链（status 2126392558431723633）。
