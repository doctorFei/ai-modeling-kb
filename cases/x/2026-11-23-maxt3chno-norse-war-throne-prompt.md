---
title: 北欧战王座：Blender MCP 从零自建的完整提示词
source_url: https://x.com/maxt3chno/status/2124625701697368556
source_label: 作者回复（提示词原文）
author: Max（@maxt3chno）
published: '2026-11-23'
collected: '2026-11-25'
collected_from: X 助手书签整理第 1 条（优先细读）
summary: 一条可直接粘贴的英文提示词：空场景起步、只走 Blender MCP、禁止外部资产和参考图，做约 2.2–2.8 米高的黑暗奇幻王座，并用面数与多角度渲染验收。
use_cases: 把「先检查 MCP、空场景自建、禁止成品资产、数字验收」改成自己的 Codex / Claude 道具测试题。
tags:
- Blender
- Blender MCP
- 道具
- 提示词
- 验收
group: x
slug: 2026-11-23-maxt3chno-norse-war-throne-prompt
timezone: Asia/Shanghai
cover: preview/media/2026-11-23-maxt3chno-norse-war-throne-prompt/cover.jpg
images:
  - preview/media/2026-11-23-maxt3chno-norse-war-throne-prompt/cover.jpg
video: preview/media/2026-11-23-maxt3chno-norse-war-throne-prompt/video.mp4
---

# 北欧战王座：Blender MCP 从零自建的完整提示词

**一句话要点：** 一条可直接粘贴的英文提示词：空场景起步、只走 Blender MCP、禁止外部资产和参考图，做约 2.2–2.8 米高的黑暗奇幻王座，并用面数与多角度渲染验收。

## 来源信息

