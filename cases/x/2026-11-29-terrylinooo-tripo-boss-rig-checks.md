---
title: Tripo 做的 52 个 Boss：用 Blender 脚本做 5 项出货检查
source_url: https://x.com/terrylinooo/status/2126995564567113945
source_label: 原帖
author: Terry L.（@terrylinooo）
published: '2026-11-29'
collected: '2026-11-29'
collected_from: X 建模帖助手「今晚的 3D 建模帖整理」2026-11-29 第 4 条
summary: 用 Blender 脚本对 Tripo 生成的 52 个 Boss 做 5 项出货检查，攻击帧撕裂边超过 8 条就不导出 GLB。
use_cases: AI 生成角色/怪物进游戏前的绑定和动画质检。概念图阶段也可直接用文中的三层提示词。
tags:
- Tripo
- Blender
- 角色
- 绑骨
- 验收
- 提示词
group: x
slug: 2026-11-29-terrylinooo-tripo-boss-rig-checks
timezone: Asia/Shanghai
---

# Tripo 做的 52 个 Boss：用 Blender 脚本做 5 项出货检查

**一句话要点：** 用 Blender 脚本对 Tripo 生成的 52 个 Boss 做 5 项出货检查，攻击帧撕裂边超过 8 条就不导出 GLB。

## 来源信息

- **来源链接：** [原帖](https://x.com/terrylinooo/status/2126995564567113945)
- **相关链接：** [方法文章](https://x.com/i/article/2126995109803864064)
- **相关链接：** [Tripo AI Models: Check Rigging and Animation in Blender](https://terryl.in/en/blog/tripo-ai-blender-rig-check)
- **作者：** Terry L.（@terrylinooo）
- **发布日期：** 整理未给出确切发布日；YAML `published` 使用收录日 2026-11-29（Asia/Shanghai）
- **收录日期：** 2026-11-29（Asia/Shanghai）
- **收录来自：** X 建模帖助手「今晚的 3D 建模帖整理」2026-11-29 第 4 条
- **适用场景：** AI 生成角色/怪物进游戏前的绑定和动画质检。概念图阶段也可直接用文中的三层提示词。
- **标签：** `Tripo` · `Blender` · `角色` · `绑骨` · `验收` · `提示词`

## 版权与出处

本文整理自作者的公开内容，仅供学习与参考，**不是本仓库作者的原创作品**。转载、改编或商用请遵守原作者和平台的许可；完整原文以源链接为准。

## 可复制的提示词或关键步骤

方法写在上面的文章里，更完整的清单和提示词规则在作者博客。文章和博客都是本条的配套材料，不另立案例。整理没有贴出 Blender Python 脚本正文，下面只保留已经写明的检查、出货规则和一条概念图提示词，不补脚本。

5 项检查：

```text
1. 用 three.js 页把原设和游戏用 GLB 并排，动画一键切换。
2. 总览图：四个角度、权重图，以及每段动画发力最大的那一帧。
3. 逐帧审计：Claude 写的 Blender Python 脚本，相对休息姿势统计撕裂边、挤压面、翻转面、张开的缝，以及旋转超过 110 度的骨骼；只渲染最差的一帧（五个角度 + 热力图）。
4. 按游戏方式开背面剔除，从后方和下方找洞。
5. 把 Tripo 的 4K 贴图细节烘焙回低模（每个 Boss 大约 +0.2 到 0.5 MB）。
```

出货规则：

```text
攻击帧撕裂边超过 8 条，就不导出 GLB。有效修复包括：手腕加「关节球」遮住断面；肩膀用更宽的权重混合加扭转骨。不要轻易把更多部位标成刚体——作者试过后，撕裂边从 4 条增加到最多 51 条。结果：52 个全部通过，其中 30 个撕裂边为 0。
```

概念图阶段也有可复用规则：A-pose、武器放在身侧、不要悬浮烟雾、一张图只放一个角色；提示词分三层——一句说清是谁、多高、在故事里做什么；再写外观；最后写装备。作者博客里有一个完整例子（Spore Scout）：

```text
Character: SPORE SCOUT (孢子斥候), a 2.4 m forest boss: a tall thin long-legged mushroom scout that leads mushroom soldiers; eye-spots on its cap. A tall lanky chunky KayKit-style mushroom: a tall narrow conical cap in rusty orange with three big painted eye-spot markings (rings of yellow around black dots), a long thin pale stem body with a sly face (two small glowing yellow eyes and a narrow grin), long thin arms and long stilt-like legs ending in flat root feet. Gear: a scout's short hooded cloak in moss green over the shoulders, a leather bandolier strap with buckles, a spyglass of carved wood strapped on the back, wrapped leather cloth bands on the shins, holding a long thin walking stick with a small glowing spore bulb in one hand down at its side.
```

## 备注

- 整理未给出确切发布日。文件名以及 YAML 的 `published`、`collected` 使用收录日 2026-11-29，不把收录日写成原帖发布时间。当晚整理覆盖 2026-11-28 20:50 至 2026-11-29 20:50（Asia/Shanghai）。
- 整理没有给出逐帧审计脚本的代码。本条不补写该脚本。
