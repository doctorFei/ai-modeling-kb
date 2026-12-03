---
title: 让 AI 写 Three.js 最容易踩的两个坑，以及可安装的技能包
source_url: https://x.com/LawrenceW_Zen/status/2128115730109616623
source_label: 原帖
author: 劳伦斯（@LawrenceW_Zen）
published: '2026-12-03'
collected: '2026-12-03'
collected_from: X 建模帖助手「今晚的 3D 建模帖整理」2026-12-03 晚间第 7 条
summary: 用 Gemini Neon 多轮迭代，做了一座可 360° 旋转的浮空古堡：无外部模型、贴图和音频，约 4400 行、157 KB 的纯 JS + Three.js，浏览器里 50+ FPS。
use_cases: 浏览器里的建筑展示、互动场景、Three.js 关卡。
tags:
- Three.js
- 工具链
- 建筑
- 场景
- 工作流
group: x
slug: 2026-12-03-lawrencew-zen-threejs-skills-pitfalls
timezone: Asia/Shanghai
---

# 让 AI 写 Three.js 最容易踩的两个坑，以及可安装的技能包

**一句话要点：** 用 Gemini Neon 多轮迭代，做了一座可 360° 旋转的浮空古堡：无外部模型、贴图和音频，约 4400 行、157 KB 的纯 JS + Three.js，浏览器里 50+ FPS。

## 来源信息

- **来源链接：** [原帖](https://x.com/LawrenceW_Zen/status/2128115730109616623)
- **相关链接：** [CloudAI-X/threejs-skills](https://github.com/CloudAI-X/threejs-skills)
- **相关链接：** [scottstts/Threejs-Awesome-Graphics-Agent-Skills](https://github.com/scottstts/Threejs-Awesome-Graphics-Agent-Skills)
- **相关链接：** [viettranx/3dviz-pro-max](https://github.com/viettranx/3dviz-pro-max)
- **相关链接：** [majidmanzarpour/threejs-game-skills](https://github.com/majidmanzarpour/threejs-game-skills)
- **作者：** 劳伦斯（@LawrenceW_Zen）
- **发布日期：** 整理未给出确切发布日，YAML published 使用收录日（Asia/Shanghai）
- **收录日期：** 2026-12-03（Asia/Shanghai）
- **收录来自：** X 建模帖助手「今晚的 3D 建模帖整理」2026-12-03 晚间第 7 条
- **适用场景：** 浏览器里的建筑展示、互动场景、Three.js 关卡。
- **标签：** `Three.js` · `工具链` · `建筑` · `场景` · `工作流`

## 版权与出处

本文整理自作者的公开内容，仅供学习与参考，**不是本仓库作者的原创作品**。转载、改编或商用请遵守原作者和平台的许可；完整原文以源链接为准。

## 可复制的提示词或关键步骤

两个坑、技能包简介和已写出的安装命令按整理原文抄录。其余三个仓库没有安装命令，下面不补。

```text
两个坑（原文要点）：一是模型经常把老版本过时 API 混着写；二是默认出图太干净，近看像塑料乐高，得反复返工做旧和抠细节。

推荐技能包：
- 防过期 API：[CloudAI-X/threejs-skills](https://github.com/CloudAI-X/threejs-skills)（锁 three@0.186、R3F 9.8、drei 10.7 和 WebGPU/TSL）。安装：`npx skills add cloudai-x/threejs-skills`
- 专治塑料感：[scottstts/Threejs-Awesome-Graphics-Agent-Skills](https://github.com/scottstts/Threejs-Awesome-Graphics-Agent-Skills)（造型、PBR、自定义纹理、GLSL/TSL、后处理和粒子）
- 场景配方：[viettranx/3dviz-pro-max](https://github.com/viettranx/3dviz-pro-max)（打通 Three.js 和 Blender，带场景配方和可运行案例）
- 重交互/网页游戏：[majidmanzarpour/threejs-game-skills](https://github.com/majidmanzarpour/threejs-game-skills)

作者建议：日常 3D 展示装前 3 个；要做可玩 Demo 再补第 4 个；若走 React，可再加 `npx skills add EnzeD/r3f-skills`。
```

## 备注

- 整理未给出确切发布日。文件名以及 YAML 的 `published`、`collected` 使用收录日 2026-12-03，不把收录日写成原帖发布时间。
- 整理写出的安装命令只有 `npx skills add cloudai-x/threejs-skills` 和 `npx skills add EnzeD/r3f-skills`。CloudAI-X/threejs-skills、scottstts/Threejs-Awesome-Graphics-Agent-Skills、viettranx/3dviz-pro-max、majidmanzarpour/threejs-game-skills 只保留整理里的链接与简介，没有补写安装命令。
- 仓库链接里的 `CloudAI-X` 与安装命令里的 `cloudai-x` 按整理原文分别保留，没有统一大小写。
