---
title: Fable + Blender MCP 做旧车站 15 秒漫游：作者步骤①–⑤
source_url: https://x.com/hayashimon1/status/2121943011525624151
source_label: 原帖
author: ハヤシモン｜AI × 個人開発（@hayashimon1）
published: '2026-11-15'
collected: '2026-11-25'
collected_from: X 助手书签整理第 25–26 条
summary: 把旧车站拆成可单独重跑的程序来搭建，作者在原串里写了材料和参考、搭建到质感等步骤。
use_cases: 室外站点、街道一段、模块化场景：按部分重建，而不是一个脚本重建整个空间。
tags:
- Blender
- Blender MCP
- Fable
- 建筑
- 场景
- 模块化
group: x
slug: 2026-11-15-hayashimon-old-station-steps
timezone: Asia/Shanghai
cover: preview/media/2026-11-15-hayashimon-old-station-steps/cover.jpg
images:
  - preview/media/2026-11-15-hayashimon-old-station-steps/cover.jpg
video: preview/media/2026-11-15-hayashimon-old-station-steps/video.mp4
---

# Fable + Blender MCP 做旧车站 15 秒漫游：作者步骤①–⑤

**一句话要点：** 把旧车站拆成可单独重跑的程序来搭建，作者在原串里写了材料和参考、搭建到质感等步骤。

## 来源信息

- **来源链接：** [原帖](https://x.com/hayashimon1/status/2121943011525624151)
- **相关链接：** [步骤① 材料和参考](https://x.com/hayashimon1/status/2121943040764051774)
- **相关链接：** [步骤②](https://x.com/hayashimon1/status/2121943052948545593)
- **相关链接：** [步骤③](https://x.com/hayashimon1/status/2121943064688341428)
- **作者：** ハヤシモン｜AI × 個人開発（@hayashimon1）
- **发布日期：** 2026-11-15（Asia/Shanghai）
- **收录日期：** 2026-11-25（Asia/Shanghai）
- **收录来自：** X 助手书签整理第 25–26 条
- **适用场景：** 室外站点、街道一段、模块化场景：按部分重建，而不是一个脚本重建整个空间。
- **标签：** `Blender` · `Blender MCP` · `Fable` · `建筑` · `场景` · `模块化`

## 版权与出处

本文整理自作者的公开内容，仅供学习与参考，**不是本仓库作者的原创作品**。转载、改编或商用请遵守原作者和平台的许可；完整原文以源链接为准。

## 可复制的提示词或关键步骤

下面是 X 助手从作者原串抄录的步骤①–⑤原文：

```text
① 材料
参考画像3枚と、平面図の SVG を渡しました。平面図から寸法と配置を、参考画像から質感と光を決めています。画像生成はGPTのimgae2.6を使用。
```

```text
② 部位ごとに分けて作る
土台、屋根、駅舎、小物、森、住宅、改札、駅前、照明と、部位ごとに指示プログラムを分けました。全部で19本です。直したい部位だけ流し直せるので、シーン全体を作り直さずに済みます。
```

```text
③ 素材
木、低木、鉢植え、消火器、室外機などは Poly Haven（CC0）のモデルを使いました。床や壁、アスファルトのテクスチャも同じです。運賃表や看板、発車標の画像もプログラムで描いて貼っています。
```

```text
④ 光と色
夕方の太陽と、ホーム全体に回す暖色のエリアライト1灯、それに蛍光灯です。発色は Filmic の High Contrast。AgX だと空が白く抜けました。敷石の赤みは光ではなく石の色が原因で、彩度を下げて直しています。
```

```text
⑤ カメラ
GoPro を付けて歩く想定で、魚眼 17.5mm、24fps、360コマ。最初は揺れが大きすぎたので小さくしました。本レンダーの前にプレイブラストで動きを確認しています。
```

## 备注

参考图管质感和光，平面图（作者未公开 SVG）管尺寸和摆放；场景拆成 19 个可单独重跑的程序；自然物和部分纹理用 Poly Haven，标牌用程序画图；灯光用晚霞、暖色区域光和荧光灯，Filmic High Contrast，石材偏红就改材质饱和度而不是继续改灯；相机按行走 GoPro 设想，17.5mm、24fps、360 帧，先减晃动并用 playblast 预览。没有一份总提示词。工具是 Fable 5.2，不是 Codex。
X 助手在其他整理中还提到：输入包括参考图和平面图，场景可拆成多份可单独重跑的程序（地基、屋顶、站房、小物、树林、住宅、检票口、站前和照明等）。若与上面原串步骤有出入，以原串原文为准。这不是 Codex 实测。
