---
title: 体感镜头僵尸射击：8 步资产管线
source_url: https://x.com/lumenxbt/status/2127510801762472174
source_label: 原帖
author: Lumen（@lumenxbt）
published: '2026-12-01'
collected: '2026-12-01'
collected_from: X 建模帖助手「今晚的 3D 建模帖整理」2026-12-01 第 7 条
summary: 浏览器里的体感镜头僵尸射击，4 人合作，角色都不是手建。关键手法是在画面上叠一层假 bodycam 镜头。
use_cases: 浏览器/独立游戏里快速铺一套可动角色和可玩空间，并靠镜头处理掩盖生成模型的破绽。
tags:
- Three.js
- Blender
- 游戏资产
- 角色
- 工作流
group: x
slug: 2026-12-01-lumenxbt-bodycam-zombie-asset-pipeline
timezone: Asia/Shanghai
---

# 体感镜头僵尸射击：8 步资产管线

**一句话要点：** 浏览器里的体感镜头僵尸射击，4 人合作，角色都不是手建。关键手法是在画面上叠一层假 bodycam 镜头。

## 来源信息

- **来源链接：** [原帖](https://x.com/lumenxbt/status/2127510801762472174)
- **作者：** Lumen（@lumenxbt）
- **发布日期：** 整理未给出确切发布日；YAML `published` 使用收录日 2026-12-01（Asia/Shanghai）
- **收录日期：** 2026-12-01（Asia/Shanghai）
- **收录来自：** X 建模帖助手「今晚的 3D 建模帖整理」2026-12-01 第 7 条
- **适用场景：** 浏览器/独立游戏里快速铺一套可动角色和可玩空间，并靠镜头处理掩盖生成模型的破绽。
- **标签：** `Three.js` · `Blender` · `游戏资产` · `角色` · `工作流`

## 版权与出处

本文整理自作者的公开内容，仅供学习与参考，**不是本仓库作者的原创作品**。转载、改编或商用请遵守原作者和平台的许可；完整原文以源链接为准。

## 可复制的提示词或关键步骤

浏览器里的体感镜头僵尸射击，4 人合作，角色都不是手建。开发者是 @BlendiByl。关键手法是在画面上叠一层假 bodycam 镜头。

步骤（按原文）：

```text
1. GPT Image 2：每个生物先出概念，再出一张干净的正面图
2. Meshy v7.1：用正面图出 3D 模型和绑定
3. Mixamo：给每个生物套录好的动作
4. Three.js + Rapier：限制加速度以保留动量，倒下时用布娃娃
5. Blender：用脚本从实心块切出建筑，并在 Cycles 里烘焙光照
6. Three.js：手枪下方的手电在每个表面的 shader 里计算
7. Three.js：镜头层——鱼眼、色差、自动曝光、传感器噪点
8. 关卡补丁：波次、门、弹药、3 个升级，最多 4 人联机
```

## 备注

- 整理未给出确切发布日。文件名以及 YAML 的 `published`、`collected` 使用收录日 2026-12-01，不把收录日写成原帖发布时间。
- 开发者是 @BlendiByl，写在本条，不另立条目。
- 八步按原文抄。没有补 Blender 或 Three.js 脚本。
