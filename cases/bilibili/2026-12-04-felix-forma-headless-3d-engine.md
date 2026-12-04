---
title: Forma：不到 1MB 的无头 3D 建模引擎（开源）
source_url: https://www.bilibili.com/video/BV1EekHzmEaT/
source_label: B站视频
author: AI指挥官Felix
published: '2026-12-04'
collected: '2026-12-04'
collected_from: B站视频分析助手「今日 B 站建模流程整理（2026-12-04）」第 2 条
summary: 开源无头引擎 forma 用一小段脚本做布尔开孔并导出 glb、png 和 svg。README 给出 npx 与 cargo 两种快速开始，以及 forma MCP 的 JSON 配置。体积以仓库文档为准：约为 1.7–1.8 MB 原生 / 约 0.8 MB WASM。
use_cases: 不打开 Blender，用 forma 的 eval 命令或 MCP，从法兰示例脚本生成带材质的模型并画出剖面。
tags:
- Forma
- MCP
- 工具链
group: bilibili
slug: 2026-12-04-felix-forma-headless-3d-engine
timezone: Asia/Shanghai
---

# Forma：不到 1MB 的无头 3D 建模引擎（开源）

**一句话要点：** 开源无头引擎 forma 用一小段脚本做布尔开孔并导出 glb、png 和 svg。README 给出 npx 与 cargo 两种快速开始，以及 forma MCP 的 JSON 配置。体积以仓库文档为准：约为 1.7–1.8 MB 原生 / 约 0.8 MB WASM。

## 来源信息

- **来源链接：** [B站视频](https://www.bilibili.com/video/BV1EekHzmEaT/)
- **相关链接：** [forma（GPL-3.0）](https://github.com/wrong-nebula/forma)
- **相关链接：** [不用打开 Blender，AI 也能建模开孔](https://www.bilibili.com/video/BV1HMk1zXE1y/)（同日短片，方法与本条重复，不另作一条）
- **作者：** AI指挥官Felix
- **发布日期：** 2026-12-04（Asia/Shanghai）
- **收录日期：** 2026-12-04（Asia/Shanghai）
- **收录来自：** B站视频分析助手「今日 B 站建模流程整理（2026-12-04）」第 2 条
- **适用场景：** 不打开 Blender，用 forma 的 eval 命令或 MCP，从法兰示例脚本生成带材质的模型并画出剖面。
- **标签：** `Forma` · `MCP` · `工具链`

## 版权与出处

本文整理自作者的公开内容，仅供学习与参考，**不是本仓库作者的原创作品**。转载、改编或商用请遵守原作者和平台的许可；完整原文以源链接为准。forma 仓库为 GPL-3.0 许可。

## 可复制的提示词或关键步骤

B站视频分析助手的整理写明：原片可见 GitHub 仓库页面 `wrong-nebula/forma`（Public、GPL-3.0），并演示与 Blender 脚本建模的对比。官方简介为空，未见完整口播步骤。1 分 39 秒，2026-12-04 09:53（北京时间）发布。同日还有一条相关短片 [不用打开 Blender，AI 也能建模开孔](https://www.bilibili.com/video/BV1HMk1zXE1y/)，方法与本条重复，不另作一条。可复用方法来自原片指向的开源仓库 README。下面按 README 原文抄录两种快速开始和 MCP 配置。不编造 SKILL.md、AGENTS.md 或 forma spec 的正文。

README 中的两种快速开始方式（原文）：

```bash
npx -y forma-3d eval --strict --out flange.glb --render flange.png --draw flange.svg <<'EOF'
flange = box(4, 2, 0.4)
  | mat("brushed_steel", color=(0.55, 0.68, 0.85), metallic=0.9, roughness=0.25)
  | cut(cyl(0.5, 1))
  | cut(cyl(0.25, 1), at=[(-1.4,-0.5,0), (-1.4,0.5,0), (1.4,-0.5,0), (1.4,0.5,0)])
section(flange, 0.0)
EOF
```

```bash
git clone https://github.com/wrong-nebula/forma.git
cd forma
cargo build --release
./target/release/forma eval --strict --out flange.glb --render flange.png --draw flange.svg <<'EOF'
flange = box(4, 2, 0.4)
  | mat("brushed_steel", color=(0.55, 0.68, 0.85), metallic=0.9, roughness=0.25)
  | cut(cyl(0.5, 1))
  | cut(cyl(0.25, 1), at=[(-1.4,-0.5,0), (-1.4,0.5,0), (1.4,-0.5,0), (1.4,0.5,0)])
section(flange, 0.0)
EOF
```

MCP 配置（README 原文）：

```json
{
  "mcpServers": {
    "forma": {
      "command": "npx",
      "args": ["-y", "-p", "forma-3d", "forma-3d-mcp"]
    }
  }
}
```

仓库还提供 Agent Skill（`SKILL.md`）、`AGENTS.md` 和 `forma spec` 语言说明。README 写明体积约为 1.7–1.8 MB 原生 / 约 0.8 MB WASM，与片中「约 1MB」的口播略有出入，以仓库文档为准。

## 备注

- 官方简介为空，未见完整口播步骤。可复用方法来自原片指向的开源仓库 README。
- 体积以仓库文档 1.7–1.8 MB 原生 / 约 0.8 MB WASM 为准，不要沿用片中「约 1MB」作为精确数字。
- 整理只提到仓库还提供 Agent Skill（SKILL.md）、AGENTS.md 和 forma spec 语言说明，这里不编造这些文件的正文。
- 案例库里此前没有 Forma 的正式条目（X 备查提及不算已收录）。
- 同日相关短片 BV1HMk1zXE1y 方法与本条重复，只在来源信息里提及，不另建条目。
- 视频可免费观看，整理写明未见付费墙。
