---
title: Tesseract + Claude 做 80 年代雨夜厨房：作者 1–5 步
source_url: https://x.com/trymirage/status/2118749777814774248
source_label: 原帖
author: Mirage（@trymirage）
published: '2026-11-07'
collected: '2026-11-25'
collected_from: X 助手书签整理第 53 条
summary: 用一张雨夜厨房静帧反求相机，再在 Tesseract 里脚本搭建、动画、声音和渲染，并诚实写明院子和雨是 2D 卡片。
use_cases: 按概念图对齐三维房间、分轮对照参考图修改；适合学「3D 房间 + 2D 远景」的混合做法。不是 Codex 实测。
tags:
- Tesseract
- Claude
- 室内
- 相机反求
- 合成
group: x
slug: 2026-11-07-trymirage-rainy-80s-kitchen
timezone: Asia/Shanghai
cover: preview/media/2026-11-07-trymirage-rainy-80s-kitchen/cover.jpg
images:
  - preview/media/2026-11-07-trymirage-rainy-80s-kitchen/cover.jpg
video: preview/media/2026-11-07-trymirage-rainy-80s-kitchen/video.mp4
---

# Tesseract + Claude 做 80 年代雨夜厨房：作者 1–5 步

**一句话要点：** 用一张雨夜厨房静帧反求相机，再在 Tesseract 里脚本搭建、动画、声音和渲染，并诚实写明院子和雨是 2D 卡片。

## 来源信息

- **来源链接：** [原帖](https://x.com/trymirage/status/2118749777814774248)
- **作者：** Mirage（@trymirage）
- **发布日期：** 2026-11-07（Asia/Shanghai）
- **收录日期：** 2026-11-25（Asia/Shanghai）
- **收录来自：** X 助手书签整理第 53 条
- **适用场景：** 按概念图对齐三维房间、分轮对照参考图修改；适合学「3D 房间 + 2D 远景」的混合做法。不是 Codex 实测。
- **标签：** `Tesseract` · `Claude` · `室内` · `相机反求` · `合成`

## 版权与出处

本文整理自作者的公开内容，仅供学习与参考，**不是本仓库作者的原创作品**。转载、改编或商用请遵守原作者和平台的许可；完整原文以源链接为准。

## 可复制的提示词或关键步骤

X 助手注明：已检查的作者步骤帖里没有可复制的大段提示词，但 1–5 步本身写得很清楚。

### 1/ 参考

[原帖](https://x.com/trymirage/status/2118749779299639401)

```text
1/ Reference. One still from GPT Image 2.6: a messy 80s kitchen, rainy night, full moon. Claude Code solved its camera from the vanishing points (21 mm lens, eye height 134 cm) so the 3D room lines up with the picture.
```
### 2/ 搭建

[原帖](https://x.com/trymirage/status/2118749780478177788)

```text
2/ Build. Claude Code wrote scripts that build the room in Tesseract: cabinets, appliances, props, materials and lights, with GPT Image 2.6 making textures to match. Two AI critic agents compared every round to the reference and sent back fix lists.
```
### 3/ 动画

[原帖](https://x.com/trymirage/status/2118749781921014109)

```text
3/ Animate. A slow push-in. The microwave turntable spins as the display counts down; at :00 it beeps three times and the lamp goes out. Rain falls at three depths. The lightning is real light in the scene, and in the close strike a creature stands in the yard.
```
### 4/ 声音与渲染

[原帖](https://x.com/trymirage/status/2118749783284163023)

```text
4/ Sound and render. Rain, thunder and the microwave hum are ElevenLabs sound effects, the beeps are synthesized, and the thunder is timed to each flash's distance. Path-traced at 128 samples per pixel in 1080p: about 45 min for 312 frames on one RTX PRO 6000.
```
### 5/ 证明是 3D

[原帖](https://x.com/trymirage/status/2118749784953511975)

```text
5/ Proof it's 3D: the shot opens as grey clay, then a wipe reveals the render. Honest cheats: the yard is a relit 2D backplate, and the rain and the creature are 2D cards. The shot is one editable Tesseract file, so you can move the camera and re-render.
```

## 备注

流程完整，但已检查的作者步骤帖里没有可复制的提示词。作者自己写明了取巧：院子是 2D 背景板，雨和生物是 2D 卡片。不要把成片当成全部由三维实体构成。
