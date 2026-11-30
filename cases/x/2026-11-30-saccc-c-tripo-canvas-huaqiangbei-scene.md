---
title: 华强北场景：先跑通单个资产，再在 Tripo 画布里批量出 GLB
source_url: https://x.com/Saccc_c/status/2127356976036503957
source_label: 原帖
author: Sac（@Saccc_c）
published: '2026-11-30'
collected: '2026-11-30'
collected_from: X 建模帖助手「今晚的 3D 建模帖整理」2026-11-30 第 1 条
summary: 用 Image 2.5 出场景参考，在 Tripo Agentic Canvas 里判断哪些资产用 Tripo、哪些交给 Blender，先跑通单个资产再批量出可进游戏的 GLB。
use_cases: 城市、街景和室内外大场景的批量资产。先拆资产再批量出 GLB，Blender 负责质感，再在 Blender、Unity 或 Unreal 里摆场景。
tags:
- Tripo
- Blender
- 场景
- 城市生成
- 提示词
- Unity
group: x
slug: 2026-11-30-saccc-c-tripo-canvas-huaqiangbei-scene
timezone: Asia/Shanghai
---

# 华强北场景：先跑通单个资产，再在 Tripo 画布里批量出 GLB

**一句话要点：** 用 Image 2.5 出场景参考，在 Tripo Agentic Canvas 里判断哪些资产用 Tripo、哪些交给 Blender，先跑通单个资产再批量出可进游戏的 GLB。

## 来源信息

- **来源链接：** [原帖](https://x.com/Saccc_c/status/2127356976036503957)
- **相关链接：** [开源画布（只读分享，含工作流）](https://studio.tripo3d.ai/canvas/share/01a209a0-4741-79fe-ab44-4459672914ba?invite_code=H2DB1X)
- **作者：** Sac（@Saccc_c）
- **发布日期：** 整理未给出确切发布日；YAML `published` 使用收录日 2026-11-30（Asia/Shanghai）
- **收录日期：** 2026-11-30（Asia/Shanghai）
- **收录来自：** X 建模帖助手「今晚的 3D 建模帖整理」2026-11-30 第 1 条
- **适用场景：** 城市、街景和室内外大场景的批量资产。先拆资产再批量出 GLB，Blender 负责质感，再在 Blender、Unity 或 Unreal 里摆场景。
- **标签：** `Tripo` · `Blender` · `场景` · `城市生成` · `提示词` · `Unity`

## 版权与出处

本文整理自作者的公开内容，仅供学习与参考，**不是本仓库作者的原创作品**。转载、改编或商用请遵守原作者和平台的许可；完整原文以源链接为准。画布链接是只读分享。

## 可复制的提示词或关键步骤

作者说用 Claude 配这套流程，不到 2 小时做出 GTA Shenzhen 华强北实机场景，含数百件物品的建模和布局。下面是整理抄出的五步，以及给画布 Agent 的提示词。

```text
1. 用 Image 2.5 出场景参考图
2. 在 Tripo Agentic Canvas 上传场景图，让 Agent 判断哪些资产用 Tripo 生成、哪些交给 Blender
3. 先跑通单个资产全流程：多视图 → 3D 模型 → 重拓扑 → 贴图
4. 再让 Agent 按同一流程批量生成剩余资产
5. Blender 做微调和质感，最后在 Blender / Unity / Unreal 里布局
```

可复制提示词（给画布 Agent）：

```text
对「资产名」进行建模操作：多视图 → 3D 模型 → 重拓扑 → UV 与贴图 → PBR 材质，输出可直接进游戏的GLB模型
```

评论里的两条提醒（整理转述）：

```text
批量前先加尺寸、轴心和材质命名检查清单。
华强北这类街景要故意打乱比例和磨损，避免店面材质一个味。
```

## 备注

- 整理未给出确切发布日。文件名以及 YAML 的 `published`、`collected` 使用收录日 2026-11-30，不把收录日写成原帖发布时间。
- 作者另有一条带 Tripo 促销的短帖。工作流本身可以复用。本条不引导购买。
- 整理没有给出那条促销短帖的链接，这里不补。
