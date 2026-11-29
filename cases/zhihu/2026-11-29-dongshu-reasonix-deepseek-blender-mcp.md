---
title: Reasonix CLI + DeepSeek V4.1 flash 接入官方 Blender MCP 做低多边形地下城
source_url: https://zhuanlan.zhihu.com/p/2081727125493760218
source_label: 知乎专栏原文
author: 东术西算沙里万
published: '2026-09-11'
collected: '2026-11-29'
collected_from: 知乎助手「2026-11-29 每日整理」
summary: 用 Blender 5.1 及以上的官方 MCP 和官方桥做三层体检，确认能读到对象后，再按一条低多边形地下城提示词分步建龙和黄金。
use_cases: 给 Claude Code、Cursor 或 Codex 接官方 Blender MCP 时，先确认扩展、端口和工具列表，再用「先说清风格、低分辨率预览、具体修改意见、分步汇报对象数量」做可控场景。
tags:
- Blender
- Blender MCP
- DeepSeek
- 场景
- 提示词
group: zhihu
slug: 2026-11-29-dongshu-reasonix-deepseek-blender-mcp
timezone: Asia/Shanghai
---

# Reasonix CLI + DeepSeek V4.1 flash 接入官方 Blender MCP 做低多边形地下城

**一句话要点：** 用 Blender 5.1 及以上的官方 MCP 和官方桥做三层体检，确认能读到对象后，再按一条低多边形地下城提示词分步建龙和黄金。

## 来源信息

- **来源链接：** [知乎专栏原文](https://zhuanlan.zhihu.com/p/2081727125493760218)
- **作者：** 东术西算沙里万
- **发布日期：** 2026-09-11（Asia/Shanghai）
- **收录日期：** 2026-11-29（Asia/Shanghai）
- **收录来自：** 知乎助手「2026-11-29 每日整理」
- **适用场景：** 给 Claude Code、Cursor 或 Codex 接官方 Blender MCP 时，先确认扩展、端口和工具列表，再用「先说清风格、低分辨率预览、具体修改意见、分步汇报对象数量」做可控场景。
- **标签：** `Blender` · `Blender MCP` · `DeepSeek` · `场景` · `提示词`

## 版权与出处

本文整理自作者的公开内容，仅供学习与参考，**不是本仓库作者的原创作品**。转载、改编或商用请遵守原作者和平台的许可；完整原文以源链接为准。

## 可复制的提示词或关键步骤

知乎助手 2026-11-29 的整理写出了体检顺序和下面几句可直接使用的原句。安装配置和 bpy 避坑代码没有被抄进整理，下面不补写。

```text
接入：
Blender 5.1+ 官方 MCP 扩展（127.0.0.1:9876），加官方桥。
整理写明同样适用于 Claude Code、Cursor、Codex。

三层体检，通过后再建模：
1. 扩展 running。
2. 9876 在听。
3. 客户端能列出工具。
再只读问：「现在 Blender 里有哪些对象」。确认通了才建模。

实操提示词：
创建一个低多边形的地下城场景，有一条龙守卫着一罐黄金。

更可控的拆法：
- 地下城 = 石地板 + 四面墙 + 石柱 + 火把
- 龙 = 身体 / 头 / 双翼 / 尾巴 / 四肢
- 黄金 = 陶罐 + 散落金币
收尾：「保存成 .blend，再导出一张 PNG」。

可当模板的做法：
- 一次先说清风格。
- 先渲低分辨率预览。
- 意见要具体，例如：「龙头太方了，加长吻部」。
- 房间 / 龙 / 黄金 / 灯光分步做，并汇报对象数量。

边界：
- 第一版会很丑，龙要改到第三轮。
- 写实人脸做不了。
- 动画不如静态稳。
```

## 备注

- 整理标明这篇是免费全文。原文标题是「Reasonix Cli + DeepSeek V4.1 flash接入 Blender MCP 实操建模」。
- 整理写明文中有 uv 安装、config.toml、开启 Online Access，以及 Blender 5.2 下 World/Material 节点树为空、Eevee 引擎标识变更的 bpy 避坑代码。这些原文没有进入整理，这里不补写。
