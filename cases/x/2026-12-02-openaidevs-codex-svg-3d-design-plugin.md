---
title: "Codex 的 SVG & 3D Design 插件：先出概念图再建模"
source_url: https://x.com/OpenAIDevs/status/2127908766104621540
source_label: 原帖
author: OpenAI Developers（@OpenAIDevs）
published: '2026-12-02'
collected: '2026-12-02'
collected_from: X 建模帖助手「今晚的 3D 建模帖整理」2026-12-02 晚间第 7 条
summary: 先让 GPT Image 按最终媒介出概念图，再让 Astra 按这张参考做可编辑 SVG 或三维，而不是一句提示词直接出模型。
use_cases: 从概念做到可编辑 SVG 或三维资产，并用 Blender 做多角度质检。
tags:
- Codex
- Blender
- 提示词
- 工具链
group: x
slug: 2026-12-02-openaidevs-codex-svg-3d-design-plugin
timezone: Asia/Shanghai
---

# Codex 的 SVG & 3D Design 插件：先出概念图再建模

**一句话要点：** 先让 GPT Image 按最终媒介出概念图，再让 Astra 按这张参考做可编辑 SVG 或三维，而不是一句提示词直接出模型。

## 来源信息

- **来源链接：** [原帖](https://x.com/OpenAIDevs/status/2127908766104621540)
- **相关链接：** [From concept art to editable SVGs and 3D scenes](https://learn.chatgpt.com/guides/svg-3d-design)
- **作者：** OpenAI Developers（@OpenAIDevs）
- **演示者：** Craig Dennis（@craigsdennis）
- **发布日期：** 整理未给出确切发布日，YAML published 使用收录日（Asia/Shanghai）
- **收录日期：** 2026-12-02（Asia/Shanghai）
- **收录来自：** X 建模帖助手「今晚的 3D 建模帖整理」2026-12-02 晚间第 7 条
- **适用场景：** 从概念做到可编辑 SVG 或三维资产，并用 Blender 做多角度质检。
- **标签：** `Codex` · `Blender` · `提示词` · `工具链`

## 版权与出处

本文整理自作者的公开内容，仅供学习与参考，**不是本仓库作者的原创作品**。转载、改编或商用请遵守原作者和平台的许可；完整原文以源链接为准。演示者是 Craig Dennis（@craigsdennis）。

## 可复制的提示词或关键步骤

安装按整理原文：在 Codex CLI 里输入 `/plugins`，从市场安装后新开会话即可。ChatGPT 桌面/网页也可用，但 IDE 扩展目前不支持插件。

可复用方法按整理原文：

```text
- 先让 GPT Image 按最终媒介出概念图（图标要说明会缩到多小；网页插画可用彩色木刻这类“有边缘可描成路径”的风格），再让 Astra 按这张参考做可编辑 SVG 或三维，而不是一句提示词直接出模型。
- 官方演示里：一张眼镜猴照片变成带贴图的 3D 模型后，插件会让 Codex 在 Blender 里重新打开、换角度检查；钥匙扣模型还可直接拿去 3D 打印。
- 指南里的例子提示词很短，例如 “A miniature woodland just after the rain”，重点是先出参考再建模。游戏场景也可从一张概念图展开布局和光，再把关键特效拆成阶段图。
```

指南里已经写出的短提示词：

```text
A miniature woodland just after the rain
```

## 备注

- 整理未给出确切发布日。文件名以及 YAML 的 `published`、`collected` 使用收录日 2026-12-02，不把收录日写成原帖发布时间。
- 演示者 Craig Dennis（@craigsdennis）写在正文里，作者仍是 OpenAI Developers（@OpenAIDevs）。
- 整理只写出上面这一句指南提示词。没有打开指南补写更多提示词。
