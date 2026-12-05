---
title: Tripo 出带动画模型，再在 Blender 里正交渲成 8 向像素精灵
source_url: https://x.com/crazycloudcc/status/2129150724198289645
source_label: 原帖
author: Alex（@crazycloudcc）
published: '2026-12-05'
collected: '2026-12-05'
collected_from: X 建模帖助手「今晚的 3D 建模帖整理（2026-12-05）」第 2 条
summary: Tripo 尽量用 T 姿或 A 姿出模并套 Walk / Run，Blender 把相机和灯光固定在世界空间，正交渲 8 向序列帧再缩成像素精灵。
use_cases: 独立游戏里的像素角色。正交相机、锁定缩放和整套序列一起量化，也可以搬到 Godot 或 Unity，不一定非用 Cocos。
tags:
- Tripo
- Blender
- 角色
- 工作流
group: x
slug: 2026-12-05-crazycloudcc-tripo-blender-8dir-pixel
timezone: Asia/Shanghai
---

# Tripo 出带动画模型，再在 Blender 里正交渲成 8 向像素精灵

**一句话要点：** Tripo 尽量用 T 姿或 A 姿出模并套 Walk / Run，Blender 把相机和灯光固定在世界空间，正交渲 8 向序列帧再缩成像素精灵。

## 来源信息

- **来源链接：** [原帖](https://x.com/crazycloudcc/status/2129150724198289645)
- **相关链接：** [先做 3D 再变像素：Tripo 出模 → Blender 渲 8 方向序列帧 → Cocos 精灵动画（附相机和描边参数）](https://x.com/i/article/2129127105191452673)
- **作者：** Alex（@crazycloudcc）
- **发布日期：** 整理未给出确切发布日，YAML published 使用收录日（Asia/Shanghai）
- **收录日期：** 2026-12-05（Asia/Shanghai）
- **收录来自：** X 建模帖助手「今晚的 3D 建模帖整理（2026-12-05）」第 2 条
- **适用场景：** 独立游戏里的像素角色。正交相机、锁定缩放和整套序列一起量化，也可以搬到 Godot 或 Unity，不一定非用 Cocos。
- **标签：** `Tripo` · `Blender` · `角色` · `工作流`

## 版权与出处

本文整理自作者的公开内容，仅供学习与参考，**不是本仓库作者的原创作品**。转载、改编或商用请遵守原作者和平台的许可；完整原文以源链接为准。

## 可复制的提示词或关键步骤

四步关键步骤、参数和常见坑按整理原文抄录。完整 `render_8dir.py`、`pixelize.py` 和给 Tripo / 改脚本用的提示词在长文配图里，整理未给出脚本和提示词正文，下面不补写。

作者用 Khronos 示例 Fox（带动画的 GLB）在 Blender 4.3.2 无头渲了真图。Tripo 绑定步骤来自 2026 年 10 月文档，作者没有用自己的账号点过一遍，也还没在 Cocos 编辑器里实装这套图集。

```text
1. Tripo 尽量用 T 姿 / A 姿出模，Auto Rig 后套 Walk / Run，导出勾选贴图、骨骼和动画；打开 `animate_in_place`，去掉根骨骼位移。带骨骼动画推荐 FBX 或 GLB，不要用只有几何的 OBJ / STL。
2. Blender 里相机和灯光固定在世界空间，只旋转角色；正交缩放先扫完全部方向和全部帧的包围盒，取最大再加边距，写入 `ortho_scale`。Workbench 的 `render_aa` 设为 OFF，色彩管理用 Standard 而不是 AgX / Filmic。默认俯角 30°，每 45° 一圈，动作均匀采 8 帧。方向命名：`s se e ne n nw w sw`。
3. 先渲高分辨率再邻域缩小（默认 64px），全序列共用一张调色板并关抖动；Alpha 以 128 为界二值化，再在四邻域描 1 像素外轮廓。
4. 导入 Cocos 3.8 时，贴图 Filter 改 Point、关闭 Mipmaps；节点缩放用整数倍，位置对齐整数像素。换方向时要把当前播放进度带到新剪辑上，不要每次从第 0 帧重来。

六个常见坑也很具体：按单帧裁切会导致角色上下跳；走路带位移会走出画面；灯跟着角色转会让 8 个方向明暗对不上；正方形画幅加固定缩放时，长身体角色在正面/背面看起来会偏瘦（这是正常结果）。
```

## 备注

- 整理未给出确切发布日。文件名以及 YAML 的 `published`、`collected` 使用收录日 2026-12-05，不把收录日写成原帖发布时间。当晚整理覆盖上海时间约 12 月 4 日 20:57 至 12 月 5 日 20:55。
- 长文 https://x.com/i/article/2129127105191452673 只写在来源信息里，不另立案例。完整 `render_8dir.py`、`pixelize.py` 和给 Tripo / 改脚本用的提示词在长文配图里，这里不补写，也没有编造。
- 整理写「六个常见坑也很具体」，随后只给出上面这一句。未在这句里写出的坑，这里不补写。
- 作者用 Khronos Fox 在 Blender 4.3.2 无头渲了真图。Tripo 绑定步骤来自 2026 年 10 月文档，作者没有用自己的账号点过一遍，也还没在 Cocos 里实装。
