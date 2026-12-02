---
title: Claude Fable 5.2 用 Blender Python 做 18 秒飞车镜头
source_url: https://x.com/rewind02/status/2128095336522477593
source_label: 原帖
author: rewind（@rewind02）
published: '2026-12-02'
collected: '2026-12-02'
collected_from: X 建模帖助手「今晚的 3D 建模帖整理」2026-12-02 晚间第 4 条
summary: 全部零件都是 Python 写出来的真几何，不是生成网格。
use_cases: 用代码在 Blender 里做硬表面和街景套件，并在交付前自动查穿模。
tags:
- Blender
- Claude
- 场景
- 工作流
- 验收
group: x
slug: 2026-12-02-rewind02-fable-blender-python-flying-vehicle
timezone: Asia/Shanghai
---

# Claude Fable 5.2 用 Blender Python 做 18 秒飞车镜头

**一句话要点：** 全部零件都是 Python 写出来的真几何，不是生成网格。

## 来源信息

- **来源链接：** [原帖](https://x.com/rewind02/status/2128095336522477593)
- **作者：** rewind（@rewind02）
- **发布日期：** 整理未给出确切发布日，YAML published 使用收录日（Asia/Shanghai）
- **收录日期：** 2026-12-02（Asia/Shanghai）
- **收录来自：** X 建模帖助手「今晚的 3D 建模帖整理」2026-12-02 晚间第 4 条
- **适用场景：** 用代码在 Blender 里做硬表面和街景套件，并在交付前自动查穿模。
- **标签：** `Blender` · `Claude` · `场景` · `工作流` · `验收`

## 版权与出处

本文整理自作者的公开内容，仅供学习与参考，**不是本仓库作者的原创作品**。转载、改编或商用请遵守原作者和平台的许可；完整原文以源链接为准。

## 可复制的提示词或关键步骤

工作流原文要点按整理抄录。整理没有给出测试脚本或 Python 源码，下面不补。

```text
1. 收集 8 张不同角度的载具设计参考。
2. 用 Fable 5.2 按部件在 Blender Python 里建模，不用生成网格。
3. 子代理先读 hard-surface 规范，再给模型 3 档倒角和 4 mm 板缝。
4. 图像模型出 10 张座舱控件设计稿，再由脚本建模。
5. 测试脚本扫舱门和杆件的穿模，并检查没有东西戳破玻璃。
6. 用 Python 街道套件（墙段、消防梯、管道、招牌、线缆）搭景。
7. 做起飞动画并迭代（他改了 4 版）。
8. Houdini 22 做稀疏 pyro 喷口，带 1,400 片纸屑和砂粒。
9. Blender Cycles 分层出图（光、喷口、烟、热扭曲、光斑），云端 GPU 渲染。
10. ffmpeg 混 7 层公有领域音效。
```

他强调的那条规则：write test scripts, not just models。

## 备注

- 整理未给出确切发布日。文件名以及 YAML 的 `published`、`collected` 使用收录日 2026-12-02，不把收录日写成原帖发布时间。
- 这是新帖，status 2128095336522477593。不要与已收录的手绘山谷九步（`cases/x/2026-11-13-rewind-handdrawn-valley-nine-steps.md`，status 2121216070375612527）或雨夜街头（`cases/x/2026-12-01-rewind02-fable-ue5-rainy-street.md`，status 2127733426195247188）合并或覆盖。
- 整理没有给出测试脚本或 Python 源码。本条不编造。
