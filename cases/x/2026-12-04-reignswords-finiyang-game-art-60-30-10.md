---
title: 游戏美术四步：先钉死 60/30/10、3×2 图集和 54px
source_url: https://x.com/ReignSwords/status/2128824305278505220
source_label: 原帖
author: ReignSwords（@ReignSwords）
published: '2026-12-04'
collected: '2026-12-04'
collected_from: X 建模帖助手「今晚的 3D 建模帖整理（2026-12-04）」第 7 条
summary: 先钉死 60% 主底色、30% 材质中灰和 10% 点睛色，再用一张 3:2 画布出 3×2 共 6 枚图标，并写死缩到 54px 依然清晰可读。
use_cases: 独立游戏 UI、图标和场景风格统一。先把几个数钉死，再进建模。
tags:
- 提示词
- 游戏资产
- 场景
- 工作流
group: x
slug: 2026-12-04-reignswords-finiyang-game-art-60-30-10
timezone: Asia/Shanghai
---

# 游戏美术四步：先钉死 60/30/10、3×2 图集和 54px

**一句话要点：** 先钉死 60% 主底色、30% 材质中灰和 10% 点睛色，再用一张 3:2 画布出 3×2 共 6 枚图标，并写死缩到 54px 依然清晰可读。

## 来源信息

- **来源链接：** [原帖](https://x.com/ReignSwords/status/2128824305278505220)
- **相关链接：** [FiniYang 的原帖](https://x.com/FiniYang/status/2128085231114596514)
- **作者：** ReignSwords（@ReignSwords）
- **发布日期：** 整理未给出确切发布日，YAML published 使用收录日（Asia/Shanghai）
- **收录日期：** 2026-12-04（Asia/Shanghai）
- **收录来自：** X 建模帖助手「今晚的 3D 建模帖整理（2026-12-04）」第 7 条
- **适用场景：** 独立游戏 UI、图标和场景风格统一。先把几个数钉死，再进建模。
- **标签：** `提示词` · `游戏资产` · `场景` · `工作流`

## 版权与出处

本文整理自作者的公开内容，仅供学习与参考，**不是本仓库作者的原创作品**。转载、改编或商用请遵守原作者和平台的许可；完整原文以源链接为准。

## 可复制的提示词或关键步骤

四步、图标图集提示词骨架和水深公式按整理原文抄录。整理只抄了 8 行着色器里的一句，这里不编造其余 7 行。

```text
四步：
1. 定锚：60% 主底色 + 30% 材质中灰 + 10% 点睛色，再写物理材质词，荧光蓝紫直接禁用。
2. 图集：一张 3:2 画布一次出 3×2 共 6 枚同风图标，提示词必须写死「缩到 54px 依然清晰可读」。
3. 落地：接触阴影贴花 + 真实顶点水深 + 冷暖双色温。水深核心是这 8 行里的一句：`depthNorm = clamp(1.0 - exp(-vDepth * 2.55), 0.0, 1.0)`，浅滩透卵石、深水沉青碧。
4. 角色：中性灰底标准 A-Pose 定妆图先锁材质和剪影，再进建模。
```

可复制的图标图集提示词骨架（换 6 格物体描述即可）：

```text
Game UI production sprite atlas, 3:2 canvas, 3x2 grid (x=1/3,2/3; y=1/2). NO gutters, borders, letters, text, numbers, symbols or watermark. Uniform dark lacquer background (#162421), 12% margin, 3/4 view per tile. Style: antique Han mineral pigments, gold-ochre dry-brush, weathered timber. Material volume and broad lit edges must read clearly shrunk to 54px. Cells: [1] watchtower crossbow [2] trebuchet [3] red war drum [4] military camp tent [5] bronze tiger tally [6] Han fortress gate.
```

工具分工也写死了：2D 图标图集交给 Codex ImageGen，风格定调和原型交给 Gemini 4 Neon，3D 着色器和逐帧光影纠偏交给 GPT-6.2 Astra。

## 备注

- 整理未给出确切发布日。文件名以及 YAML 的 `published`、`collected` 使用收录日 2026-12-04，不把收录日写成原帖发布时间。
- 图标图集提示词与整理代码块逐字一致。水深公式保持整理原文，没有改写。整理只抄了 8 行里的一句，没有编造其余 7 行着色器代码。
- FiniYang 原帖 https://x.com/FiniYang/status/2128085231114596514 只写在来源信息里，不另立案例。
