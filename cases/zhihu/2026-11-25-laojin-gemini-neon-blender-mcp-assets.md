---
title: 用 Gemini Neon 和 Blender MCP 做道具、建筑场景和局部修改
source_url: https://zhuanlan.zhihu.com/p/2108759630587367513
source_label: 知乎专栏原文
author: 老金独立开发
published: '2026-11-25'
collected: '2026-11-30'
collected_from: 知乎助手「2026-11-30 每日整理」
summary: 在 Cursor 或 Antigravity 里用 Gemini Neon 接社区 Blender MCP。按官方方式装好 uv 之后，用三份模板分别做自动贩卖机、扎哈式博物馆场景，以及灯光、材质和环绕相机的局部调整。
use_cases: 用 Blender MCP 按 Collection 做单个道具或建筑场景，或在已有场景上补低角度主光、金属材质和 120 帧环绕相机；每步用 look 多角度自查再导出。
tags:
- Blender
- Blender MCP
- Gemini
- 道具
- 建筑
- 提示词
group: zhihu
slug: 2026-11-25-laojin-gemini-neon-blender-mcp-assets
timezone: Asia/Shanghai
---

# 用 Gemini Neon 和 Blender MCP 做道具、建筑场景和局部修改

**一句话要点：** 在 Cursor 或 Antigravity 里用 Gemini Neon 接社区 Blender MCP。按官方方式装好 uv 之后，用三份模板分别做自动贩卖机、扎哈式博物馆场景，以及灯光、材质和环绕相机的局部调整。

## 来源信息

- **来源链接：** [知乎专栏原文](https://zhuanlan.zhihu.com/p/2108759630587367513)
- **作者：** 老金独立开发
- **发布日期：** 2026-11-25（Asia/Shanghai）
- **收录日期：** 2026-11-30（Asia/Shanghai）
- **收录来自：** 知乎助手「2026-11-30 每日整理」
- **适用场景：** 用 Blender MCP 按 Collection 做单个道具或建筑场景，或在已有场景上补低角度主光、金属材质和 120 帧环绕相机；每步用 look 多角度自查再导出。
- **标签：** `Blender` · `Blender MCP` · `Gemini` · `道具` · `建筑` · `提示词`

## 版权与出处

本文整理自作者的公开内容，仅供学习与参考，**不是本仓库作者的原创作品**。转载、改编或商用请遵守原作者和平台的许可；完整原文以源链接为准。

## 可复制的提示词或关键步骤

知乎助手 2026-11-30 的整理写出了官方 uv 的安装要求、`uvx mcp-for-blender` 的两条命令，以及下面三份可改写模板。整理没有给出 uv 的官方安装命令本身，也没有给出手写 mcp 配置的全文，下面不补这两处。

```text
环境：
在 Cursor 或 Antigravity 里切到 Gemini Neon。
社区：ahujasid/blender-mcp / uvx mcp-for-blender
插件默认 localhost:9876

安装：
用官方方式安装 uv。不要 pip install uv。
然后执行下面之一：
uvx mcp-for-blender setup
或手写 mcp 配置。
再执行：
uvx mcp-for-blender install-addon
Cursor / Antigravity 和 Blender 两边彻底重启。
在 Blender 侧栏 MCP 面板点 Start/Connect。

建模：
按 Collection 分步。
每步用 look 多角度自查，再导出 glb / fbx / usd / blend。

提示词 1，单个道具：
低多边形或写实 PBR 的赛博朋克自动贩卖机。
按外壳 → 橱窗货架 → 霓虹按键 → 材质三点光分步。
最后导出 vending_machine.glb。

提示词 2，建筑 / 场景：
参考扎哈或迪拜未来博物馆。
珠光白外壳 + 深古铜玻璃 + 暖金灯带 + 镜面水景，黄昏蓝调，EEVEE。
保存 .blend 和 1600×900 PNG。

提示词 3，局部调整：
补低角度暖色主光。
降低金属粗糙度并带香槟金。
加 120 帧绕主塔 360° 相机动画。

边界：
- GUI 启动找不到 uvx 时，要写 uvx 的绝对路径。
- 建模阶段不要用 Cycles 并发 look，容易卡死。
- 同时只能连一个客户端。
- 中文界面不要按「Principled BSDF」名字找节点，要用 node.type == "BSDF_PRINCIPLED"。
- Solid 视图看不出材质，需切 Material Preview 或 Rendered。
```

## 备注

- 整理标明这篇是免费全文。原文标题是「用 Gemini Neon + Blender MCP 做 3D 资产」。
- 上面三份是整理里已经写明的模板，可以按物件改写。整理没有另附更长的原文提示词，这里不把它们扩写成另一版。
- uv 只保留「用官方方式安装，不要 `pip install uv`」。官方安装命令没有进入整理，因此不写具体安装脚本。手写 mcp 配置同样只保留这一句，不补配置正文。
- 绝对路径只作为边界记下：GUI 启动找不到 `uvx` 时要写绝对路径。整理没有给出示例路径。
