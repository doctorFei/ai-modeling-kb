---
title: 2014 iMac 再就业：AI + Blender 真跑通了
source_url: https://www.xiaohongshu.com/explore/6b0af13a0000000018024fff?xsec_token=ABSLBkHshUfu_nfzkOW6HYYHkmBO5IWXJCyoJ-9Rz0rPM=
source_label: 小红书笔记
author: AI的朋友
published: '2026-11-28'
collected: '2026-11-30'
collected_from: 小红书助手
summary: 2014 款 27 寸 5K iMac 在 Big Sur 上 Codex 显示 0 tools；用 OCLP 非官方升到 macOS 15 后，ChatGPT / Codex 经 MCP 连上 Blender，可以用自然语言改模型。
use_cases: 在旧款 Intel iMac 上把 ChatGPT 或 Codex 接到 Blender：先完整备份，再用 OCLP 做非官方系统升级，安装 Blender 4.2.23 LTS 和 MCP，并用一句建球提示词做连通测试。
tags:
- Blender
- Blender MCP
- Codex
- 工具链
group: xiaohongshu
slug: 2026-11-28-ai-friend-2014-imac-blender-mcp
timezone: Asia/Shanghai
---

# 2014 iMac 再就业：AI + Blender 真跑通了

**一句话要点：** 2014 款 27 寸 5K iMac 在 Big Sur 上 Codex 显示 0 tools；用 OCLP 非官方升到 macOS 15 后，ChatGPT / Codex 经 MCP 连上 Blender，可以用自然语言改模型。

## 来源信息

- **来源链接：** [小红书笔记](https://www.xiaohongshu.com/explore/6b0af13a0000000018024fff?xsec_token=ABSLBkHshUfu_nfzkOW6HYYHkmBO5IWXJCyoJ-9Rz0rPM=)
- **作者：** AI的朋友
- **发布日期：** 2026-11-28（Asia/Shanghai）
- **收录日期：** 2026-11-30（Asia/Shanghai）
- **收录来自：** 小红书助手
- **适用场景：** 在旧款 Intel iMac 上把 ChatGPT 或 Codex 接到 Blender：先完整备份，再用 OCLP 做非官方系统升级，安装 Blender 4.2.23 LTS 和 MCP，并用一句建球提示词做连通测试。
- **标签：** `Blender` · `Blender MCP` · `Codex` · `工具链`

## 版权与出处

本文整理自作者的公开内容，仅供学习与参考，**不是本仓库作者的原创作品**。转载、改编或商用请遵守原作者和平台的许可；完整原文以源链接为准。

## 可复制的提示词或关键步骤

小红书助手 2026-11-29 的整理对正文的转述是：2014 款 27 寸 5K iMac 在官方最高系统 Big Sur 上，Blender 能开、MCP 也能连，但 Codex 显示 0 tools；用 OCLP 非官方升级到 macOS 15 后，链路变成 ChatGPT / Codex → MCP → Blender，可以用自然语言改模型。作者也写了局限：显卡是 Radeon R9 M295X 4GB，不适合大型 Cycles 渲染和特别复杂的场景，系统更新要更谨慎。

图片里的完整步骤与参数，按整理抄录如下。

```text
机器：iMac Retina 5K 27-inch Late 2014，Intel Core i7 4.0 GHz，Radeon R9 M295X 4GB，32 GB RAM。

升级前（macOS Big Sur 11.7.11）：Blender 4.2.23 LTS 可用；Blender MCP 服务器（:9876）正常；Codex MCP 已注册（enabled）；但 Codex 中显示 0 tools。

升级后（macOS 15，通过 OCLP）：ChatGPT（macOS 应用）可用；Codex CLI 可用（可连接 MCP）；Blender MCP 正常连接；AI 已可在 Blender 中创建、修改模型（实测通过）。

工作流程：ChatGPT / Codex（AI 客户端）→ MCP（标准协议）→ mcp-for-blender（MCP 服务器）→ localhost:9876 → Blender Add-on（MCP for Blender）→ Blender。

安装步骤：
1. 备份数据：用 Time Machine 或外置硬盘完整备份系统。
2. 使用 OCLP 升级到 macOS 15：下载 OpenCore Legacy Patcher，按向导将系统升级到 macOS 15（非官方升级）。
3. 安装 ChatGPT / Codex：安装 macOS 版 ChatGPT 应用。安装 Codex CLI（如：npm或官方安装器）。
4. 安装 Blender + MCP：安装 Blender 4.2.23 LTS (Intel 版)。使用 uvx 安装并安装 Add-on：uvx mcp-for-blender install-addon。
5. 启动 MCP 服务器：在 Blender 中启用 "MCP for Blender" 插件。在 3D 视图侧栏点击 "Start MCP Server"，确认 "Connected on port 9876"。
6. 测试连接与建模，例如："在 Blender 中创建一个 UV 球体命名为 TestSphere。"
```

整理里写出的测试提示词：

```text
在 Blender 中创建一个 UV 球体命名为 TestSphere。
```

## 备注

- 这不是官方系统升级。OCLP 有更新与图形兼容风险，建议先备份，并只在有需要时升级。
- 显卡是 Radeon R9 M295X 4GB，不适合大型 Cycles 渲染和特别复杂的场景，系统更新要更谨慎。
- 本机 4.2.23 稳定，4.5 可能不稳定。这是软延寿，不是性能升级。
- 整理只保留了 `uvx mcp-for-blender install-addon`，以及「安装 Codex CLI（如：npm或官方安装器）」。官方 uv 安装脚本和具体 npm 命令没有出现在整理里，这里不补写。
