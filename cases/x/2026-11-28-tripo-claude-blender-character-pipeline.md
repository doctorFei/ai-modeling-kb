---
title: 三视图 + Tripo + Claude Code + Blender：可导出游戏角色的免费管线
source_url: https://x.com/0xKense1/status/2126452050410037699
source_label: 原帖
author: Kensei（@0xKense1）
published: '2026-11-28'
collected: '2026-11-28'
collected_from: X 建模帖助手「可复用 3D 建模帖整理｜2026-11-28」第 1 条
summary: 把角色三视图做成带贴图、骨骼、Mixamo 动作并导出 FBX 的 6 步流程，Claude 在后台用 Python 驱动 Blender。
use_cases: 游戏角色从设定图到可导入 Unity / Unreal 的绑定网格；也可改成 Codex / Claude 的角色清理与绑骨模板。
tags:
- Blender
- Tripo
- Claude Code
- 角色
- 绑骨
- 游戏资产
group: x
slug: 2026-11-28-tripo-claude-blender-character-pipeline
timezone: Asia/Shanghai
cover: preview/media/2026-11-28-tripo-claude-blender-character-pipeline/cover.jpg
images:
  - preview/media/2026-11-28-tripo-claude-blender-character-pipeline/cover.jpg
video: preview/media/2026-11-28-tripo-claude-blender-character-pipeline/video.mp4
---

# 三视图 + Tripo + Claude Code + Blender：可导出游戏角色的免费管线

**一句话要点：** 把角色三视图做成带贴图、骨骼、Mixamo 动作并导出 FBX 的 6 步流程，Claude 在后台用 Python 驱动 Blender。

## 来源信息

- **来源链接：** [原帖](https://x.com/0xKense1/status/2126452050410037699)
- **相关链接：** [作者回复中的 Claude Code 提示词](https://x.com/0xKense1/status/2126453721961783733)
- **相关链接：** [rembg](https://github.com/danielgatis/rembg)
- **相关链接：** [Tripo Python SDK](https://github.com/Tripo-Developer/tripo-python-sdk)
- **相关链接：** [mcp-for-blender](https://github.com/ahujasid/mcp-for-blender)
- **相关链接：** [Expy Kit](https://github.com/pKrime/Expy-Kit)
- **相关链接：** [blender-animation-retargeting](https://github.com/Mwni/blender-animation-retargeting)
- **相关链接：** [blender-wiggle-2](https://github.com/shteeve3d/blender-wiggle-2)
- **相关链接：** [blender-cli-rendering](https://github.com/yuki-koyama/blender-cli-rendering)
- **相关链接：** [Epic BlenderTools](https://github.com/EpicGames/BlenderTools)
- **作者：** Kensei（@0xKense1）
- **发布日期：** 2026-11-28（Asia/Shanghai）
- **收录日期：** 2026-11-28（Asia/Shanghai）
- **收录来自：** X 建模帖助手「可复用 3D 建模帖整理｜2026-11-28」第 1 条
- **适用场景：** 游戏角色从设定图到可导入 Unity / Unreal 的绑定网格；也可改成 Codex / Claude 的角色清理与绑骨模板。
- **标签：** `Blender` · `Tripo` · `Claude Code` · `角色` · `绑骨` · `游戏资产`

## 版权与出处

本文整理自作者的公开内容，仅供学习与参考，**不是本仓库作者的原创作品**。转载、改编或商用请遵守原作者和平台的许可；完整原文以源链接为准。

## 可复制的提示词或关键步骤

原帖发布时间约为 2026-11-27 23:04 UTC（即 2026-11-28 07:04 Asia/Shanghai）。下面 6 步按原帖归纳，仓库链接已展开为原文给出的 GitHub 地址。

1. 做角色三视图（正、侧、背，A-pose，手张开，纯色背景），拆成 3 张图；用 rembg 去背景。
2. 用 Tripo 多视图建模，texture quality 选 extreme、geometry 选 detailed；可用官方 Python SDK 让 Claude 直接传三视图。
3. 让 Claude Code 在后台跑 Blender：焊接成单网格、按真实身高缩放、做 LOD 和 2K 贴图，并对照三视图校色。工具：mcp-for-blender。
4. 用代码绑标准人形骨骼（每手 5 指；披风 / 头发 / 长衣服加骨骼链；每顶点最多 4 个权重）。Expy Kit 可把 Rigify 压成游戏骨架并改名为 Unreal / Mixamo 名。
5. 下载免费 Mixamo 片段（idle、walk、attack、jump），用代码重定向到自己的骨架，再给布料链加弹簧。工具：blender-animation-retargeting、blender-wiggle-2。
6. Claude 为每段动作渲染测试镜头，导出一份 FBX 给 Unity 或 Unreal。工具：blender-cli-rendering、BlenderTools。

作者在回复里给出的 Claude Code 提示词（拿到 Tripo 模型后直接粘贴）：

```text
you have blender in the background (blender -b, python only). load model.glb from tripo. weld it into one mesh, scale it to the real height with feet on the floor, make 4 lods and 2k textures, and compare the colours with sheet.png and fix them. rig it with standard humanoid bone names and 5 fingers per hand, add bone chains for any cape, hair or long cloth, max 4 weights per vertex, no cloth weight on arms or legs. retarget the mixamo clips in ./anims onto the rig, keep feet planted, add spring motion to the cloth chains. render a test shot of every clip, export one fbx, and report every number you measured.
```

## 备注

- 原帖开头有一句营销用语，回复里也附了作者课程链接；本库只收上面的步骤和可复制提示词，不转载付费课程。
- X 建模帖助手整理里还提到「质检经验：用脚本量边拉伸……」，该句在对话存档中被截断，此处不补写未核对的后文。
