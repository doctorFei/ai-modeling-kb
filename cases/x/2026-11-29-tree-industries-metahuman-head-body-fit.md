---
title: MetaHuman 头身两套网格一起拟合，8K 皮肤可分层改
source_url: https://x.com/TREE_Industries/status/2126850609483481318
source_label: 原帖
author: TREE Industries（@TREE_Industries）
published: '2026-11-29'
collected: '2026-11-29'
collected_from: X 建模帖助手「今晚的 3D 建模帖整理」2026-11-29 第 5 条
summary: 用 MetahumanMaker 把身体网格和高细节头部网格放进同一套拟合，在 Blender 对位、到 Unreal 用表情验收，8K 皮肤可分层改。
use_cases: 高真实度角色、扫描/生成网格转到 MetaHuman、要进 Unreal 的面部资产。
tags:
- 角色
- Blender
- Unreal
- MetaHuman
- 验收
group: x
slug: 2026-11-29-tree-industries-metahuman-head-body-fit
timezone: Asia/Shanghai
---

# MetaHuman 头身两套网格一起拟合，8K 皮肤可分层改

**一句话要点：** 用 MetahumanMaker 把身体网格和高细节头部网格放进同一套拟合，在 Blender 对位、到 Unreal 用表情验收，8K 皮肤可分层改。

## 来源信息

- **来源链接：** [原帖](https://x.com/TREE_Industries/status/2126850609483481318)
- **相关链接：** [TREE-Ind/MetahumanMaker](https://github.com/TREE-Ind/MetahumanMaker)
- **作者：** TREE Industries（@TREE_Industries）
- **发布日期：** 整理未给出确切发布日；YAML `published` 使用收录日 2026-11-29（Asia/Shanghai）
- **收录日期：** 2026-11-29（Asia/Shanghai）
- **收录来自：** X 建模帖助手「今晚的 3D 建模帖整理」2026-11-29 第 5 条
- **适用场景：** 高真实度角色、扫描/生成网格转到 MetaHuman、要进 Unreal 的面部资产。
- **标签：** `角色` · `Blender` · `Unreal` · `MetaHuman` · `验收`

## 版权与出处

本文整理自作者的公开内容，仅供学习与参考，**不是本仓库作者的原创作品**。转载、改编或商用请遵守原作者和平台的许可；完整原文以源链接为准。整理没有写出该仓库的许可全文，这里不补。

## 可复制的提示词或关键步骤

用 MetahumanMaker 做角色 Jack “Iron” Callahan。输入是生成的身体网格、单独的高细节头部网格，以及正面和侧面照片。若干改进已进 GitHub。整理没有给出安装命令或求解器参数，下面只保留已经写明的做法和作者用来指挥 Agent 的方向示例。

关键做法：

```text
- 同一套拟合里同时用两套几何参考：头部网格引导颅骨、下颌、喉咙和外露颈部；身体网格引导脖子接到锁骨、斜方肌和肩膀。求解器量截面和表面距离，保持头身交界不断开。
- 可局部修下颌底、颈侧和后颈、衣领到肩膀的过渡，同时锁住其余面部。拓扑仍是 MetaHuman，形状由输入雕塑驱动。
- 验收：在 Blender 里用对位的前、侧、后和特写对比源网格和拟合结果，再到 Unreal 里测一个基础表情——中性静帧可能看不出问题，灯光一动或眉一抬才会露馅。
- 8K albedo 用 20% invention：增加细微变化，但保住肤色、伤疤位置和角色特征。动画用的皱纹法线和血流颜色可以在已有角色上局部更新，不必整资产重做。
- 淤青、刀口、伤疤、雀斑和皮肤纹理做成可编辑层；可选 Depth Inpainting，用两张遮罩视图和拟合网格的深度做局部修改，再检查新的 UV 缝。
```

作者用来指挥 Agent 的方向示例：

```text
Keep his nose scar. Follow the scan under the jaw. Give the bruise a little more variation. Show me what happens when he raises his brows.
```

## 备注

- 整理未给出确切发布日。文件名以及 YAML 的 `published`、`collected` 使用收录日 2026-11-29，不把收录日写成原帖发布时间。当晚整理覆盖 2026-11-28 20:50 至 2026-11-29 20:50（Asia/Shanghai）。
- 整理没有给出 MetahumanMaker 的安装步骤，也没有给出拟合求解器的具体参数。本条不补写。
