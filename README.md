# AI 建模案例库

这是王鹏飞的 AI 建模提示词与流程案例库。它把已经在 X、知乎、小红书、B站等处整理过的 3D / AI 建模案例写成统一的 Markdown，并配一个方便阅读的预览页。公开目录只列出同时有可复用提示词和真实效果图的条目。

案例都注明原作者和出处，**不是本库作者的原创作品**。完整原文以源链接为准。

## 怎么浏览

- **推荐：** 用浏览器打开 [`preview/index.html`](preview/index.html)。公开目录每张卡片上方是原帖效果图，下面是标题和一句话简介。点进去可以看图，有视频的可以在页面里播放短预览，并复制提示词。
- 也可以直接阅读本目录里的 Markdown。每篇都包含：标题、来源链接、作者、日期、一句话要点、可复制的提示词或关键步骤、适用场景和标签。
- 案例库已经在这个 GitHub 仓库：[doctorFei/ai-modeling-kb](https://github.com/doctorFei/ai-modeling-kb)。本地阅读：用浏览器打开 [`preview/index.html`](preview/index.html)（可以直接双击该文件）。
- 在线预览：<https://doctorfei.github.io/ai-modeling-kb/>（打开后就是 `preview/index.html`）。要等仓库 [Settings → Pages](https://github.com/doctorFei/ai-modeling-kb/settings/pages) 里把 Source 设为 **GitHub Actions**，并且 `.github/workflows/pages.yml` 在 `main` 上成功跑完，这个地址才会打开。
- 图解指南单独放在 [`guides/`](guides/)，不计入下面的案例条数。打开预览页后，顶栏「指南」进入这些阅读页。

## 收录标准

仓库仍保存已经整理的案例页。预览页上的公开目录更严：必须同时满足下面两条，才会出现在目录卡片里。

1. **有可复用提示词。** 在「可复制的提示词或关键步骤」一节里，有围栏代码块或连续引用块抄下的提示词或步骤原文。安装命令，以及页面标明「没有完整提示词 / 只保留要点」的摘要块，不算。只在摘要里写「有提示词」也不算。
2. **有真实效果图。** YAML 的 `cover` 指向仓库里真实的封面图，目录卡片会显示这张图。占位符、缺图标记和打不开的路径不算。

不收进公开目录：纯效果展示、空泛推荐、没有可复制提示词正文，或没有真实封面的案例。提示词若没有在整理记录或原文中出现，本库不会编造，也不会为了上目录去补封面。

## 图解指南

这些是带配图的独立阅读页，不是案例 YAML，**不计入**案例条数。

- [UE5 真实感光照：PBL 工作流图解指南](guides/ue5-pbl-workflow/README.md)  
  预览阅读页：[`preview/guides/ue5-pbl-workflow/index.html`](preview/guides/ue5-pbl-workflow/index.html)。在线：<https://doctorfei.github.io/ai-modeling-kb/guides/ue5-pbl-workflow/>  
  本指南根据 Arthur Tasquin 的官方 YouTube 两集教程整理，说明什么是 Physically Based Lighting（PBL，基于物理的照明），以及如何在 Unreal Engine 5 里把它落到项目中。

## 公开目录（11 条）

公开目录当前共 11 条：X 11 条，知乎 0 条，小红书 0 条，B站 0 条。另有 98 条已从公开目录撤下，案例页、素材和 Markdown 都还在仓库里。清单见 [`preview/removed-cases.json`](preview/removed-cases.json)。

恢复一条撤下的案例：补上可复用提示词正文，或补上真实封面并写入该案例的 `cover` 字段，然后重新运行 `scripts/build_preview.py`。公开与否由这两项重新计算，不需要单独改隐藏开关。

收录日期以 Asia/Shanghai 为准。下面每条都带标题、来源、日期和一句话要点。


### X（原 Twitter）（11）

- [三视图 + Tripo + Claude Code + Blender：可导出游戏角色的免费管线](cases/x/2026-11-28-tripo-claude-blender-character-pipeline.md)  
  来源：Kensei（@0xKense1） · [原帖](https://x.com/0xKense1/status/2126452050410037699) · 2026-11-28（Asia/Shanghai）  
  把角色三视图做成带贴图、骨骼、Mixamo 动作并导出 FBX 的 6 步流程，Claude 在后台用 Python 驱动 Blender。
- [用一张侧视参考图，让 Blender MCP 从零建 AAA 游戏道具（完整提示词）](cases/x/2026-11-28-blender-mcp-sideview-desert-eagle-prop.md)  
  来源：Max（@maxt3chno） · [对比实验原帖](https://x.com/maxt3chno/status/2126445523355787328) · 2026-11-28（Asia/Shanghai）  
  同一张侧视参考、同一条提示词，比较 Fable 5.2、Astra 6.2、Gemini 4 Carbon 从零做 Desert Eagle 风格道具；完整提示词写在回复里。
- [北欧战王座：Blender MCP 从零自建的完整提示词](cases/x/2026-11-23-maxt3chno-norse-war-throne-prompt.md)  
  来源：Max（@maxt3chno） · [作者回复（提示词原文）](https://x.com/maxt3chno/status/2124625701697368556) · 2026-11-23（Asia/Shanghai）  
  一条可直接粘贴的英文提示词：空场景起步、只走 Blender MCP、禁止外部资产和参考图，做约 2.2–2.8 米高的黑暗奇幻王座，并用面数与多角度渲染验收。
- [越野车 Three.js 程序化建模提示词](cases/x/2026-11-22-cfenghub-offroad-threejs-prompt.md)  
  来源：CF长风（@cfenghub） · [作者自回（提示词原文）](https://x.com/cfenghub/status/2124303853336121819) · 2026-11-22（Asia/Shanghai）  
  一条较长的 Three.js 程序化建模提示词，用于在代码里生成越野车。
- [用 Fable 把平面图变成可漫游 3D 看房：代理人设提示词](cases/x/2026-11-18-muratgpt-floorplan-to-3d-tour-prompt.md)  
  来源：yatay zeka（@MuratGPT） · [原帖](https://x.com/MuratGPT/status/2122738893279666510) · 2026-11-18（Asia/Shanghai）  
  一份把平面图转成可漫游 3D 看房流程的代理人设提示词，重点在角色分工而不是单条建模指令。
- [Fable + Blender MCP 做旧车站 15 秒漫游：作者步骤①–⑤](cases/x/2026-11-15-hayashimon-old-station-steps.md)  
  来源：ハヤシモン｜AI × 個人開発（@hayashimon1） · [原帖](https://x.com/hayashimon1/status/2121943011525624151) · 2026-11-15（Asia/Shanghai）  
  把旧车站拆成可单独重跑的程序来搭建，作者在原串里写了材料和参考、搭建到质感等步骤。
- [Blender 道具导出到 Three.js：海边码头八步](cases/x/2026-11-14-sorenxet-seaside-pier-eight-steps.md)  
  来源：sorenxet（@sorenxet） · [原帖](https://x.com/sorenxet/status/2121370624362786932) · 2026-11-14（Asia/Shanghai）  
  从 Blender 道具做到导出进 Three.js 的八步，并带一句可复制的 Three.js 指令。
- [把手绘动画电影风格山谷做成可步行的 3D 世界：九步](cases/x/2026-11-13-rewind-handdrawn-valley-nine-steps.md)  
  来源：rewind（@rewind02） · [原帖](https://x.com/rewind02/status/2121216070375612527) · 2026-11-13（Asia/Shanghai）  
  把二维手绘山谷做成可步行 3D 世界的九步流程。
- [Claude + Blender MCP 做影棚公寓：作者七步](cases/x/2026-11-09-sorenxet-studio-apartment-seven-steps.md)  
  来源：sorenxet（@sorenxet） · [原帖](https://x.com/sorenxet/status/2119532302846013488) · 2026-11-09（Asia/Shanghai）  
  调研真实物件、锁定白模，把资产清单分开制作，再统一处理 UV、材质、相机和合成。
- [Tesseract + Claude 做 80 年代雨夜厨房：作者 1–5 步](cases/x/2026-11-07-trymirage-rainy-80s-kitchen.md)  
  来源：Mirage（@trymirage） · [原帖](https://x.com/trymirage/status/2118749777814774248) · 2026-11-07（Asia/Shanghai）  
  用一张雨夜厨房静帧反求相机，再在 Tesseract 里脚本搭建、动画、声音和渲染，并诚实写明院子和雨是 2D 卡片。
- [Claude + Blender MCP 做深夜洗衣店：作者原串步骤](cases/x/2026-10-10-hayashimon-late-night-laundry.md)  
  来源：ハヤシモン｜AI × 個人開発（@hayashimon1） · [原帖](https://x.com/hayashimon1/status/2108913484805406859) · 2026-10-10（Asia/Shanghai）  
  不手操 Blender，用 Claude Opus 5.5 + Blender MCP 做雨夜洗衣店短片：先出完成图再排空间，按空间→模型→质感升级，污渍做成共用节点组。

## 目录结构

```
ai-modeling-kb/
  README.md                 本说明与目录
  cases/x/                  来自 X 建模帖助手、X 助手整理的案例
  cases/zhihu/              来自知乎助手整理的案例
  cases/xiaohongshu/        来自小红书助手整理的案例
  cases/bilibili/           来自 B站视频分析助手整理的案例
  cases/other/              其他来源（本批未使用）
  guides/                   独立图解指南（普通 Markdown + images/，不计入案例）
  references/               较长的衍生文档，例如成都沙盘 Codex 任务书
  preview/                  静态预览页（打开 index.html）
  preview/guides/           指南阅读页（打开其中的 index.html）
  preview/media/            从原帖保存的封面、结果图和短视频
  scripts/build_preview.py  由案例 Markdown 重新生成预览页、指南页和本目录
```

文件名格式为 `YYYY-MM-DD-short-slug.md`。日期优先用原文发布日；若整理记录里没有发布日，则用收录日，并在文中注明。

## 以后如何更新

1. 把新的达标案例写成与现有文件相同的 Markdown（含 YAML 头信息）。
2. 在本目录运行 `scripts/build_preview.py`（需要 PyYAML 与 Markdown），更新预览页和本 README 目录。`guides/<名称>/README.md` 会另外生成 `preview/guides/<名称>/index.html`，仍然不计入案例条数。
3. X 建模帖助手的例行整理大约在每天 21:00（Asia/Shanghai）；知乎助手大约在每天 09:00（Asia/Shanghai）；小红书助手的例行整理大约每天 10:00（Asia/Shanghai）；B站视频分析助手的每日整理大约在每天 19:00（Asia/Shanghai）。例行交付后，再按同一标准把新案例补进来。

## 本批缺口

- 知乎助手 2026-11-28 首批 3 篇只记下了流程要点，没有抄录原文中的长提示词或 8 条规矩全文；专栏页在本批抓取时返回 403，因此那 3 篇需要打开原文才能复制完整提示词。2026-11-29 的每日整理另收了苏州园林、Reasonix / DeepSeek 地下城、Codex 城堡 3 篇；整理里没有抄出的水体、Nishita 与体积雾完整参数、uv 安装、config.toml、Online Access，以及 Blender 5.2 的 bpy 避坑代码，没有补写。2026-11-30 的每日整理另收了平面图可漫游建筑、Gemini Neon 三套资产模板、低模法师 3 篇。techcat 文中的风格参考、`--look` 光照切换、组装动画 / timeline.json、室内漫游、音效模板，以及套到户型图上的指令，整理只说明文中有，没有逐字抄出，因此没有补写；第 9 步英文提示词作者提示疑似误贴，也没有收录。老金那篇只保留「用官方方式安装 uv，不要 pip install uv」，没有补官方安装脚本或手写 mcp 配置正文。零一猴子回答的安装步骤更短，未写出的命令指向 GitHub，没有编造。
- X 建模帖助手已交付 2026-11-28 的首份整理。其中第 9 条（scenario-labs/skills 导览）被明确写成「不是逐步建模教程」，本批未收入。第 8 条作者声称 CLAUDE.md 在回复里，公开线程中未找到，故只保留已核对的 4 条验收标准。
- X 助手还有多篇每日「Codex 与 3D 好文精选」（例如神社参道、医院院区、霓虹夜市等）。这些篇目在对话里主要是导读，完整提示词或逐步原文多数仍在站外文章中，本批优先收入了已经抄出原文或步骤的案例，避免写成只有链接的空页。
- 书斋案例（[X 分享帖](https://x.com/shion_takk/status/2122269101586526213)）收录了已整理的方法要点；完整 65 条工夫仍以 [note 原文](https://note.com/its_kobataka/n/n67bb2f8c9ce4) 为准，本库没有逐条重抄。
- B站视频分析助手 2026-11-29 收了 2 条。Forge3d 那条的方法来自作者仓库的 README 与 SKILL，不是从 38 秒效果短片还原的步骤。笨蛋忍者那条只抄了简介可见部分；02:45 段落后仍有「展开更多」，其后章节可能未抄全，没有补写。
- B站视频分析助手 2026-11-30 收了 3 条。浮空纽约抄的是 UP 主评论里的 Three.js / GLSL 程序化体素与 12 秒循环交付提示词，不是 Blender 或 Maya 手工建模；视频本身是成片展示，简介只有「提示词在评论区」。丛雨发饰抄自简介，游戏目录和 Blender 工程路径是作者本机路径，需要替换，解包游戏素材作参考时需自行注意授权。霍格沃茨把简介约束和评论英文提示词分成两段，简介说来源是 X @givros，没有具体帖子链接。薛定谔船长 / BV1tg1SzUE6h，以及圣城、陆家嘴、Tripo H3.5，因页面上抄不到完整步骤或提示词，没有收录。
- 本批从 2026-11-29 整理收了 4 条小红书案例（千里江山两篇合一条）；附条短技巧以及抄不到方法的笔记未收；未写出的安装命令和接线步骤没有补写。
- X 建模帖助手「今晚的 3D 建模帖整理」2026-11-30 晚间收了第 1、2、3、5、6、7 条。第 4 条（@awe0_io，[arjun988/blender-skills](https://github.com/arjun988/blender-skills)）只有仓库指针和 blender-director 的高层顺序，没有可复制的安装命令或完整步骤，没有收录；它和 EL4CTEO 那套 28 个 Skill 不是同一个仓库。第 8 条（Kin，[原帖](https://x.com/KinGao476942/status/2127383620927262992)，[B 站实操视频](https://b23.tv/WFKdtor)）完整提示词在 B 站，整理写明「提示词以视频为准，不要自行补写」，没有收录，也没有按视频补写。第 9 条（@krienknight，[原帖](https://x.com/krienknight/status/2127291563747504610)，[只读画布](https://youart.ai/zh/canvas/c94c92c6-7341-41e2-ab17-c2dced9b08c5)）完整提示词在画布里，整理写明「这里不编造」，没有打开画布补写。Max 爪形护手提示词里 WORKING FOLDER 路径是空的，没有补工作目录。Terry L. 的 3 秒质检和自动 LOD 没有补写整理里缺失的贴图缩小 Blender 命令；@dawngames2017 的更正写进同一篇，不另立案例。这篇质检/LOD 与已收录的 52 个 Boss 绑骨质检、以及 tanp9jo 的 28 个 Skill 安装公告不是同一篇。cxp-character-forge 只保留原文「把 GitHub 链接扔给 Codex，让它按 README 安装 Skill 和依赖」，没有编造安装命令、README 步骤或 Houdini 做法。Sac 那条作者另有带 Tripo 促销的短帖，案例不引导购买。Tripo Studio MCP 生成资产仍消耗积分。mojulo 可选的 Blender、ComfyUI 或外部出模需要另装，复杂结果仍要美术和玩法验收。
- X 建模帖助手「今晚的 3D 建模帖整理」2026-12-01 晚间收了第 1、2、3、4、6、7 条。第 5 条（不叫韦恩，[原帖](https://x.com/VaneAILab/status/2127644355825676728)）只有仓库指针和岗位目录，没有可复制的安装步骤、命令或 brief，没有收录，也不把 @monokern 的介绍写成新条。第 8 条（Martin，[原帖](https://x.com/MartinM91217805/status/2127441214018588975)）整理写明帖里没有可复制的脚本或提示词，没有收录，也没有自行补写命令。本批章鱼8爪铺写的是 [arjun988/blender-skills](https://github.com/arjun988/blender-skills)（94 个技能，1.3.0），不要和已收录的 EL4CTEO/blender-skills（28 个技能）搞混。Tripo 官方这条的 MCP 安装片段请到 [studio.tripo3d.ai/mcp](https://studio.tripo3d.ai/mcp) 复制最新内容，不要手改地址。
- B站视频分析助手「今日 B 站建模流程整理（2026-12-02）」收了 2 条。第 1 条（课代表辛普森 / [BV18Q1kzqEhg](https://www.bilibili.com/video/BV18Q1kzqEhg/)）减面那一句的用户输入因页面上滚没有看清，没有补写；文字生成 3D、骨骼绑定、动画，以及可转换成其他格式导出，片中主要是字幕带过，没有抄到完整提示词，没有补写。第 2 条（紫火燎原V / [BV1Rf18zVERe](https://www.bilibili.com/video/BV1Rf18zVERe/)）Kimi 给生图模型的英文扩写提示词字体小、画面经过压缩，没有完整辨认，没有补写；中文扩写只保留可见片段「一只正脸站立的可爱三花猫，站在纯白背景前...」，没有把省略号补全。《Blender × Tripo｜制作秋日小熊猫场景》等只演示了图生 3D 的模式选择和场景拼装、没有完整提示词，或明显是工具推广的条目，本次没有收录。
- X 建模帖助手「今晚的 3D 建模帖整理」2026-12-02 晚间收了第 1、2、4、5、6、7 条。第 2 条把 @ai_for_success 的主帖与同日讲解帖并成一条，只抄公开指南里整理已写出的要点，后几章需邮箱解锁的内容没有补写。第 3 条（marfin，[原帖](https://x.com/marfinxx/status/2128106940123217957)）只介绍了 [scenario-labs/blender-plugin](https://github.com/scenario-labs/blender-plugin) 的八个角色和交接顺序，没有可复制的安装步骤、命令或 brief，与 2026-12-01 已跳过的同一仓库介绍一样没有收录。第 8 条（Steven，[原帖](https://x.com/stevenc81/status/2128103149642653910)）没有可复制的脚本或着色器，没有收录，也没有自行补写 Three.js 代码。备查的 sprite-stacking 未进主列表，没有单独写成案例。
- B站视频分析助手「今日 B 站建模流程整理（2026-12-03）」收了 2 条。第 1 条（Pancake_Reserve / [BV1MD16z8Ehn](https://www.bilibili.com/video/BV1MD16z8Ehn/)）简介还写「私信领取skill」，本次没有拿到该 skill，没有补写 skill 内容。第 2 条（Vulcan-Energia / [BV1HqkzzzEj5](https://www.bilibili.com/video/BV1HqkzzzEj5/)）脚本正文（如 make_mask.py）滚动太快，没有完整抄到，没有补写；片中没有讲解如何安装或配置 Grok Bot / DSH Desktop，只演示了已具备本地执行权限时的提示词和结果。完整模板要在评论区扣「尺子」进粉丝群的《不用会Blender操作！5步AI写代码建3D模型》，以及 Tripo 虚幻角色全流程、Higgsfield 智能体入门 Blender、Codex 操作 Grasshopper 等效果展示或只有流程大纲的条目，本次没有收录。
- X 建模帖助手「今晚的 3D 建模帖整理」2026-12-03 晚间收了第 1、2、3、4、6、7、10 条。第 6 条把 AJ Ghergich（@SEO）的主帖与同条回复并成一条，source_url 用主帖。第 5 条（Lucca Cerf，[原帖](https://x.com/luccacerf/status/2128151578058047730)）只有四步工具交接概述，过薄未收。第 8 条（Ai Arainz，[原帖](https://x.com/iam_mian7/status/2128368640739176768)）仍是 [scenario-labs/blender-plugin](https://github.com/scenario-labs/blender-plugin) 的八个角色和交接顺序，与此前一样因缺少安装步骤未收。第 9 条（Yuzzy Itaba，[原帖](https://x.com/yuzzy_ai/status/2128222665475596711)）只是数据集 [scenario-labs/3d-collection](https://huggingface.co/datasets/scenario-labs/3d-collection) 指针，没有可复制提示词未收，也没有去数据集里补写。两条备查（@samsom32450 [RGB MoCap](https://x.com/samsom32450/status/2128387848785244437)、@WrongNebula [Forma](https://x.com/WrongNebula/status/2128203228391395390)）未进主列表，没有单独写成案例。
- 小红书助手「每日小红书建模教程整理（2026-12-03）」收了 6 条（发布日均为 2026-12-02，收录日 2026-12-04）。司晨视觉那条图中某张截图的 File Name Format 未加 `{render_pass}/` 前缀，以正文建议为准；未写出的后期处理材质节点没有补写。guzhiy 那条整理未写 dsh blender plugin 的安装界面和软件版本，没有补写安装步骤。Qing 那条正文提到要写 Flow 提示词并训练 Codex，但这两部分原文都没有给出；图中节点和全部参数也因字小无法完整抄录，只保留能看清的数值（半径 32、半径 40、内部偏移 0.004、快速光线追踪分辨率 1:4、最大步数 16）；作者写「总消耗一个半总plus额度」。文科生学AI 那条是白模视频换写实角色的提示词，不是传统三维建模；正文未写「深度动作捕捉」的工具名与参数、Codex 画白色人偶四视图的提示词，以及所用生视频大模型的名称和参数，没有编造。一纸闲文那条四视图本身的出图提示词未给出；缝线制作和 UV 展开只有流程名，没有具体参数，没有补写；网站「3D Studio」界面显示「今日剩余生成次数：5」，是否长期免费需自行判断，没有写成已确认的长期免费工具。帧给你你来K 那条演示模型是《崩坏：星穹铁道》流萤官方 MMD（版权所属 miHoYo，模型编辑：神帝宇），仅作非商用 Blender 技术学习演示；整理只写「GitHub 同名仓库有源码」，没有编造具体仓库 URL。整理末尾打开但未收录的 12 条没有写成案例：零基础打通了 AI+3D 打印自动化工作流（Benson Ke）只有 Hi3D / P3C 五步口号，没有生成和打印参数；让Codex建模，居然能布线分图层了？（Lydia的AI笔记本）是评述他人测试，没有提示词和步骤；Codex接Rhino——建模出图排版(构件版）（刘师傅）只有成果概述，没有提示词或 Rhino 命令；用Codex做的出图技能，V4.1（江森｜墨民｜Jonathan）未给出技能文件、安装步骤和完整提示词；3DMAX建模，古风吊脚楼场景模型制作教学（momo（建模版））详细教程和源文件要在评论口令后领取，未领取；圆明园复刻 | GPT6自动建模（大红袍不是绿茶）只有四步点击入口，没有复刻用的提示词和建模参数；iPad SU导入dwg直接建模（软件小魔仙）没有导入菜单和选项；自制南京路步行街模型（江森｜墨民｜Jonathan）没有天地图贴图步骤；不会Blender，也能做3D了（零号脑洞）只介绍开源仓库 github.com/EL4CTEO/blender-skills，没有安装、调用和示例提示词；城市建模这个系列可以终结了（设计暴风眼）是口号级六步，素材库放在小黄车；不用手搓！5步用AI建3D模型照着做（Jerry康康AI）方法主要在视频里，正文没有命令和提示词；如何用GPT6完成景观设计建模?（建筑学长AI教程）方法主要在视频里，且为平台演示。
- B站视频分析助手「今日 B 站建模流程整理（2026-12-04）」收了 3 条。第 1 条（Kyrie的AI实验室 / [BV13tkpzrEV8](https://www.bilibili.com/video/BV13tkpzrEV8/)）原片是成片与制作片段展示，未见官方字幕，也没有逐步操作口播；可复用方法来自官方简介指向的开源仓库 [city-sandbox](https://github.com/Kyrie11123/city-sandbox)。没有编造 SKILL.md 全文、整理未抄出的提示词，或 Blender MCP 的具体安装步骤。第 2 条（AI指挥官Felix / [BV1EekHzmEaT](https://www.bilibili.com/video/BV1EekHzmEaT/)）官方简介为空，未见完整口播步骤；体积以仓库文档 1.7–1.8 MB 原生 / 约 0.8 MB WASM 为准，没有沿用片中「约 1MB」作为精确数字。同日相关短片 [不用打开 Blender，AI 也能建模开孔](https://www.bilibili.com/video/BV1HMk1zXE1y/) 方法重复，只在来源信息里提及，没有另建条目。整理只提到仓库还提供 Agent Skill（SKILL.md）、AGENTS.md 和 forma spec，没有编造这些文件的正文；此前 X 备查里的 Forma 提及不算已收录。第 3 条（eddieliugd / [BV13bk1zuEa8](https://www.bilibili.com/video/BV13bk1zuEa8/)）原片是四版成片对比，片中没有逐步操作；发送前需把 `{{FOLDER}}` 换成空输出目录；各次 harness 分别是 MiniMax M4（OpenCode）、Opus 5.5（Claude Code）、Gemini 4 Neon（Antigravity）、GPT-6.2 Astra（Codex）。没有与已有霍格沃茨案例合并或覆盖，也没有编造试玩页面以外的结果对比。其余多为效果展示、广告，或提示词在片中看不清，没有编条目凑数。
- X 建模帖助手「今晚的 3D 建模帖整理（2026-12-04）」十条全部收录（第 6 条蛋糕扫描版与动画对照版两帖合并为一条）。整理未给出确切发布日，文件名与 YAML published/collected 一律用收录日 2026-12-04。第 1 条（AdiiX）只抄安装命令和「提示词原文要点」，没有补写完整 PROMPT；其中 blender-skills 是 [arjun988/blender-skills](https://github.com/arjun988/blender-skills)，不要和第 2 条的 EL4CTEO/blender-skills 搞混。第 2 条（方知微）仓库是 [EL4CTEO/blender-skills](https://github.com/EL4CTEO/blender-skills)，整理未给出安装或调用命令，没有补写；长文只作相关链接。第 3 条（ileri）六步与已写出的数值按整理抄录，没有编造规则文件正文或未给出的脚本。第 4 条（Weytant）着色器 4.2 及以上，可商用，不要再分发着色器本身；没有编造下载链接或未写出的节点参数。第 5 条（ナギ｜海外AIウォッチ）工序写成了带编号的 Python 脚本，但脚本正文未抄出，没有补写；代码 MIT，模型和贴图 CC BY-NC 4.0。第 6 条（Semichenko）蛋糕 7 步按流程原文抄录，动画对照版只有流程概述，没有补写全文 PROMPT。第 7 条（ReignSwords 整理 FiniYang）图标图集提示词与 `depthNorm = clamp(1.0 - exp(-vDepth * 2.55), 0.0, 1.0)` 按整理逐字抄录，没有编造其余 7 行着色器代码；FiniYang 原帖不另建条。第 8 条（WY）没有编造未写出的提示词。第 9 条（老金）提示词代码块按整理逐字抄录，回复只作相关链接；整理指出「镜像湖面」被前山挡住，只露出一角。第 10 条（Trent Log）只抄「提示词原文要点」，没有补写完整 PROMPT。
- B站视频分析助手「今日 B 站建模流程整理（2026-12-05）」收了 5 条。第 1 条（杰德哥Jed / [BV1UdkWz3EQy](https://www.bilibili.com/video/BV1UdkWz3EQy/)）四句提示词按片中对话框逐字抄录；官方单独发布的 Codex Skill 当时未找到，没有补写安装步骤，用的是 MCP 加载的 Blender 官方自带提示词；画面边角的会员充值提示没有写成付费墙。第 2 条（Happy佬 / [BV1oxk4ztE7g](https://www.bilibili.com/video/BV1oxk4ztE7g/)）未抄到修复后的完整插件源码（代码在手机截图里部分被裁切），只保留能看清的首条提示词和步骤；成品面板多出的滑动折痕和按 X/Y/Z 顶点对齐是模型额外加的，不在首条提示词里；DeepSeek 说明按「原文大意」转述，没有加引号扩写。第 3 条（不吃苹果的赫萝 / [BV1cukezWExU](https://www.bilibili.com/video/BV1cukezWExU/)）安装命令与 SKILL 调用按整理代码块逐字抄录；原片 brief 未出现，没有补写。第 4 条（刘榕易 / [BV1HWkhzjEY4](https://www.bilibili.com/video/BV1HWkhzjEY4/)）未抄到四轮实测完整提示词；仓库是 [EL4CTEO/blender-skills](https://github.com/EL4CTEO/blender-skills)，不要写成 arjun988；库中已有同仓库的 X 案例（方知微，[配方坑](cases/x/2026-12-04-superfang-el4cteo-blender-skills-recipes.md)），安装命令以本条为准、配方坑以那条为准，没有合并或覆盖。第 5 条（赛博雪豹 / [BV1WskWzYErf](https://www.bilibili.com/video/BV1WskWzYErf/)）是当天整理对昨天漏检的补录，简介原文逐字抄录，没有当成普通文生视频提示词，也没有引入整理未写的生成式工具。
- X 建模帖助手「今晚的 3D 建模帖整理」2026-12-05 晚间收了第 1、2、3、5、6、7 条。第 4 条（Rayward，[goodspeed2011/step-to-glb](https://github.com/goodspeed2011/step-to-glb)）只有一句 `convert this .stp to glb`、仓库和丢面警告，整理未给出安装或调用命令，没有收录。第 8 条（黑箱之外）明确不是开箱即用管线，只是 13 个开源工具的工序地图，没有收录。备查 Forma 已有 B 站条目，不另开 X 条。m1ksa 的完整 CLAUDE.md 模板在长文配图里，没有补写。Alex 的完整 `render_8dir.py`、`pixelize.py` 和给 Tripo / 改脚本用的提示词在长文配图里，没有补写。Vidar 的 three.js 移植未给出仓库或着色器源码，没有补写。Lummox 没有完整 Fable 提示词，只保留分镜要点，没有编造完整 PROMPT。
- 知乎助手 2026-12-06 的每日整理标明 12 月 1 日以来没有同时写清流程和可抄提示词的新帖，补收了 3 篇此前未推过的 9 月免费全文。诺鸭船长那篇的餐厅参考图原始建模提示词文中没有完整给出，没有补写；官方 MCP 插件的完整安装包步骤若整理未逐步写出，也没有补写。Justin 那篇整理未给出 AI Art Engine 的完整安装命令，只保留已抄步骤和仓库指针，以 README 为准。比尔获客日记只收第五节音箱规格；前四节尚未实测的出图指令、以及改路径/按报错修脚本/改 Base Color 三条未逐字抄出的提示词，没有补写；文中没有直接贴出 `build_speaker.py`，也没有编造源码。
