---
title: 围绕 Blender 5.3 的三模型流水线：4 条可复制提示词与 7 条渲染修复
source_url: https://x.com/Motion_Viz/status/2126787348537188450
source_label: 原帖
author: MotionViz（@Motion_Viz）
published: '2026-11-29'
collected: '2026-11-29'
collected_from: X 建模帖助手「今晚的 3D 建模帖整理」2026-11-29 第 1 条
summary: 不要用一个模型包办整座赛博城。Blender 5.3 放在中间，三个模型分管概念、建筑与组装，附 4 条提示词和 7 条渲染修复。
use_cases: 建筑/街道/硬表面场景、多资产总装、本机 4K 出图。
tags:
- Blender
- 提示词
- 建筑
- 场景
- 硬表面
- 验收
group: x
slug: 2026-11-29-motionviz-blender53-three-model-pipeline
timezone: Asia/Shanghai
---

# 围绕 Blender 5.3 的三模型流水线：4 条可复制提示词与 7 条渲染修复

**一句话要点：** 不要用一个模型包办整座赛博城。Blender 5.3 放在中间，三个模型分管概念、建筑与组装，附 4 条提示词和 7 条渲染修复。

## 来源信息

- **来源链接：** [原帖](https://x.com/Motion_Viz/status/2126787348537188450)
- **相关链接：** [完整手册文章](https://x.com/i/article/2125184532324503552)
- **作者：** MotionViz（@Motion_Viz）
- **发布日期：** 整理未给出确切发布日；YAML `published` 使用收录日 2026-11-29（Asia/Shanghai）
- **收录日期：** 2026-11-29（Asia/Shanghai）
- **收录来自：** X 建模帖助手「今晚的 3D 建模帖整理」2026-11-29 第 1 条
- **适用场景：** 建筑/街道/硬表面场景、多资产总装、本机 4K 出图。
- **标签：** `Blender` · `提示词` · `建筑` · `场景` · `硬表面` · `验收`

## 版权与出处

本文整理自作者的公开内容，仅供学习与参考，**不是本仓库作者的原创作品**。转载、改编或商用请遵守原作者和平台的许可；完整原文以源链接为准。

## 可复制的提示词或关键步骤

核心不是「哪个模型最会 Blender」，而是不要用一个模型包办「做个赛博城市」。他们把 Blender 5.3 放在中间，按职责拆给三个模型，并在五次真实项目里验证（含 54,107 个物体的三层世界、赛博巷、钱币翻转、保时捷和球鞋）。完整手册在上面的文章里；该文章是本条的配套材料，不另立案例。

分工（原文要点）：

```text
- ChatGPT（GPT-6.2 Sol + GPT Image）负责概念图、正交参考、机械英雄道具；不要让它管 50 个资产的总装或通宵着色。
- Claude（Opus 5.5 + Sonnet 5.5）负责建筑结构、逐帧运动匹配、管线排错；不要在多小时渲染时开着 xhigh 对话。
- Gemini 4 Neon 负责并行组装、EEVEE/Cycles look-dev、本机 4K 出图；单轮最多看 1–2 张缩到 960px 的图，也不要让模型给自己打分。
```

7 条关键修复：

```text
1. 先写 SPEC.md：世界原点、每个模块的包围盒、PBR 约定、命名规则，再分派 builder。
2. 湿地/沥青用 Dielectric：Metallic = 0.0，湿泽靠 Coat Weight = 0.85 和 Coat Roughness = 0.04–0.08；填充灯设 specular_factor = 0.0。
3. 不要用全局 World Volume 雾，改用局部 mist box（density = 0.004）。
4. EEVEE 阴影只留给主光和 2–4 个主灯，实例化小灯关闭 use_shadow。
5. 检查渲染前先缩图，每轮最多 1–2 张，避免一次塞 6 张全高清图触发 HTTP 400、毒化线程。macOS 示例：sips -Z 960 render_hero.png --out render_hero_960.jpg
6. 长渲染要脱离代理进程（文中称 PPID 1），默认 medium effort。
7. 禁止自评：用 world_to_camera_view 做零裁切检查（u、v 落在 [0.08, 0.92]）；再用全新上下文的审稿模型打分，低于 7/10 不出片。
```

4 条可复制提示词（原文，把 `[PROJECT NAME]` 换成你的项目）：

Prompt 1 — The Master Coordinator（Gemini 4 Neon 或 Claude Opus 5.5）

```text
You are the 3D Production Director for [PROJECT NAME] in Blender 5.3.
Before spawning any builder, write SPEC.md in the project root with:
1. Exact shared world coordinate system (1 unit = 1 meter, ground Z = 0.000, exact X/Y/Z bounds per asset).
2. Locked PBR material palette (wet stone/asphalt strictly Metallic = 0.0 + Coat Weight 0.85, zero global world volume fog).
3. Exact asset manifest split across parallel builder teams (each builder outputs clean standalone .blend files with packed materials and build_stage 1-4 tags).
4. Render & QA plan: detached PPID 1 shell scripts, sips -Z 960 check images (max 2 images opened per turn), world_to_camera_view 0-clipping check.

Step 1: Delegate concept & orthographic reference sheets to Codex (GPT Image, zero baked text).
Step 2: Spawn parallel builders once references are verified on disk.
Step 3: Assemble master.blend, verify Clay + Lit renders, and pass to a fresh-context QA reviewer (must score >= 7/10 before final render).
```

Prompt 2 — Studio Concept & Reference Sheet Generator（ChatGPT / Codex + GPT Image）

```text
Generate studio reference PNGs for [PROJECT NAME] using built-in GPT Image with ZERO baked text, labels, watermarks, or UI overlays:
1. 00_master_concept.png (16:9 wide establishing shot showing exact architecture, mood lighting, wet ground reflections, and focal landmark).
2. 01_hero_ortho.png (clean orthographic side + 3/4 turnaround on neutral studio background for millimeter proportion matching).
3. 02_asset_sheet.png (clean 2x2 grid of 4 isolated hero props on neutral backdrop, centered in each quadrant with clean margins).
After saving, slice the 2x2 sheet with Pillow into 4 exact 512x512 quadrant crops and verify every PNG exists and is non-empty on disk.
```

Prompt 3 — Parallel Modular 3D Builder（Claude / Codex / Gemini）

```text
You are Builder [N] for [PROJECT NAME] in Blender 5.3 (headless CLI).
Read SPEC.md and inspect your assigned reference PNG(s) in references/ (resized <= 960px).
Build real 3D geometry ONLY (zero camera projection, zero flat image cards) matching SPEC.md coordinates strictly:
- Ground contact exact at Z = 0.000, all scale applied, clean normals, bevelled edges, zero z-fighting.
- Tag major structural groups with custom property build_stage = 1..4 for timelapse assembly.
- Pack all procedural/generated textures into assets/[ASSET_NAME].blend.
- Render one 960px studio QA preview in previews/[ASSET_NAME].png and report exact object count, triangle count, and bounding box check.
```

Prompt 4 — Fresh-Context Visual QA Reviewer（独立模型，零建造记录）

```text
You are an independent 3D Art Director reviewing a Blender 5.3 production render.
Compare the target reference(s) against the rendered QA frames (max 2 resized 960px images at a time).
Check strictly for:
1. Silhouette & proportion match against reference.
2. Ground contact (any floating props, gaps, or intersections).
3. Lighting & reflection defects (metallic glare blobs on wet ground, global fog washout, blown highlights, clipped geometry).
4. Material craft & scene density.
Output an honest score out of 10 and a numbered list of exact code-level fixes.
Do NOT pass anything below 7/10.
```

当晚 90 分钟协议：

```text
0–10 分安装 Blender 5.3 和技能库；10–20 用 Prompt 2 出参考；20–30 用 Prompt 1 锁定坐标和材质；30–55 并行 3–4 个 builder（建筑给 Claude，机械道具给 Codex，组装/look-dev 给 Gemini）；55–75 用 Prompt 4 修到 7/10；75–90 脱离进程出 Clay + Lit。
```

## 备注

- 整理未给出确切发布日。文件名以及 YAML 的 `published`、`collected` 使用收录日 2026-11-29，不把收录日写成原帖发布时间。当晚整理覆盖 2026-11-28 20:50 至 2026-11-29 20:50（Asia/Shanghai）。
- 文章也提醒：纯代码建模擅长建筑、载具、硬表面；人脸和真实布料还是要雕刻或外部绑定。
- 文章 `2125184532324503552` 是这条原帖的配套手册，不单独成条。
