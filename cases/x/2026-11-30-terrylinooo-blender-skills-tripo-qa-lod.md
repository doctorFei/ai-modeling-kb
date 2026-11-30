---
title: 用 blender-skills 给 Tripo 模型做 3 秒质检和自动 LOD
source_url: https://x.com/terrylinooo/status/2127358081235575118
source_label: 原帖
author: Terry L.（@terrylinooo）
published: '2026-11-30'
collected: '2026-11-30'
collected_from: X 建模帖助手「今晚的 3D 建模帖整理」2026-11-30 第 3 条
summary: 用一套 MIT 许可的 28 个 Blender Skill，对一只 Tripo 怪物做网格质检和自动 LOD：3.3 秒抓到体外看不出的重叠面，先清理再减面。
use_cases: 把 AI 生成网格收成能进游戏的资产。先清理再减面，并按面数和贴图预算出检查报告。
tags:
- Tripo
- Blender
- 游戏资产
- 验收
- 工具链
group: x
slug: 2026-11-30-terrylinooo-blender-skills-tripo-qa-lod
timezone: Asia/Shanghai
---

# 用 blender-skills 给 Tripo 模型做 3 秒质检和自动 LOD

**一句话要点：** 用一套 MIT 许可的 28 个 Blender Skill，对一只 Tripo 怪物做网格质检和自动 LOD：3.3 秒抓到体外看不出的重叠面，先清理再减面。

## 来源信息

- **来源链接：** [原帖](https://x.com/terrylinooo/status/2127358081235575118)
- **相关链接：** [英文长文](https://terryl.in/en/blog/blender-skills-claude-code)
- **相关链接：** [@dawngames2017 的更正](https://x.com/dawngames2017/status/2127379774037230027)
- **作者：** Terry L.（@terrylinooo）
- **发布日期：** 整理未给出确切发布日；YAML `published` 使用收录日 2026-11-30（Asia/Shanghai）
- **收录日期：** 2026-11-30（Asia/Shanghai）
- **收录来自：** X 建模帖助手「今晚的 3D 建模帖整理」2026-11-30 第 3 条
- **适用场景：** 把 AI 生成网格收成能进游戏的资产。先清理再减面，并按面数和贴图预算出检查报告。
- **标签：** `Tripo` · `Blender` · `游戏资产` · `验收` · `工具链`

## 版权与出处

本文整理自作者的公开内容，仅供学习与参考，**不是本仓库作者的原创作品**。转载、改编或商用请遵守原作者和平台的许可；完整原文以源链接为准。整理写明这 28 个 Blender Skill 是免费的 MIT 许可。@dawngames2017 更正：网上传的「Blender 官方 28 个 Skill」不是基金会做的，而是 GitHub 用户 EL4CTEO 的社区项目（MIT）。

## 可复制的提示词或关键步骤

作者用这套 Skill（给 Claude Code、Codex 等）检查一只 Tripo 生成的游戏怪物。完整复盘在上面的英文长文。整理没有贴出贴图缩小那条 Blender 命令，下面只保留已经写明的数字、顺序和坑，不补那条命令。

质检（3.3 秒）：

```text
4 对重叠面、6,349 个重复顶点、10 对面藏在体内。从外面看不出来。
```

对照手机游戏预算：

```text
20,459 三角（上限 3,000）；8192² 贴图（上限 1024），未压缩约 341 MB 显存。
```

LOD 脚本先清理网格、去掉 6,942 个冗余顶点，再建三档细节，再减面。结果：

```text
三角 20,459 → 2,998
重复顶点 6,349 → 0
贴图显存 341.3 MB → 5.3 MB
Web GLB 1.8 MB → 242 KB
```

顺序和限度：

```text
直接对生模型减面会多出 30 个「浮动碎片」错误（他这只模型有 735 个不连通岛）。要先清理再减面。
贴图缩小工具包不会做，需自己用一条 Blender 命令处理。
通过质检也不等于完美：接缝处有淡斑，近看翼缘更硬。
不需要 Blender MCP：AI 在后台无窗口启动 Blender。要求 Blender 5.2 LTS 或更新。
作者只测了检查、优化和导出，绑骨/毛发/天气技能他没担保。
```

## 备注

- 整理未给出确切发布日。文件名以及 YAML 的 `published`、`collected` 使用收录日 2026-11-30，不把收录日写成原帖发布时间。
- 这是另一条帖（status 2127358081235575118）。它不是已收录的 52 个 Boss 绑骨与动画质检（status 2126995564567113945），也不是 tanp9jo 那篇 28 个 Skill 的安装公告。
- @dawngames2017 在[另一条](https://x.com/dawngames2017/status/2127379774037230027)里更正：这不是 Blender 基金会的官方 Skill，而是 GitHub 用户 EL4CTEO 的社区项目（MIT）。它降低的是上手门槛，不是「一句话出货」，生成后仍要验法线、材质和导出。这条更正写在本篇，不另立案例。
- 整理没有给出贴图缩小的 Blender 命令。本条不补写。
