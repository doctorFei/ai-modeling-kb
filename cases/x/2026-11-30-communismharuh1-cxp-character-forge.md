---
title: cxp-character-forge：从二次元立绘做到可动 3D 角色
source_url: https://x.com/CommunismHaruh1/status/2127383747851125049
source_label: 原帖
author: HaruhI凉宫（@CommunismHaruh1）
published: '2026-11-30'
collected: '2026-11-30'
collected_from: X 建模帖助手「今晚的 3D 建模帖整理」2026-11-30 第 5 条
summary: 开源 Skill 按立绘、建模、拆件、材质、绑骨、表情、裙发物理到三渲二和 MMD 走角色管线。安装原文是把 GitHub 链接交给 Codex，按 README 装 Skill 和依赖。
use_cases: 二次元或风格化角色资产。头发、衣服等拆件，再加上材质和绑骨的分阶段写法，也可以借鉴到家具、构件和场景道具。本地复现成本不低。
tags:
- 角色
- Blender
- Codex
- 工具链
- 绑骨
group: x
slug: 2026-11-30-communismharuh1-cxp-character-forge
timezone: Asia/Shanghai
---

# cxp-character-forge：从二次元立绘做到可动 3D 角色

**一句话要点：** 开源 Skill 按立绘、建模、拆件、材质、绑骨、表情、裙发物理到三渲二和 MMD 走角色管线。安装原文是把 GitHub 链接交给 Codex，按 README 装 Skill 和依赖。

## 来源信息

- **来源链接：** [原帖](https://x.com/CommunismHaruh1/status/2127383747851125049)
- **相关链接：** [CXP-2024/cxp-character-forge](https://github.com/CXP-2024/cxp-character-forge)
- **相关链接：** [CXP-2024/genshin-blender-render](https://github.com/CXP-2024/genshin-blender-render)
- **作者：** HaruhI凉宫（@CommunismHaruh1）
- **发布日期：** 整理未给出确切发布日；YAML `published` 使用收录日 2026-11-30（Asia/Shanghai）
- **收录日期：** 2026-11-30（Asia/Shanghai）
- **收录来自：** X 建模帖助手「今晚的 3D 建模帖整理」2026-11-30 第 5 条
- **适用场景：** 二次元或风格化角色资产。头发、衣服等拆件，再加上材质和绑骨的分阶段写法，也可以借鉴到家具、构件和场景道具。本地复现成本不低。
- **标签：** `角色` · `Blender` · `Codex` · `工具链` · `绑骨`

## 版权与出处

本文整理自作者的公开内容，仅供学习与参考，**不是本仓库作者的原创作品**。转载、改编或商用请遵守原作者和平台的许可；完整原文以源链接为准。Skill 与配套渲染仓库的许可以各自 GitHub 仓库为准。整理没有抄出许可证全文。

## 可复制的提示词或关键步骤

作者介绍国内开发者的开源 Skill [CXP-2024/cxp-character-forge](https://github.com/CXP-2024/cxp-character-forge)，配套渲染是 [CXP-2024/genshin-blender-render](https://github.com/CXP-2024/genshin-blender-render)。这是按角色管线分阶段走，不是用视频模型直接出一段舞。作者还用 Houdini 做多层裙摆仿真。

流程覆盖：

```text
立绘 → 3D 建模 → 头发/服装/饰品拆分 → 材质贴图 → 绑骨与动作 → 眼嘴和面部表情 → 裙发物理 → 原神风格三渲二 → MMD 舞蹈
```

懒人安装（原文）：

```text
把 GitHub 链接扔给 Codex，让它按 README 安装 Skill 和依赖
```

整理只给出这一句安装说法，没有抄出 README 里的命令。本条不补安装命令，也不补 Houdini 做法。

## 备注

- 整理未给出确切发布日。文件名以及 YAML 的 `published`、`collected` 使用收录日 2026-11-30，不把收录日写成原帖发布时间。
- 完整工作流涉及 Blender、Tripo 和 Houdini，部分服务要额外授权和 API 额度；本地复现成本不低。
- 整理没有给出安装命令、README 步骤或 Houdini 操作。本条不补写。
