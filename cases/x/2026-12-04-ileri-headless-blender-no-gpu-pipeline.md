---
title: 无 GPU 也能跑通的 AI + 无头 Blender 短片管线（6 步）
source_url: https://x.com/0xileri/status/2128510427634032702
source_label: 原帖
author: ileri（@0xileri）
published: '2026-12-04'
collected: '2026-12-04'
collected_from: X 建模帖助手「今晚的 3D 建模帖整理（2026-12-04）」第 3 条
summary: 用 AI 写 Blender Python，在无 GPU 机器上出 16:9、1080p 短片；需要 Blender 4.5 LTS、ffmpeg、python3-numpy，没 GPU 就用 Xvfb，因为 EEVEE 需要虚拟显示。
use_cases: 用 Codex / Claude 在无头 Blender 里做场景动画或建筑漫游，尤其适合先把审计、碰撞检查和「只修 3 个最大问题」写成 skill。
tags:
- Blender
- 提示词
- 场景
- 工作流
group: x
slug: 2026-12-04-ileri-headless-blender-no-gpu-pipeline
timezone: Asia/Shanghai
---

# 无 GPU 也能跑通的 AI + 无头 Blender 短片管线（6 步）

**一句话要点：** 用 AI 写 Blender Python，在无 GPU 机器上出 16:9、1080p 短片；需要 Blender 4.5 LTS、ffmpeg、python3-numpy，没 GPU 就用 Xvfb，因为 EEVEE 需要虚拟显示。

## 来源信息

- **来源链接：** [原帖](https://x.com/0xileri/status/2128510427634032702)
- **相关链接：** [完整手册](https://x.com/i/article/2128498037961977856)
- **作者：** ileri（@0xileri）
- **发布日期：** 整理未给出确切发布日，YAML published 使用收录日（Asia/Shanghai）
- **收录日期：** 2026-12-04（Asia/Shanghai）
- **收录来自：** X 建模帖助手「今晚的 3D 建模帖整理（2026-12-04）」第 3 条
- **适用场景：** 用 Codex / Claude 在无头 Blender 里做场景动画或建筑漫游，尤其适合先把审计、碰撞检查和「只修 3 个最大问题」写成 skill。
- **标签：** `Blender` · `提示词` · `场景` · `工作流`

## 版权与出处

本文整理自作者的公开内容，仅供学习与参考，**不是本仓库作者的原创作品**。转载、改编或商用请遵守原作者和平台的许可；完整原文以源链接为准。

## 可复制的提示词或关键步骤

需要清单与六步按整理原文抄录，包括已经写出的数值。没有编造规则文件正文或未给出的脚本。

```text
需要：Blender 4.5 LTS、ffmpeg、python3-numpy；没 GPU 就用 Xvfb，因为 EEVEE 需要虚拟显示。项目里放一份短规则文件，让 Agent 每次开工先读。

关键步骤：
1. 把官方 LTS 放进 PATH，确认 `blender -b` 能打印版本。
2. 先做审计：在 1920×1080 和小预览尺寸下，分别给 EEVEE 和 Cycles 计时一帧，再乘总帧数。EEVEE 第一帧慢、后面快，整段动画要放在同一个 Blender 进程里渲染。作者在纯 CPU 上暖机后大约 9–10 秒/帧，成片场景常再慢 2–4 倍。
3. 不要让 AI 从基本体硬雕主角。优先用 3DAssets.dev、Kenney、Poly Haven 的 CC0，先用 `bpy.ops.import_scene.gltf` 试一个文件（有的 GLB 压缩 Blender 打不开）。
4. 相机当路径来做：时间、相对主体的位置、看向目标、焦距，用平滑样条插值；16:9 上常用 28–35mm。四元数关键帧要避免走远路，再对地面、静物和主体包围盒做逐帧碰撞检查。
5. 先看低分辨率 playblast，再出几张全分辨率静帧拼成 contact sheet，让 Agent 当作别人的片子打分，只修最大的 3 个问题，直到都到 8 分以上。
6. 成片用 EEVEE Next、1920×1080、16 samples，软件渲染时关光线追踪和运动模糊；一次进程出 PNG，开 overwrite 方便断点续渲。音效用 Python 按同一时间轴合成，再用 ffmpeg 封装。
```

## 备注

- 整理未给出确切发布日。文件名以及 YAML 的 `published`、`collected` 使用收录日 2026-12-04，不把收录日写成原帖发布时间。
- 整理写项目里放一份短规则文件，但没有给出规则文件正文，这里不补写，也没有编造未给出的脚本。
- 完整手册 https://x.com/i/article/2128498037961977856 只写在来源信息里，不另立案例。
