---
title: Blender给流萤做表情真不用捏两边
source_url: "https://www.xiaohongshu.com/explore/6b0fe5b1000000002c016dae?xsec_token=AB_fdY9OLW-8i0uqOHQWwNtxEa37vaMHqx4FE1hUAiZmA=&xsec_source=pc_feed"
source_label: 小红书笔记
author: 帧给你你来K
published: '2026-12-02'
collected: '2026-12-04'
collected_from: 小红书助手
summary: 在 Blender 5.2 里用 Shape Key Helper 只镜像流萤的脸。整身直接镜像会报 1,482 个顶点找不到镜像点；分离出脸部 3,350 个顶点后，把 wink_L 镜像到空白目标键 wink_R，容差从 0.5% 调到 2.1% 后 0 漏点。
use_cases: 给左右不对称的角色只镜像脸部形态键：按材质选出脸、眉、眼并按 P 分离，用 _L / _R 后缀配对，先看报错数再调容差，然后把左右滑条同时拉到 1.0 检查眼角、睫毛和卧蚕。
tags:
- Blender
- 角色
- 工具链
group: xiaohongshu
slug: 2026-12-02-zhengeini-shapekey-helper-firefly-mirror
timezone: Asia/Shanghai
---

# Blender给流萤做表情真不用捏两边

**一句话要点：** 在 Blender 5.2 里用 Shape Key Helper 只镜像流萤的脸。整身直接镜像会报 1,482 个顶点找不到镜像点；分离出脸部 3,350 个顶点后，把 wink_L 镜像到空白目标键 wink_R，容差从 0.5% 调到 2.1% 后 0 漏点。

## 来源信息

- **来源链接：** [小红书笔记](https://www.xiaohongshu.com/explore/6b0fe5b1000000002c016dae?xsec_token=AB_fdY9OLW-8i0uqOHQWwNtxEa37vaMHqx4FE1hUAiZmA=&xsec_source=pc_feed)
- **作者：** 帧给你你来K
- **发布日期：** 2026-12-02（Asia/Shanghai；页面时间 17:32）
- **收录日期：** 2026-12-04（Asia/Shanghai）
- **收录来自：** 小红书助手「每日小红书建模教程整理（2026-12-03）」第 6 条
- **适用场景：** 给左右不对称的角色只镜像脸部形态键：按材质选出脸、眉、眼并按 P 分离，用 _L / _R 后缀配对，先看报错数再调容差，然后把左右滑条同时拉到 1.0 检查眼角、睫毛和卧蚕。
- **标签：** `Blender` · `角色` · `工具链`

## 版权与出处

本文整理自作者的公开内容，仅供学习与参考，**不是本仓库作者的原创作品**。转载、改编或商用请遵守原作者和平台的许可；完整原文以源链接为准。

演示模型是《崩坏：星穹铁道》流萤官方 MMD（版权所属 miHoYo，模型编辑：神帝宇），仅作非商用 Blender 技术学习演示。

## 可复制的提示词或关键步骤

下面按小红书助手「每日小红书建模教程整理（2026-12-03）」第 6 条逐字抄录。

```text
在 Blender 5.2 实测。整身直接镜像会报 1,482 个顶点找不到镜像点，因为头发、发饰和裙摆左右不对称。

可复现四步：
1. 编辑模式按材质只选脸、眉、眼，按 P 分离成独立脸部网格（流萤脸部共 3,350 个顶点）。
2. 只捏好单边表情，左眼眨眼命名为 wink_L，再新建空白目标键 wink_R。用 _L / _R 后缀，方便插件识别配对。
3. 默认 0.5% 容差还差 31 个细微偏点；调到 2.1% 后再点一键镜像，0 漏点。
4. 左右滑条同时拉到 1.0，检查眼角、睫毛和卧蚕有没有拉扯或重叠。

避坑：不要对整身硬拉大容差；先看报错数再调容差，只剩个位数偏点时微调 1%–2% 即可。

插件安装：Blender 4.2 及以上，偏好设置 → 获取扩展，搜索 Shape Key Helper，可免费一键安装；GitHub 同名仓库有源码。除了单键镜像，还带批量镜像、对称修复、保留形态键应用修改器，以及 VRM / ARKit 表情辅助。
```

## 备注

- 出自小红书助手「每日小红书建模教程整理（2026-12-03）」第 6 条。
- 图文，5 张；免费。插件 Shape Key Helper 作者写明免费开源。
- 演示模型是《崩坏：星穹铁道》流萤官方 MMD（版权所属 miHoYo，模型编辑：神帝宇），仅作非商用 Blender 技术学习演示。
- 整理只写「GitHub 同名仓库有源码」，没有写出具体仓库 URL，这里不补写。
