---
title: 三视图概念经 Tripo 出模，量关节绑骨后用 Claude 写程序化动画
source_url: https://x.com/BruceMoku/status/2128214777092620298
source_label: 原帖
author: Bruce（@BruceMoku）
published: '2026-12-03'
collected: '2026-12-03'
collected_from: X 建模帖助手「今晚的 3D 建模帖整理」2026-12-03 晚间第 4 条
summary: 为地下城爬行游戏做了一组敌人，每只都有 idle、walk、普通攻击、受击和死亡；动画全部程序化，网格来自 Tripo。
use_cases: 独立游戏敌人、非人型生物、要一批基础动作循环。
tags:
- Tripo
- Blender
- Claude
- 角色
- 工作流
group: x
slug: 2026-12-03-brucemoku-tripo-monster-procedural-animation
timezone: Asia/Shanghai
---

# 三视图概念经 Tripo 出模，量关节绑骨后用 Claude 写程序化动画

**一句话要点：** 为地下城爬行游戏做了一组敌人，每只都有 idle、walk、普通攻击、受击和死亡；动画全部程序化，网格来自 Tripo。

## 来源信息

- **来源链接：** [原帖](https://x.com/BruceMoku/status/2128214777092620298)
- **作者：** Bruce（@BruceMoku）
- **发布日期：** 整理未给出确切发布日，YAML published 使用收录日（Asia/Shanghai）
- **收录日期：** 2026-12-03（Asia/Shanghai）
- **收录来自：** X 建模帖助手「今晚的 3D 建模帖整理」2026-12-03 晚间第 4 条
- **适用场景：** 独立游戏敌人、非人型生物、要一批基础动作循环。
- **标签：** `Tripo` · `Blender` · `Claude` · `角色` · `工作流`

## 版权与出处

本文整理自作者的公开内容，仅供学习与参考，**不是本仓库作者的原创作品**。转载、改编或商用请遵守原作者和平台的许可；完整原文以源链接为准。

## 可复制的提示词或关键步骤

这组敌人包括狼、六足爬行、蜘蛛、飞龙、蛇、史莱姆、巨像。步骤按整理原文抄录。整理没有给出量关节脚本或动画代码，下面不补。

```text
1. 每只生物一张概念图，带 3–4 向转面。
2. Tripo 把图变成带贴图的 3D 模型。
3. 绑骨。6 只里只有 2 只能用 Tripo 自动绑定，其余用脚本按几何测量关节。
4. 每个动作都在 Blender 里用 Python 做。Claude 逐帧研究运动视频再动画。关键是给高质量运动参考：YouTube 链接、动作研究。
```

巨像还试了 Tripo 的 infHeartOS MCP（在 Blender 内）。作者强调这和「套人体模特」不同，更适合形状差异大的生物，最近按这四步一次性成功率比较高。

## 备注

- 整理未给出确切发布日。文件名以及 YAML 的 `published`、`collected` 使用收录日 2026-12-03，不把收录日写成原帖发布时间。
- 「3–4 向转面」里的连接号按整理原文保留 en dash。
- 整理没有给出量关节脚本或动画代码。本条不编造。
