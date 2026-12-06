---
title: 用 AI Art Engine 复现 GPT Astra 的「看屏幕 + 操作 Blender」效果
source_url: https://zhuanlan.zhihu.com/p/2083641474235815227
source_label: 知乎专栏原文
author: Justin
published: '2026-09-16'
collected: '2026-12-06'
collected_from: 知乎助手「2026-12-06 每日整理」第 2 条
summary: 开源桌面应用 AI Art Engine（Justin-sky/ai-art-engine，6.3.0+）接 Blender，从文生 3D 和三视图走到 humanoid 骨骼，再把走路循环调成接触帧与过渡帧，并渲染 GIF 和 MP4。
use_cases: 在作者的开源桌面应用里，把三视图角色做成带骨骼的 Blender 模型，并把 GLB 的骨骼动画调成可预览的走路循环。贵的几何重建和蒙皮交给 Meshy 或 Tripo。
tags:
- Blender
- Blender MCP
- 角色
- 提示词
- 工作流
group: zhihu
slug: 2026-09-16-justin-ai-art-engine-blender-walk-cycle
timezone: Asia/Shanghai
---

# 用 AI Art Engine 复现 GPT Astra 的「看屏幕 + 操作 Blender」效果

**一句话要点：** 开源桌面应用 AI Art Engine（Justin-sky/ai-art-engine，6.3.0+）接 Blender，从文生 3D 和三视图走到 humanoid 骨骼，再把走路循环调成接触帧与过渡帧，并渲染 GIF 和 MP4。

## 来源信息

- **来源链接：** [知乎专栏原文](https://zhuanlan.zhihu.com/p/2083641474235815227)
- **作者：** Justin
- **发布日期：** 2026-09-16（Asia/Shanghai；整理给出的是编辑日）
- **收录日期：** 2026-12-06（Asia/Shanghai）
- **收录来自：** 知乎助手「2026-12-06 每日整理」第 2 条
- **适用场景：** 在作者的开源桌面应用里，把三视图角色做成带骨骼的 Blender 模型，并把 GLB 的骨骼动画调成可预览的走路循环。贵的几何重建和蒙皮交给 Meshy 或 Tripo。
- **标签：** `Blender` · `Blender MCP` · `角色` · `提示词` · `工作流`

## 版权与出处

本文整理自作者的公开内容，仅供学习与参考，**不是本仓库作者的原创作品**。转载、改编或商用请遵守原作者和平台的许可；完整原文以源链接为准。

## 可复制的提示词或关键步骤

知乎助手 2026-12-06 的每日整理写出了插件选择、端口和下面几句可改写对话。整理未给出 AI Art Engine 的完整安装命令，下面不补写，以仓库 README 为准。三视图只保留整理写出的设定，不扩成完整提示词。

环境：GitHub 上的开源桌面应用（`Justin-sky/ai-art-engine`，6.3.0+）。文章本身是免费全文，不是付费专栏。整套流程要装作者的应用，再加 DeepSeek 等文本模型 key，以及 Meshy/Tripo/Hyper3D 的图生 3D key，本地参考图还需要对象存储。

Blender 插件二选一：社区 `ahujasid/blender-mcp` 的 `addon.py`，或官方 Blender Lab MCP，两者协议不兼容，要在设置里选对；默认 `localhost:9876`。Blender 必须开着且窗口不要最小化，否则截图会失败。建议先 Plan 再 Craft；safe mode 默认只允许 `bpy/bmesh/mathutils`。

可直接改写的对话（引号内按整理逐字抄出）：

```text
文生 3D：一只 Q 版魔幻战士，卡通风格，带骨骼绑定
```

三视图设定（整理写出的设定，不是另编的完整提示词）：16 岁少女剑客，左正中侧右背，日系赛璐璐，纯白背景。

```text
@三视图 把这个角色转成 3D 模型，带骨骼绑定，rig 用 humanoid
```

在 Blender 里把 GLB 的骨骼动画调成走路循环。整理逐字抄出的那一句是：

```text
接触帧、过渡帧各做两个并镜像，做完截张视口图给我看
```

再渲染 GIF 和 MP4 预览。

闭环顺序是 `get_scene_info` → `execute_blender_code` → `get_viewport_screenshot` → 再改 → `export_scene`。

## 备注

- 整理标明这篇是免费全文，不是付费专栏。原文标题是：用 AI Art Engine 复现 GPT Astra 的「看屏幕 + 操作 Blender」效果。
- 整理给出的日期是编辑于 2026-09-16。YAML `published` 和上面的发布日期用这一天。
- 仓库名是整理写明的 `Justin-sky/ai-art-engine`（6.3.0+）。整理未给出完整安装命令，也没有给出仓库 URL，上面不补写，以仓库 README 为准。整套流程要装作者开源桌面应用，并需要文本模型 key、Meshy/Tripo/Hyper3D 图生 3D key，本地参考图还需要对象存储。
- 社区插件是整理写明的 `ahujasid/blender-mcp`。不要写成 arjun988，也不要写成 EL4CTEO。
- 边界：贵的几何重建和蒙皮交给 Meshy/Tripo，本地模型做编排和精修；Blender 关掉则整组工具失败；Luma/Lux3D 不支持 rig。
