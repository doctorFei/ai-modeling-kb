---
title: 用 Codex 和社区版 Blender MCP 分三轮建一座 3D 城堡
source_url: https://zhuanlan.zhihu.com/p/2061810201972454882
source_label: 知乎专栏原文
author: 石臻说AI
published: '2026-07-18'
collected: '2026-11-29'
collected_from: 知乎助手「2026-11-29 每日整理」
summary: Codex 用 uvx blender-mcp 的绝对路径连上社区版 Blender MCP，先做只读检查，再分三轮搭城堡、补内院，并用两台相机按当前可用的 Eevee 出图。
use_cases: 用 Codex 分轮搭建规则几何建筑：先轮廓和保存，再补材质与物件，最后按当前 Blender 版本可用的 Eevee 出图；修改时只对照参考图改局部。
tags:
- Blender
- Blender MCP
- Codex
- 建筑
- 提示词
- 验收
group: zhihu
slug: 2026-11-29-shizhen-codex-blender-mcp-castle
timezone: Asia/Shanghai
---

# 用 Codex 和社区版 Blender MCP 分三轮建一座 3D 城堡

**一句话要点：** Codex 用 uvx blender-mcp 的绝对路径连上社区版 Blender MCP，先做只读检查，再分三轮搭城堡、补内院，并用两台相机按当前可用的 Eevee 出图。

## 来源信息

- **来源链接：** [知乎专栏原文](https://zhuanlan.zhihu.com/p/2061810201972454882)
- **作者：** 石臻说AI
- **发布日期：** 2026-07-18（Asia/Shanghai）
- **收录日期：** 2026-11-29（Asia/Shanghai）
- **收录来自：** 知乎助手「2026-11-29 每日整理」
- **适用场景：** 用 Codex 分轮搭建规则几何建筑：先轮廓和保存，再补材质与物件，最后按当前 Blender 版本可用的 Eevee 出图；修改时只对照参考图改局部。
- **标签：** `Blender` · `Blender MCP` · `Codex` · `建筑` · `提示词` · `验收`

## 版权与出处

本文整理自作者的公开内容，仅供学习与参考，**不是本仓库作者的原创作品**。转载、改编或商用请遵守原作者和平台的许可；完整原文以源链接为准。

## 可复制的提示词或关键步骤

知乎助手 2026-11-29 的整理给出了分轮流程和只读测试原句。下面只保留这些内容，不把它们扩成另一条总提示词。

```text
连接：
Codex 侧使用 uvx blender-mcp 的绝对路径，避免 uvx not found。
社区版 Blender MCP。
第一次测试用空白文件，并保存副本。

只读测试（先发这一句）：
读取当前场景里有哪些对象，不要修改。

分三轮，不要一次塞完全部要求。

第一轮：
只做方形布局、六座塔、锥顶、城门吊桥和护城河。
保存为 castle_demo.blend。
截图对照参考图后先修正轮廓。
先别做内院和最终渲染。

第二轮：
不要清空。
补材质、窗光、旗帜、水面和内院物件。
修悬空、穿插、比例。

第三轮：
用当前版本可用的 Eevee，1280×720。
分别设置 Exterior_Camera（三分之四俯视）和 Courtyard_Camera（接近人眼高度），再渲染。

修改规则：
只对照参考图局部改，不要整座推倒。
Blender 5.1.2 有 Eevee / AO / 合成器 API 差异。先让 Codex 查当前版本属性，做不了的先跳过。

满意之后（作者建议，不是前三轮里的一步）：
再做 120 帧展示动画。先打关键帧，确认第 1、60、120 帧正常，再完整渲染。

边界：
规则几何和基础材质快。
人物面部、复杂拓扑、绑定和生产级资产仍需会 Blender 的人检查。
```

## 备注

- 整理标明这篇是免费全文。原文标题是「不会Blender？我让Codex建了一座3D城堡」。
- 整理没有另附 Eevee、AO 或合成器的属性名和代码。上面只保留「先查当前版本属性，做不了的先跳过」。