- **来源链接：** [作者回复（提示词原文）](https://x.com/maxt3chno/status/2124625701697368556)
- **相关链接：** [父帖（盲测对比，不是提示词本身）](https://x.com/maxt3chno/status/2124625485590327733)
- **作者：** Max（@maxt3chno）
- **发布日期：** 2026-11-23（Asia/Shanghai）
- **收录日期：** 2026-11-25（Asia/Shanghai）
- **收录来自：** X 助手书签整理第 1 条（优先细读）
- **适用场景：** 把「先检查 MCP、空场景自建、禁止成品资产、数字验收」改成自己的 Codex / Claude 道具测试题。
- **标签：** `Blender` · `Blender MCP` · `道具` · `提示词` · `验收`

## 版权与出处

本文整理自作者的公开内容，仅供学习与参考，**不是本仓库作者的原创作品**。转载、改编或商用请遵守原作者和平台的许可；完整原文以源链接为准。

## 可复制的提示词或关键步骤

提示词约束可归纳为：只通过 Blender MCP 工作，连不上就停止；清空默认物体；全部在 Blender 内自建，禁止下载或导入成品资产、参考图和外部分成；王座三角面 15–20 万，其余场景元件合计不超过 2000；用 EEVEE 多角度实时看；保存 `throne.blend` 与 1080×1920 静帧，并汇报面数与做法。

下面是 X 助手从作者回复中抄录的提示词原文：

```text
PROMPT

TASK
Create a 3D model in Blender: an ancient Norse war-king's throne from a
dark-fantasy world. It should feel heavy, old, grim and powerful.

What I want to see:
- Size: about 2.2 m tall without the antlers, about 2.8 m tall with them.
  Wide and massive.
- Base: a stepped platform of dark, weathered stone with carved
  interlaced Norse knotwork on the front step.
- Backrest: tall, arched, made of vertical dark wooden planks. Two
  intertwined serpent-dragons are carved in relief on it, their bodies
  braided together, heads facing each other at the top.
- Top: a deer skull with huge antlers, mounted inside an iron ring at
  the top of the backrest and bound with rope.
- Side posts: two thick carved wooden posts covered in knotwork,
  reinforced with riveted iron bands. A large bearded battle axe is
  mounted on top of each post, blades facing outward.
- Banners: a tattered dark-red cloth banner hangs from an iron rod on each
  side, below the axes, with a pale Norse symbol on it. The bottom edges
  are torn and frayed.
- Armrests: ending in carved snarling wolf or dragon heads with open jaws.
- Seat: draped with a heavy, torn dark-red cloth with a woven knotwork
  stripe down the middle, hanging over the front edge.
- Wear: old cracked wood, dull dark iron and bronze, dirt and dust in the
  carvings, faded and frayed fabric. Very textured and highly detailed.
  It must look ancient and real, not clean, not plastic, not cartoony.

The exact shapes, carving patterns and smaller details are up to you.

WORKING FOLDER
Your working folder is: [FOLDER]
Save all files there and nowhere else.

SETUP
- You must work through the Blender MCP connection only.
- Before doing anything else, check the Blender MCP connection. If you cannot
  connect, STOP immediately and tell me. Do not try to work around it (no
  writing scripts for me to run manually, no other tools).
- Start from an empty scene: delete all default objects first.
- You can and should look at the viewport and renders through the MCP to check
  and improve your work.
- There is no limit on iterations. Keep working until you consider the result
  finished. Work autonomously and do not ask me questions.

RULES
- Create everything yourself inside Blender: modeling, sculpting, modifiers,
  geometry nodes, shader nodes, procedural textures, cloth simulation,
  texture painting and baking are all allowed.
- Stay inside your working folder. Do NOT read, list, search or open any
  files or folders outside it (no browsing my other projects, user folders,
  config files, or other drives). The only things you may access are your
  working folder and Blender through the MCP.
- Inside Blender, do not open, append or link any other .blend files.
- You MAY use the internet only for Blender / Python API documentation and
  technical help.
- You MUST NOT download or import any ready-made models, textures, images,
  HDRIs, materials, add-ons, asset packs or asset libraries (including the Poly
  Haven, Sketchfab and Hyper3D/Rodin integrations, if your MCP offers them).
- You MUST NOT search for or look at reference images of thrones or similar
  objects.
- You MUST NOT use external AI generators (image, texture or 3D).
- Do not read or write any memory, notes or rules files, and do not use
  knowledge from my previous projects. Work only from this prompt.

POLYGON BUDGET
- The throne must be between 150,000 and 200,000 triangles, counted with
  all modifiers evaluated, as shown in Blender's scene statistics.
- Fine detail beyond that budget must come from materials (procedural
  textures, bump/normal maps, or baked maps you generated yourself).
- Scene elements other than the throne (a ground plane, a backdrop) must
  stay simple: max 2,000 triangles in total.

PRESENTATION
- I will record a video myself by orbiting around the throne in the Blender
  viewport (Rendered shading mode), so it must look impressive in real time
  from every angle.
- Use EEVEE as the render engine. All materials and effects must look good in
  EEVEE viewport rendering.
- Place the throne at the world origin, standing on the ground, with its
  object origin at the center of the throne so it orbits nicely.
- Set up lighting, world background and atmosphere for a dark-fantasy mood
  that works from ALL viewing angles, not just from one camera. Use only
  Blender lights, world shaders and volumetrics, no external HDRIs.
- The scene must stay smooth in the viewport: no effects that make real-time
  orbiting laggy.
- Save to the working folder:
  - throne.blend
  - render_hero.png: one EEVEE still at 1080x1920 as a thumbnail.

FINAL REPORT
When you are done, report:
- the final triangle count of the throne
- a short description of how you made it (techniques, materials, carvings)
- confirmation that no external assets were used
```

## 备注

- 父帖用 Opus 5.5 与 Gemini 4 Neon 做盲测。X 助手注明对比视频未看，不能根据画面判断左右谁是 Opus。这不是 Codex 实测。
- 与本库另一条「侧视 Desert Eagle 道具提示词」是同一作者的不同实验，不要混为一谈。
