---
title: 用 DeepSeek 写 Blender「边线折痕」插件
source_url: https://www.bilibili.com/video/BV1oxk4ztE7g/
source_label: B站视频
author: Happy佬
published: '2026-12-04'
collected: '2026-12-05'
collected_from: B站视频分析助手「今日 B 站建模流程整理（2026-12-05）」第 2 条
summary: 用一条完整提示词让 DeepSeek 写 Blender 插件，把选中边线折痕设为 0.3、0.5、0.8、0，或清除该物体全部折痕。较新版本会因折痕 API 变化报错。修复后的完整源码在手机截图里被裁切，这里不补写。
use_cases: 让 DeepSeek 生成边线折痕快捷按钮插件，并按 3.x 的 bm.edges.layers.crease 与 4.0 起的 crease_edge 区分 API。
tags:
- Blender
- DeepSeek
- 提示词
group: bilibili
slug: 2026-12-04-happylao-deepseek-blender-crease-addon
timezone: Asia/Shanghai
---

# 用 DeepSeek 写 Blender「边线折痕」插件

**一句话要点：** 用一条完整提示词让 DeepSeek 写 Blender 插件，把选中边线折痕设为 0.3、0.5、0.8、0，或清除该物体全部折痕。较新版本会因折痕 API 变化报错。修复后的完整源码在手机截图里被裁切，这里不补写。

## 来源信息

- **来源链接：** [B站视频](https://www.bilibili.com/video/BV1oxk4ztE7g/)
- **作者：** Happy佬
- **发布日期：** 2026-12-04（Asia/Shanghai）
- **收录日期：** 2026-12-05（Asia/Shanghai）
- **收录来自：** B站视频分析助手「今日 B 站建模流程整理（2026-12-05）」第 2 条
- **适用场景：** 让 DeepSeek 生成边线折痕快捷按钮插件，并按 3.x 的 bm.edges.layers.crease 与 4.0 起的 crease_edge 区分 API。
- **标签：** `Blender` · `DeepSeek` · `提示词`

## 版权与出处

本文整理自作者的公开内容，仅供学习与参考，**不是本仓库作者的原创作品**。转载、改编或商用请遵守原作者和平台的许可；完整原文以源链接为准。

## 可复制的提示词或关键步骤

B站视频分析助手的整理写明：视频标题为「如何使用ai制作blender插件」。5 分 19 秒，2026-12-04 22:46（北京时间）发布。已下 720P 原片。简介为空。可复用方法来自片中 DeepSeek 对话框四格对照，以及随后在 Blender 里启用插件、保存 `.py` 的画面。未见官方字幕。代码在手机截图里，部分被裁切，本次没有完整抄下修复后的全部源码。下面只抄能看清的提示词和步骤，不补写「修改后的完整代码」。

作者先在 Blender 里用手调折痕，再把需求发给 DeepSeek（画面有「深度思考」「智能搜索」）。

首条提示词原文：

```text
请帮我写一个 blender 插件代码，插件的功能是将物体边线数据中的折痕变成五个按钮。第一个是选中边线折痕变为 0.3，第二个是选中边线折痕变成 0.5，第三个是选中边线折痕变成 0.8，第四个是选中边线折痕变为 0，第五个是清除该物体所有折痕。
```

首版在较新的 Blender 上报错，画面可见错误片段 `ccessEdge' object has`。作者追问「这是什么意思」。DeepSeek 的说明是原文大意，不是逐字原文：Blender 4.0 及更新版本已移除旧折痕 API，`bm.edges.layers.crease` 是 3.x 写法，程序找不到 `crease` 属性就会报错；从 4.0 起，边线折痕（Edge Crease）改为通用浮点属性 `crease_edge`。随后给出「修改后的完整代码」，称会按版本选择 API，兼容 3.x 与 4.0 及以上。这段源码没有完整抄下，这里不补写。

作者把脚本存到 `E:\blenderchajian\自制插件\`（画面先后出现 `边线折痕.py`、`1111.py`），再在偏好设置里启用。成品面板名称是「折痕与顶点对齐快捷设置」，除 0.3 / 0.5 / 0.8 / 0.0 和「清除该物体所有折痕」外，还多了滑动折痕和按 X/Y/Z 顶点对齐。这是模型额外加的，不在首条提示词里，不要写成首条提示词的结果。

## 备注

- 修复后的完整插件源码在手机截图里部分被裁切，没有编造或补写。
- 成品面板多出的滑动折痕和按 X/Y/Z 顶点对齐是模型额外加的，不在首条提示词里。
- DeepSeek 关于折痕 API 的说明按整理中的「原文大意」转述，没有加引号扩写。
- 视频可免费观看，整理写明未见付费墙。
