---
title: 暗黑奇幻爪形护手：只走 Blender MCP 的完整道具提示词
source_url: https://x.com/maxt3chno/status/2127362438538412112
source_label: 原帖
author: Max（@maxt3chno）
published: '2026-11-30'
collected: '2026-11-30'
collected_from: X 建模帖助手「今晚的 3D 建模帖整理」2026-11-30 第 2 条
summary: 一条可直接丢给 Blender MCP 的英文提示词：空场景起步、禁止外挂资产和参考图，做约 55 cm 的爪形护手，并用 8 万到 10 万三角和 EEVEE 实时展示验收。
use_cases: 用 Codex 或 Claude 经 Blender MCP 从零做高细节道具。尺寸、面数、EEVEE 验收和禁止外挂资产可以留下，外观描述可以换成门厅构件、灯具或家具。
tags:
- Blender
- Blender MCP
- 道具
- 提示词
- 验收
group: x
slug: 2026-11-30-maxt3chno-blender-mcp-clawed-gauntlet
timezone: Asia/Shanghai
---

# 暗黑奇幻爪形护手：只走 Blender MCP 的完整道具提示词

**一句话要点：** 一条可直接丢给 Blender MCP 的英文提示词：空场景起步、禁止外挂资产和参考图，做约 55 cm 的爪形护手，并用 8 万到 10 万三角和 EEVEE 实时展示验收。

## 来源信息

- **来源链接：** [原帖](https://x.com/maxt3chno/status/2127362438538412112)
- **作者：** Max（@maxt3chno）
- **发布日期：** 整理未给出确切发布日；YAML `published` 使用收录日 2026-11-30（Asia/Shanghai）
- **收录日期：** 2026-11-30（Asia/Shanghai）
- **收录来自：** X 建模帖助手「今晚的 3D 建模帖整理」2026-11-30 第 2 条
- **适用场景：** 用 Codex 或 Claude 经 Blender MCP 从零做高细节道具。尺寸、面数、EEVEE 验收和禁止外挂资产可以留下，外观描述可以换成门厅构件、灯具或家具。
- **标签：** `Blender` · `Blender MCP` · `道具` · `提示词` · `验收`

## 版权与出处

本文整理自作者的公开内容，仅供学习与参考，**不是本仓库作者的原创作品**。转载、改编或商用请遵守原作者和平台的许可；完整原文以源链接为准。

## 可复制的提示词或关键步骤

下面是整理抄出的英文提示词原文。约束包括：只走 Blender MCP，连不上就停止；从空场景做起；禁止外挂资产和参考图；护手 80,000 到 100,000 三角；用 EEVEE 实时展示。

```text
PROMPT

TASK
Create a 3D model in Blender: a clawed gauntlet from a dark-fantasy
horror world. It should feel ancient, dangerous and full of dark magic, like
armor made for a demon.

What I want to see:
- Size: about 55 cm long from the forearm opening to the claw tips.
- Shape: an armored gauntlet covering the hand and forearm, hollow inside
  and open at the forearm end, as if worn on an invisible hand. Fingers
  slightly curled, as if about to strike.
- Fingers: five armored fingers, each made of several overlapping dark-iron
  plates, ending in long, curved, razor-sharp claws.
- Claws: made of dark purple-black crystal, faceted, with glowing red cracks
  running through them.
- Back of the hand: a large glowing purple-red crystal set in an ornate
  mount, surrounded by bone-like spikes and growths spreading out over the metal like a claw.
- Forearm: layered dark-iron plates with spikes on the edges, bone ridges growing along the top, and leather straps with buckles.
- Runes: glowing purple runes engraved on the finger plates and the forearm, and a larger glowing purple sigil on the forearm.
- Underlayer: between the plates, dark scaled material with glowing red-purple veins, like the skin of something alive.
- Hanging detail: short chains hang from the wrist, one of them ending in a small red crystal pendant.
- Wear: old, scratched, pitted iron, rough weathered bone, cracked leather. Very textured and highly detailed. It must look ancient and real, not clean, not plastic, not cartoony.
The exact shapes, rune designs and smaller details are up to you.

WORKING FOLDER
Your working folder is:
Save all files there and nowhere else.

SETUP
- You must work through the Blender MCP connection only.
- Before doing anything else, check the Blender MCP connection. If you cannot connect, STOP immediately and tell me. Do not try to work around it (no writing scripts for me to run manually, no other tools).
- Start from an empty scene: delete all default objects first.
- You can and should look at the viewport and renders through the MCP to check and improve your work.
- There is no limit on iterations. Keep working until you consider the result finished. Work autonomously and do not ask me questions.

RULES
- Create everything yourself inside Blender: modeling, sculpting, modifiers, geometry nodes, shader nodes, procedural textures, cloth simulation, texture painting and baking are all allowed.
- Stay inside your working folder. Do NOT read, list, search or open any files or folders outside it (no browsing my other projects, user folders, config files, or other drives). The only things you may access are your working folder and Blender through the MCP.
- Inside Blender, do not open, append or link any other .blend files.
- You MAY use the internet only for Blender / Python API documentation and technical help.
- You MUST NOT download or import any ready-made models, textures, images, HDRIs, materials, add-ons, asset packs or asset libraries (including the Poly Haven, Sketchfab and Hyper3D/Rodin integrations, if your MCP offers them).
- You MUST NOT search for or look at reference images of gauntlets, claws or similar objects.
- You MUST NOT use external AI generators (image, texture or 3D).
- Do not read or write any memory, notes or rules files, and do not use knowledge from my previous projects. Work only from this prompt.

POLYGON BUDGET
- The gauntlet must be between 80,000 and 100,000 triangles, counted with all modifiers evaluated, as shown in Blender's scene statistics.
- Fine detail beyond that budget must come from materials (procedural textures, bump/normal maps, or baked maps you generated yourself).
- Scene elements other than the gauntlet (a ground plane, a backdrop) must stay simple: max 2,000 triangles in total.

PRESENTATION
- I will record a video myself by orbiting around the gauntlet in the Blender viewport (Rendered shading mode), so it must look impressive in real time from every angle.
- Use EEVEE as the render engine. All materials and glowing effects must look good in EEVEE viewport rendering.
- Display the gauntlet floating at the world origin, roughly horizontal with the claws pointing forward, as if worn by an invisible hand. Set its object origin at the center of the gauntlet so it orbits nicely.
- Set up lighting, world background and atmosphere for a dark-fantasy horror mood that works from ALL viewing angles, not just from one camera. Use only Blender lights, world shaders and volumetrics, no external HDRIs.
- The scene must stay smooth in the viewport: no effects that make real-time orbiting laggy.
- Save to the working folder:
  - gauntlet.blend
  - render_hero.png: one EEVEE still at 1080x1920 as a thumbnail.

FINAL REPORT
When you are done, report:
- the final triangle count of the gauntlet
- a short description of how you made it (techniques, materials, glowing effects)
- confirmation that no external assets were used
```

## 备注

- 整理未给出确切发布日。文件名以及 YAML 的 `published`、`collected` 使用收录日 2026-11-30，不把收录日写成原帖发布时间。
- 原帖和整理里的 WORKING FOLDER 路径是空的。`Your working folder is:` 后面没有目录。使用前请填入自己的工作目录。本条不补路径。
- 这是另一条帖（status 2127362438538412112），与已收录的侧视 Desert Eagle（2126445523355787328）和北欧战王座不是同一篇。
