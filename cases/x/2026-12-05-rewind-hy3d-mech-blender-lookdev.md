---
title: Hy3D 3.6 出 200 万面机甲，Blender 只负责看图和打光
source_url: https://x.com/rewind02/status/2128850990262579298
source_label: 原帖
author: rewind（@rewind02）
published: '2026-12-05'
collected: '2026-12-05'
collected_from: X 建模帖助手「今晚的 3D 建模帖整理（2026-12-05）」第 5 条
summary: 让 Hy3D 3.6 承担重几何，Blender 只管造型呈现；200 万面时面罩和胸甲特写仍撑得住细节，更适合概念展示和 lookdev。
use_cases: 概念展示、建筑效果图和 lookdev。若要进 Unreal 或 Godot，还需要另做减面和拓扑。
tags:
- Blender
- 角色
- 工作流
group: x
slug: 2026-12-05-rewind-hy3d-mech-blender-lookdev
timezone: Asia/Shanghai
---

# Hy3D 3.6 出 200 万面机甲，Blender 只负责看图和打光

**一句话要点：** 让 Hy3D 3.6 承担重几何，Blender 只管造型呈现；200 万面时面罩和胸甲特写仍撑得住细节，更适合概念展示和 lookdev。

## 来源信息

- **来源链接：** [原帖](https://x.com/rewind02/status/2128850990262579298)
- **作者：** rewind（@rewind02）
- **发布日期：** 整理未给出确切发布日，YAML published 使用收录日（Asia/Shanghai）
- **收录日期：** 2026-12-05（Asia/Shanghai）
- **收录来自：** X 建模帖助手「今晚的 3D 建模帖整理（2026-12-05）」第 5 条
- **适用场景：** 概念展示、建筑效果图和 lookdev。若要进 Unreal 或 Godot，还需要另做减面和拓扑。
- **标签：** `Blender` · `角色` · `工作流`

## 版权与出处

本文整理自作者的公开内容，仅供学习与参考，**不是本仓库作者的原创作品**。转载、改编或商用请遵守原作者和平台的许可；完整原文以源链接为准。

## 可复制的提示词或关键步骤

原则是：让 Hy3D 3.6 承担重几何，Blender 只管造型呈现。七步「步骤原文」与整理逐字一致。他强调 200 万面时，面罩和胸甲特写仍然撑得住细节。这套更适合概念展示和 lookdev，不是直接进游戏的低面数资产。

```text
1. image gen: one clean concept of the mech, full body, neutral background
2. hy3d 3.6: image to 3d with a 2m face target
3. hy3d 3.6: check the wireframe for high-poly detail: armor plates, joints, the gun
4. hy3d 3.6: review the untextured surface for structure before texturing
5. hy3d 3.6: generate the textures and materials, then export the model
6. blender: build a dark stage: metal truss, red light strips, a spotlight on the floor
7. blender: slow turntable shots and close-ups on the visor and chest
```

## 备注

- 整理未给出确切发布日。文件名以及 YAML 的 `published`、`collected` 使用收录日 2026-12-05，不把收录日写成原帖发布时间。当晚整理覆盖上海时间约 12 月 4 日 20:57 至 12 月 5 日 20:55。
- 帖下有人问要不要在进引擎前重拓扑，作者这条里还没回答。这里不编造答案。这套更适合概念展示和 lookdev，不是直接进游戏的低面数资产；若要进 Unreal / Godot，还需要另做减面和拓扑。
- 这是新帖，status 2128850990262579298。与库中已有的 rewind 条目不是同一篇：手绘山谷（`cases/x/2026-11-13-rewind-handdrawn-valley-nine-steps.md`，status 2121216070375612527）、Fable UE5 雨街（`cases/x/2026-12-01-rewind02-fable-ue5-rainy-street.md`，status 2127733426195247188）、飞行载具（`cases/x/2026-12-02-rewind02-fable-blender-python-flying-vehicle.md`，status 2128095336522477593）、Lucia 多视图（`cases/x/2026-12-03-rewind02-lucia-multiview-blender-unreal.md`，status 2128186995012698488）。也不是 `cases/x/2026-12-03-cutetoxicguy-hy3d-local-comfyui.md`（status 2128368639556657624）。
