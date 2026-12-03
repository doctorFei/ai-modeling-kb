---
title: 多视角定稿后图生 3D，在 Blender 修型绑定再进 Unreal
source_url: https://x.com/rewind02/status/2128186995012698488
source_label: 原帖
author: rewind（@rewind02）
published: '2026-12-03'
collected: '2026-12-03'
collected_from: X 建模帖助手「今晚的 3D 建模帖整理」2026-12-03 晚间第 1 条
summary: 用 Claude Opus 5.5 经 MCP 把 GTA 6 角色 Lucia 做成可绑定角色，再导入 Unreal 5。每一步只让一个工具干活。
use_cases: 写实角色、装备分件、要进引擎的绑定资产。
tags:
- Blender
- Unreal
- 角色
- 工作流
- 验收
group: x
slug: 2026-12-03-rewind02-lucia-multiview-blender-unreal
timezone: Asia/Shanghai
---

# 多视角定稿后图生 3D，在 Blender 修型绑定再进 Unreal

**一句话要点：** 用 Claude Opus 5.5 经 MCP 把 GTA 6 角色 Lucia 做成可绑定角色，再导入 Unreal 5。每一步只让一个工具干活。

## 来源信息

- **来源链接：** [原帖](https://x.com/rewind02/status/2128186995012698488)
- **作者：** rewind（@rewind02）
- **发布日期：** 整理未给出确切发布日，YAML published 使用收录日（Asia/Shanghai）
- **收录日期：** 2026-12-03（Asia/Shanghai）
- **收录来自：** X 建模帖助手「今晚的 3D 建模帖整理」2026-12-03 晚间第 1 条
- **适用场景：** 写实角色、装备分件、要进引擎的绑定资产。
- **标签：** `Blender` · `Unreal` · `角色` · `工作流` · `验收`

## 版权与出处

本文整理自作者的公开内容，仅供学习与参考，**不是本仓库作者的原创作品**。转载、改编或商用请遵守原作者和平台的许可；完整原文以源链接为准。

## 可复制的提示词或关键步骤

关键步骤按整理原文抄录。整理没有给出提示词或命令，下面不补。

```text
1. 出图：正面、侧面、3/4 侧面，A-pose，手臂略离开身体。
2. Opus 5.5 把参考写成角色规格：比例、头发、每一件衣服。
3. Higgsfield MCP：图生 3D，多试几次，由 Opus 挑最好的带贴图 glb。
4. Blender + MCP：修法线、比例和穿模，检查肩、髋、膝。
5. Blender 做 PBR：哑光皮衣、软布料、带次表面散射的皮肤。
6. Higgsfield MCP 自动绑人体骨骼，Opus 在 Blender 里查权重。
7. 从动画库取 idle 和 walk，骨骼不一致就做重定向。
8. 导入 Unreal 5 为 skeletal mesh，用 Lumen 和软阴影。
9. 在 Unreal 里搭审看场：灰色摄影棚、第二台预览相机，UMG 上显示镜头名和计数。
```

作者强调的原则：先检查形变，再做材质。肩和膝弯错了，皮衣再漂亮也救不了走路。

## 备注

- 整理未给出确切发布日。文件名以及 YAML 的 `published`、`collected` 使用收录日 2026-12-03，不把收录日写成原帖发布时间。
- 这是新帖，status 2128186995012698488。不要与已收录的飞车镜头（`cases/x/2026-12-02-rewind02-fable-blender-python-flying-vehicle.md`，status 2128095336522477593）、雨夜街头（`cases/x/2026-12-01-rewind02-fable-ue5-rainy-street.md`，status 2127733426195247188）或手绘山谷九步（`cases/x/2026-11-13-rewind-handdrawn-valley-nine-steps.md`，status 2121216070375612527）合并或覆盖。
- 整理没有给出提示词或命令。本条不编造。
