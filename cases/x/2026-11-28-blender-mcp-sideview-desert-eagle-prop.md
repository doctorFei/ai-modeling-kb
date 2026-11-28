---
title: 用一张侧视参考图，让 Blender MCP 从零建 AAA 游戏道具（完整提示词）
source_url: https://x.com/maxt3chno/status/2126445523355787328
source_label: 对比实验原帖
author: Max（@maxt3chno）
published: '2026-11-28'
collected: '2026-11-28'
collected_from: X 建模帖助手「可复用 3D 建模帖整理｜2026-11-28」第 2 条
summary: 同一张侧视参考、同一条提示词，比较 Fable 5.2、Astra 6.2、Gemini 4 Carbon 从零做 Desert Eagle 风格道具；完整提示词写在回复里。
use_cases: 硬表面道具、枪械或装饰性静模：按单张侧视参考做外形、浮雕装饰、材质和多视角验收。可改写成 Codex / Claude 的道具测试题。
tags:
- Blender
- Blender MCP
- 硬表面
- 道具
- 提示词
- 参考图验收
group: x
slug: 2026-11-28-blender-mcp-sideview-desert-eagle-prop
timezone: Asia/Shanghai
cover: preview/media/2026-11-28-blender-mcp-sideview-desert-eagle-prop/cover.jpg
images:
  - preview/media/2026-11-28-blender-mcp-sideview-desert-eagle-prop/cover.jpg
video: preview/media/2026-11-28-blender-mcp-sideview-desert-eagle-prop/video.mp4
---

# 用一张侧视参考图，让 Blender MCP 从零建 AAA 游戏道具（完整提示词）

**一句话要点：** 同一张侧视参考、同一条提示词，比较 Fable 5.2、Astra 6.2、Gemini 4 Carbon 从零做 Desert Eagle 风格道具；完整提示词写在回复里。

## 来源信息

- **来源链接：** [对比实验原帖](https://x.com/maxt3chno/status/2126445523355787328)
- **相关链接：** [完整提示词所在回复](https://x.com/maxt3chno/status/2126446209195782182)
- **作者：** Max（@maxt3chno）
- **发布日期：** 2026-11-28（Asia/Shanghai）
- **收录日期：** 2026-11-28（Asia/Shanghai）
- **收录来自：** X 建模帖助手「可复用 3D 建模帖整理｜2026-11-28」第 2 条
- **适用场景：** 硬表面道具、枪械或装饰性静模：按单张侧视参考做外形、浮雕装饰、材质和多视角验收。可改写成 Codex / Claude 的道具测试题。
- **标签：** `Blender` · `Blender MCP` · `硬表面` · `道具` · `提示词` · `参考图验收`

## 版权与出处

本文整理自作者的公开内容，仅供学习与参考，**不是本仓库作者的原创作品**。转载、改编或商用请遵守原作者和平台的许可；完整原文以源链接为准。

## 对比实验说明（原帖）

作者写道：有人劝他「别再在 Blender 里用 Opus 5.5」。于是用 **Fable 5.2、Astra 6.2、Gemini 4 Carbon**，从零做一把 3D Desert Eagle。帖中给出的耗时与进度为：Left 21 min, 11%；Center 11 min, 15%；Right 41 min, 6%。作者说这次提示词由 Astra 撰写，三个模型都跑在 High。作者在回复里的评价是：自己三个结果都不满意，并认为提示词是瓶颈，Astra 甚至懒得写一条合格提示词。

下面是三个模型共用的那条完整提示词原文（来自回复帖，已去掉前后评语）。

## 可复制的提示词或关键步骤

```text
PROMPT 

Use Blender MCP to build an original, AAA-quality 3D game prop from scratch, matching the attached side-view image as closely as possible. Work directly in Blender and deliver the finished scene. The asset is a static, non-functional digital prop for close-up rendering. Model the visible exterior only, with solid, closed geometry and no internal mechanisms.

Reference image:
Use the image as the visual authority. Match this particular silhouette, ornament placement, and finish even where they differ from a familiar production pistol. The reference shows one side. Use artistic judgment for depth and unseen surfaces, keeping them consistent with the visible design.

1. Establish the silhouette

Load the reference as a camera-aligned guide and set up an orthographic camera with the pistol pointing right. Lock the camera once the framing matches. Trace the outer contour and the opening inside the trigger guard. Pay particular attention to the long, nearly level upper body, the angled front face, the swept rear overhang, the backward rake of the grip, and the thin stepped lip at its base. Check the silhouette against the reference before spending time on detail. Keep the checkerboard confined to the reference image.

2. Build the three-dimensional form

Create all geometry yourself in Blender. Do not import, download, or kitbash ready-made models, scans, weapon parts, or ornament meshes. Use deliberate cross-sections to shape the rounded upper ridge, broad side flats, recessed panels, and tapered grip. Give the trigger guard a changing cross-section that blends naturally into the frame. Build the visible sight silhouettes, diagonal rear serrations, shorter front grooves, exterior controls, screw heads, and inset grip panels. Match their placement and spacing to the image.

Use bevel widths appropriate to each feature. The broad metal edges should catch a continuous strip of light, while the panel seams and engraved edges should stay crisp. Inspect the model from both three-quarter views under a moving studio light. Correct pinching, uneven highlights, and flat-looking transitions before adding surface wear.

3. Recreate the ornament by hand

The eagle is the focal point. Match its position on the forward side panel, its head facing left, the upward sweep of its wings, and the layered rows of feathers. Build the silhouette and main feather groups with custom curves or meshes. Give them shallow relief so the upper edges catch light and the cuts between feather groups hold shadow. Recreate the flowing banner beneath the eagle, the scrolls at its ends, and the stars above and beside the wings. Match the arrangement in the image, including its asymmetry.

On the black grip panel, create a recessed border, a dense irregular stipple, and the large curling ornament around the two visible screw heads. Keep the stipple finer and lower than the ornamental lines so the pattern stays readable. The reference image is a modeling guide only. Do not project it onto the mesh or use it as a finished texture.

4. Match the materials

Recreate the aged silver-gray upper body, subtly warmer gunmetal frame, dark hardware, and nearly black textured grip. Build the finish in layers. Use broad roughness variation for the metal surface, fine directional marks for brushing, and sparse scratches for wear. Concentrate polished highlights on exposed ridges and corners. Preserve quieter areas across the side flats so the eagle remains legible.

Prefer original procedural Blender materials. If an external texture is essential, use only a raster image from its original publisher with an explicit CC0 license. Record the source URL and license in a Blender text block. Skip any asset whose license cannot be verified. Do not download or execute third-party scripts, installers, add-ons, or asset packs.

5. Verify and deliver

Save the editable .blend file with named objects, materials, cameras, and collections. Keep the custom ornament curves or source meshes editable. Pack any approved external textures into the file.

Render a matching orthographic side view, a front three-quarter view, and a close-up of the eagle and grip ornament. Use neutral studio lighting with a long, soft reflection across the upper metalwork so the surface curvature is easy to judge. Overlay the side render on the reference at partial opacity. Inspect the front profile, rear overhang, grip angle, trigger-guard opening, and eagle placement. Correct visible mismatches and render again.

Finish by reporting the saved file paths and briefly identifying which unseen details were inferred from the single reference view.
```

## 备注

- 这是一条「从零自建、禁止套用现成武器零件、侧视参考为视觉权威、最后要把侧视渲染叠在参考图上检查」的道具题，不是现成模型下载说明。
- 参考图本身在原帖附件里，本库不转载该图。
