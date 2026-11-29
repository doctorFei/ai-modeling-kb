---
title: 给 Codex / Claude Code 装上 28 项 Blender 专业技能
source_url: https://x.com/Tanp9jo/status/2126984106911351038
source_label: 原帖
author: yedu 野渡 AI（@Tanp9jo）
published: '2026-11-29'
collected: '2026-11-29'
collected_from: X 建模帖助手「今晚的 3D 建模帖整理」2026-11-29 第 2 条
summary: 开源 blender-skills（MIT）把硬表面、重拓扑、绑定、材质、导出和质检封装成 Agent Skills，可用官方脚本装给 Codex 与 Claude Code。
use_cases: 把生成式模型的初稿加工成可进引擎的资产，包括重拓扑、UV、绑定、材质、质检和导出。复杂任务仍需人工验收。
tags:
- Blender
- 工具链
- Codex
- Claude Code
- Unity
- 游戏资产
group: x
slug: 2026-11-29-tanp9jo-blender-skills
timezone: Asia/Shanghai
---

# 给 Codex / Claude Code 装上 28 项 Blender 专业技能

**一句话要点：** 开源 blender-skills（MIT）把硬表面、重拓扑、绑定、材质、导出和质检封装成 Agent Skills，可用官方脚本装给 Codex 与 Claude Code。

## 来源信息

- **来源链接：** [原帖](https://x.com/Tanp9jo/status/2126984106911351038)
- **相关链接：** [EL4CTEO/blender-skills](https://github.com/EL4CTEO/blender-skills)
- **作者：** yedu 野渡 AI（@Tanp9jo）
- **发布日期：** 整理未给出确切发布日；YAML `published` 使用收录日 2026-11-29（Asia/Shanghai）
- **收录日期：** 2026-11-29（Asia/Shanghai）
- **收录来自：** X 建模帖助手「今晚的 3D 建模帖整理」2026-11-29 第 2 条
- **适用场景：** 把生成式模型的初稿加工成可进引擎的资产，包括重拓扑、UV、绑定、材质、质检和导出。复杂任务仍需人工验收。
- **标签：** `Blender` · `工具链` · `Codex` · `Claude Code` · `Unity` · `游戏资产`

## 版权与出处

本文整理自作者的公开内容，仅供学习与参考，**不是本仓库作者的原创作品**。转载、改编或商用请遵守原作者和平台的许可；完整原文以源链接为准。blender-skills 仓库为 MIT 许可。整理写明 GitHub 上当时约 2,900 Star。

## 可复制的提示词或关键步骤

项目把专业 Blender 流程封装成 Agent Skills，支持 Codex、Claude Code、Cursor、Gemini CLI、OpenCode 和 GitHub Copilot。要求 Blender 5.2 LTS 或更高，作者说已在 5.3 上验证。

它覆盖硬表面、人物雕刻与重拓扑、UV、PBR 与烘焙、Geometry Nodes、Rigify、ARKit 52 项表情、动作重定向、服装与毛发、二次元渲染、环境与天气、物理模拟、LOD / 导出（Unity、Unreal、Godot、USD），以及穿插、法线、权重、悬浮部件和贴图异常的质量检测。项目还提供 79 项无界面自动化测试。

和 Blender MCP 的区别（原文思路）：MCP 解决「AI 怎么操作软件」，Skills 解决「AI 该按什么专业标准做完」。即便没有 MCP，Agent 也可以用 Blender 后台模式执行。建议把三者一起用：Codex / Claude Code 负责理解和规划，Skills 提供规范和流程，MCP / Blender Python 负责执行。

安装（macOS / Linux，官方 README）：

```bash
git clone https://github.com/EL4CTEO/blender-skills
./blender-skills/install/install.sh
```

若只用 Codex，可加 `--agent codex`。Windows 用仓库里的 `install.ps1`。默认会装到 `~/.agents/skills`（Codex 会读）和 `~/.claude/skills`。

帖里给的可直接向 Codex 提的需求示例：

```text
1. 把 AI 生成的人物做重拓扑、UV、骨骼绑定，并导出为 Unity 可用角色。
2. 做一个有卡通材质、描边、骨骼和表情控制的二次元角色。
3. 把一批工业设备做网格清理、部件处理和材质优化，导出为 OpenUSD。
4. 检查游戏模型是否有法线错误、异常权重、悬浮零件和贴图缺失。
5. 批量生成商品展示动画，并统一灯光、相机与渲染参数。
```

## 备注

- 整理未给出确切发布日。文件名以及 YAML 的 `published`、`collected` 使用收录日 2026-11-29，不把收录日写成原帖发布时间。当晚整理覆盖 2026-11-28 20:50 至 2026-11-29 20:50（Asia/Shanghai）。
- 整理按覆盖范围描述这 28 项技能，没有逐项列出技能名；这里不补写名单。
- 复杂任务仍需人工验收。
