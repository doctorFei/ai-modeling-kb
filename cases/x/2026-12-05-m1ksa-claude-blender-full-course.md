---
title: 用 Claude 在 Blender 里从空场景做到可导出模型
source_url: https://x.com/m1ksa444/status/2129172769057185901
source_label: 原帖
author: m1ksa（@m1ksa444）
published: '2026-12-05'
collected: '2026-12-05'
collected_from: X 建模帖助手「今晚的 3D 建模帖整理（2026-12-05）」第 1 条
summary: Claude 不会一次性「生成模型」，而是一步步操作 Blender、自己渲图、再改错；它对能用渲染或测量验收的硬表面（道具、载具、建筑）更快，脸、手、头发要多轮人工把关。
use_cases: 分步搭建、用渲染验收，建筑和道具优先。可直接当成项目简报和质检清单。
tags:
- Blender
- Claude
- 提示词
- 工作流
- 验收
group: x
slug: 2026-12-05-m1ksa-claude-blender-full-course
timezone: Asia/Shanghai
---

# 用 Claude 在 Blender 里从空场景做到可导出模型

**一句话要点：** Claude 不会一次性「生成模型」，而是一步步操作 Blender、自己渲图、再改错；它对能用渲染或测量验收的硬表面（道具、载具、建筑）更快，脸、手、头发要多轮人工把关。

## 来源信息

- **来源链接：** [原帖](https://x.com/m1ksa444/status/2129172769057185901)
- **相关链接：** [How to Build a 3D Model in Blender with Claude (Full Course)](https://x.com/i/article/2129170101135986688)
- **相关链接：** [同日相关演示：先做完海滨赛车再换 Tripo 车](https://x.com/m1ksa444/status/2129181531339964520)
- **相关链接：** [MCP for Blender](https://github.com/ahujasid/mcp-for-blender)
- **作者：** m1ksa（@m1ksa444）
- **发布日期：** 整理未给出确切发布日，YAML published 使用收录日（Asia/Shanghai）
- **收录日期：** 2026-12-05（Asia/Shanghai）
- **收录来自：** X 建模帖助手「今晚的 3D 建模帖整理（2026-12-05）」第 1 条
- **适用场景：** 分步搭建、用渲染验收，建筑和道具优先。可直接当成项目简报和质检清单。
- **标签：** `Blender` · `Claude` · `提示词` · `工作流` · `验收`

## 版权与出处

本文整理自作者的公开内容，仅供学习与参考，**不是本仓库作者的原创作品**。转载、改编或商用请遵守原作者和平台的许可；完整原文以源链接为准。

## 可复制的提示词或关键步骤

下面只读验收提示词、六个简报习惯、灯笼五关和报 bug 格式按整理原文抄录。完整 CLAUDE.md 模板在长文配图里，整理未给出模板正文，下面不补写；只保留整理已写的最重要一条。MCP 仓库是 https://github.com/ahujasid/mcp-for-blender ，安装命令以仓库 README 为准，整理未给出安装命令，下面不补写。

```text
需要：近年版本的 Blender、Claude Code（Opus 5.5 或 Fable 5.2，先用 medium effort）、开源 MCP for Blender（原 blender-mcp，以仓库 README 的安装命令为准）、以及每次开干前另存一份 `.blend`。

接通后先发一条只读提示词：
Inspect the open Blender scene. Read only, change nothing. List every object with its type, location and dimensions, and the active camera. Use the Blender tools, not shell commands. If no Blender tools are available, stop and tell me.
若能列出默认立方体、相机和灯，连接才算活。

作者建议在项目里放 `CLAUDE.md`（完整模板在长文配图里），最重要的一条是：模型必须能从脚本重建，方便明天改、下个模型也能复用。

六个简报习惯：一次只做一个部件；写清 done 的标准；写明哪些不能动；要三机位渲染和对象列表作证明；要它汇报改了什么；只给具体修改，不说「再真实一点」。

以一盏桌面灯笼为示例，分五关：① 先写规格再 blockout，对上剪影再加细节；② 倒角、对称、布尔和清理（松散件、法线、应用缩放）；③ 只用程序化材质，两套光照下都要过关；④ 最好另开一个只看渲染的评审对话，一次只修一个问题并出前后对比；⑤ 导出 `.glb`（嵌入贴图）和 `.fbx`，确认比例轴向，并把重建脚本存进 `/scripts`。角色要先绑骨、做深蹲/抬手/转头测试，再做材质。

报 bug 的格式：步骤、预期、实际，先查原因再改；连续两次修失败就回滚，不要在坏结果上叠第三次。
```

## 备注

- 整理未给出确切发布日。文件名以及 YAML 的 `published`、`collected` 使用收录日 2026-12-05，不把收录日写成原帖发布时间。当晚整理覆盖上海时间约 12 月 4 日 20:57 至 12 月 5 日 20:55。
- 长文 https://x.com/i/article/2129170101135986688 只写在来源信息里，不另立案例。完整 CLAUDE.md 模板在长文配图里，这里不补写。
- 同日相关演示 https://x.com/m1ksa444/status/2129181531339964520 并入本条，不另开条目：先用 Fable 5.2 做出完整海滨赛车（含物理和圈数），再用 Tripo 出 5 辆车，最后才替换资产。原则是「先把游戏做完，再换模型」，这样对比里只有车在变。
- MCP 仓库按整理写为 https://github.com/ahujasid/mcp-for-blender （原 blender-mcp）。整理未给出安装命令，以仓库 README 的安装命令为准，这里不编造。
