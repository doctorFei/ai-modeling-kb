---
title: 别让 Claude Code 在 Three.js 游戏里「假装修好了」：四项验收
source_url: https://x.com/bonsaixbt/status/2126442906215153968
source_label: 原帖
author: Bonsai（@bonsaixbt）
published: '2026-11-28'
collected: '2026-11-28'
collected_from: X 建模帖助手「可复用 3D 建模帖整理｜2026-11-28」第 8 条
summary: Playwright 读到的页面树里，Three.js 游戏往往只是一个 canvas。作者要求每次改动必须同时通过截图、数字、控制台和真正走路这
  4 项检查。
use_cases: 用 Codex / Claude 写 Three.js 或浏览器 3D 游戏时的自动验收；可把这 4 条写进 Agent 的完成条件。
tags:
- Three.js
- 验收
- Claude Code
- Codex
- Playwright
group: x
slug: 2026-11-28-threejs-agent-four-qa-checks
timezone: Asia/Shanghai
---

# 别让 Claude Code 在 Three.js 游戏里「假装修好了」：四项验收

**一句话要点：** Playwright 读到的页面树里，Three.js 游戏往往只是一个 canvas。作者要求每次改动必须同时通过截图、数字、控制台和真正走路这 4 项检查。

## 来源信息

- **来源链接：** [原帖](https://x.com/bonsaixbt/status/2126442906215153968)
- **作者：** Bonsai（@bonsaixbt）
- **发布日期：** 2026-11-28（Asia/Shanghai）
- **收录日期：** 2026-11-28（Asia/Shanghai）
- **收录来自：** X 建模帖助手「可复用 3D 建模帖整理｜2026-11-28」第 8 条
- **适用场景：** 用 Codex / Claude 写 Three.js 或浏览器 3D 游戏时的自动验收；可把这 4 条写进 Agent 的完成条件。
- **标签：** `Three.js` · `验收` · `Claude Code` · `Codex` · `Playwright`

## 版权与出处

本文整理自作者的公开内容，仅供学习与参考，**不是本仓库作者的原创作品**。转载、改编或商用请遵守原作者和平台的许可；完整原文以源链接为准。

## 可复制的提示词或关键步骤

作者的问题：用 Playwright MCP 检查页面时，Three.js 游戏在页面树里往往只是一个 `canvas`，模型可能把「角色出生在地下」也标成已修复。

改完必须同时做这 4 件事（按原文）：

1. **look：** 每次改动后 `browser_take_screenshot`，看真实像素，不要只看页面树。
2. **read：** 把英雄位置、当前动画、帧率放进 `window.__game`，用 `browser_evaluate` 读数字。
3. **check：** 看 `browser_console_messages`，模型文件损坏往往先出现在控制台。
4. **move：** `press_key` 只是点一下按键，要另加 `walk()` 才能测走路。

规则：截图、数字、控制台三者一致，才能进入下一处修改。

## 备注

- 作者写道 CLAUDE.md 和提示词在回复里，但 X 建模帖助手在公开线程中没有找到这份回复，因此本库目前只能收录上面 4 条验收标准，不编造缺失的 CLAUDE.md。
