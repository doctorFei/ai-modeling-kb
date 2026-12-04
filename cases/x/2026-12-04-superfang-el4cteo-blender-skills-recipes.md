---
title: 把 28 套开源 Blender 技能接进 MiniMax-H3 后的四个坑和可抄配方
source_url: https://x.com/superfang119/status/2128655531422498941
source_label: 原帖
author: 方知微（@superfang119）
published: '2026-12-04'
collected: '2026-12-04'
collected_from: X 建模帖助手「今晚的 3D 建模帖整理（2026-12-04）」第 2 条
summary: 把 EL4CTEO/blender-skills 的 28 套开源技能接进 MiniMax-H3，覆盖刚体布料、闪电、Geometry Nodes、三渲二、ARKit 表情、Cycles 光追和资产 QA，97 组实测后给出四个坑和可抄配方。
use_cases: 商业资产转盘、实拍 VFX、程序化场景。Three.js 适合分镜和运镜预演，碰到真物理、布料、光追和 QA 再搬到 Blender。
tags:
- Blender
- 工具链
- 游戏资产
- 验收
- 工作流
group: x
slug: 2026-12-04-superfang-el4cteo-blender-skills-recipes
timezone: Asia/Shanghai
---

# 把 28 套开源 Blender 技能接进 MiniMax-H3 后的四个坑和可抄配方

**一句话要点：** 把 EL4CTEO/blender-skills 的 28 套开源技能接进 MiniMax-H3，覆盖刚体布料、闪电、Geometry Nodes、三渲二、ARKit 表情、Cycles 光追和资产 QA，97 组实测后给出四个坑和可抄配方。

## 来源信息

- **来源链接：** [原帖](https://x.com/superfang119/status/2128655531422498941)
- **相关链接：** [长文](https://x.com/i/article/2128655181558820864)
- **相关链接：** [EL4CTEO/blender-skills](https://github.com/EL4CTEO/blender-skills)
- **作者：** 方知微（@superfang119）
- **发布日期：** 整理未给出确切发布日，YAML published 使用收录日（Asia/Shanghai）
- **收录日期：** 2026-12-04（Asia/Shanghai）
- **收录来自：** X 建模帖助手「今晚的 3D 建模帖整理（2026-12-04）」第 2 条
- **适用场景：** 商业资产转盘、实拍 VFX、程序化场景。Three.js 适合分镜和运镜预演，碰到真物理、布料、光追和 QA 再搬到 Blender。
- **标签：** `Blender` · `工具链` · `游戏资产` · `验收` · `工作流`

## 版权与出处

本文整理自作者的公开内容，仅供学习与参考，**不是本仓库作者的原创作品**。转载、改编或商用请遵守原作者和平台的许可；完整原文以源链接为准。

## 可复制的提示词或关键步骤

整理未给出安装或调用命令，下面不补写。四个坑和可抄做法按整理原文抄录。

仓库是 [EL4CTEO/blender-skills](https://github.com/EL4CTEO/blender-skills)，覆盖刚体布料、闪电、Geometry Nodes、三渲二、ARKit 表情、Cycles 光追和资产 QA。

```text
先排的 4 个坑：
- `sim_setup.py` 里 `passive` 传空列表会被当成「未指定」，全场景都变成被动球体碰撞盒，石塔会炸飞。必须同时传非空的 `active` 和 `passive`。
- `toon_setup.py` 的 `build_group()` 每次会清空全局 NPR_Toon 节点组，二次调用会把前面的材质扯成黑剪影。一次把全场景打包送进去，再关背景轮廓修改器。
- Blender 5.3 砍掉了 `BLENDER_EEVEE_NEXT`、`use_gtao`、天空节点的 `NISHITA`、旧合成器 `scene.node_tree` 和 `action.fcurves`。
- 双 GPU 机器跑 Cycles 时，别把 AMD 核显混进渲染队列。

可抄做法：先用 `qa_check.py` 把浮空零件、法线翻转、未应用缩放、缺 UV 扫到 0 错，再用 `turntable.py` 做首尾闭合的 360° 转盘；360° 不要盲堆 Ref2VA，改用 FL2VA 锁正面 + AddGuide 钉三象限 + NormWire。实拍植入要带 Cycles Shadow Catcher：提湿路反射遮罩前先把场景面光藏掉，否则灯斑会污染遮罩。
```

## 备注

- 整理未给出确切发布日。文件名以及 YAML 的 `published`、`collected` 使用收录日 2026-12-04，不把收录日写成原帖发布时间。
- 仓库是 [EL4CTEO/blender-skills](https://github.com/EL4CTEO/blender-skills)，不要写成 arjun988/blender-skills。整理未给出安装或调用命令，这里不补写。
- 长文 https://x.com/i/article/2128655181558820864 只写在来源信息里，不另立案例。
