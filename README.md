# AI 建模案例库

这是王鹏飞的 AI 建模提示词与流程案例库。它把已经在 X、知乎、小红书、B站等处整理过的、**带详细提示词或完整制作流程**的 3D / AI 建模案例，写成统一的 Markdown，并配一个方便阅读的预览页。

案例都注明原作者和出处，**不是本库作者的原创作品**。完整原文以源链接为准。

## 怎么浏览

- **推荐：** 用浏览器打开 [`preview/index.html`](preview/index.html)。每张卡片上方是原帖效果图，下面是标题和一句话简介；原帖没有结果图的会标明。点进去可以看图，有视频的可以在页面里播放短预览，并复制提示词或步骤。
- 也可以直接阅读本目录里的 Markdown。每篇都包含：标题、来源链接、作者、日期、一句话要点、可复制的提示词或关键步骤、适用场景和标签。
- 案例库已经在这个 GitHub 仓库：[doctorFei/ai-modeling-kb](https://github.com/doctorFei/ai-modeling-kb)。本地阅读：用浏览器打开 [`preview/index.html`](preview/index.html)（可以直接双击该文件）。
- 在线预览：<https://doctorfei.github.io/ai-modeling-kb/>（打开后就是 `preview/index.html`）。要等仓库 [Settings → Pages](https://github.com/doctorFei/ai-modeling-kb/settings/pages) 里把 Source 设为 **GitHub Actions**，并且 `.github/workflows/pages.yml` 在 `main` 上成功跑完，这个地址才会打开。
- 图解指南单独放在 [`guides/`](guides/)，不计入下面的案例条数。打开预览页后，顶栏「指南」进入这些阅读页。

## 收录标准

只收有可复用方法的内容，例如较完整的 prompt、分步流程、工作流，以及建模、材质、布线或场景搭建步骤。

不收：纯效果展示、空泛推荐、没有方法说明的帖子、广告。提示词若没有在整理记录或原文中出现，本库不会编造。

## 图解指南

这些是带配图的独立阅读页，不是案例 YAML，**不计入**案例条数。

- [UE5 真实感光照：PBL 工作流图解指南](guides/ue5-pbl-workflow/README.md)  
  预览阅读页：[`preview/guides/ue5-pbl-workflow/index.html`](preview/guides/ue5-pbl-workflow/index.html)。在线：<https://doctorfei.github.io/ai-modeling-kb/guides/ue5-pbl-workflow/>  
  本指南根据 Arthur Tasquin 的官方 YouTube 两集教程整理，说明什么是 Physically Based Lighting（PBL，基于物理的照明），以及如何在 Unreal Engine 5 里把它落到项目中。

## 目录（首批 111 条）

收录日期以 Asia/Shanghai 为准。下面每条都带标题、来源、日期和一句话要点。


### X（原 Twitter）（70）

- [Hy3D 3.6 出 200 万面机甲，Blender 只负责看图和打光](cases/x/2026-12-05-rewind-hy3d-mech-blender-lookdev.md)  
  来源：rewind（@rewind02） · [原帖](https://x.com/rewind02/status/2128850990262579298) · 2026-12-05（Asia/Shanghai）  
  让 Hy3D 3.6 承担重几何，Blender 只管造型呈现；200 万面时面罩和胸甲特写仍撑得住细节，更适合概念展示和 lookdev。
- [Tripo 出带动画模型，再在 Blender 里正交渲成 8 向像素精灵](cases/x/2026-12-05-crazycloudcc-tripo-blender-8dir-pixel.md)  
  来源：Alex（@crazycloudcc） · [原帖](https://x.com/crazycloudcc/status/2129150724198289645) · 2026-12-05（Asia/Shanghai）  
  Tripo 尽量用 T 姿或 A 姿出模并套 Walk / Run，Blender 把相机和灯光固定在世界空间，正交渲 8 向序列帧再缩成像素精灵。
- [一段可直接复制的 WebGL2 提示词，零依赖做出可交互 3D 磁带机](cases/x/2026-12-05-achow-webgl2-cassette-player-prompt.md)  
  来源：阿Chow（@aChow_hz） · [原帖](https://x.com/aChow_hz/status/2129179013642088714) · 2026-12-05（Asia/Shanghai）  
  用原生 WebGL2 和手写 GLSL ES 3.00 写一个单文件、零依赖的可交互 3D 磁带随身听，提示词覆盖硬性约束、物体设计、渲染和交互。
- [把 Selene-07 拆成 107 个零件，做成 10 个阶段的装配动画](cases/x/2026-12-05-lummox-selene07-assembly-animation.md)  
  来源：Lummox（@Lummox_eth） · [原帖](https://x.com/Lummox_eth/status/2129176711413518361) · 2026-12-05（Asia/Shanghai）  
  把月球机器人 Selene-07 拆成 107 个真实零件、10 个装配阶段，自下而上装配，并让脚本画面和落座帧对齐，当作给 Codex / Fable 的分镜简报。
- [把室内灯光烘进体积纹理，Three.js 里的雾不再实时算灯](cases/x/2026-12-05-vidar-baked-volumetrics-threejs.md)  
  来源：Vidar（@vidar_0208） · [原帖](https://x.com/vidar_0208/status/2129139272376570092) · 2026-12-05（Asia/Shanghai）  
  把 David Matos 的 Baked Volumetrics（Unity 内置管线，MIT）移植到 three.js r170：这是一张给雾用的 lightmap。
- [用 Claude 在 Blender 里从空场景做到可导出模型](cases/x/2026-12-05-m1ksa-claude-blender-full-course.md)  
  来源：m1ksa（@m1ksa444） · [原帖](https://x.com/m1ksa444/status/2129172769057185901) · 2026-12-05（Asia/Shanghai）  
  Claude 不会一次性「生成模型」，而是一步步操作 Blender、自己渲图、再改错；它对能用渲染或测量验收的硬表面（道具、载具、建筑）更快，脸、手、头发要多轮人工把关。
- [Blender MCP + Three.js「Pop-up Atlas」提示词要点](cases/x/2026-12-04-trentlog-popup-atlas-blender-threejs.md)  
  来源：Trent Log（@thetrentlog） · [原帖](https://x.com/thetrentlog/status/2128506023648661950) · 2026-12-04（Asia/Shanghai）  
  做浏览器 3D 漫游玩具 Pop-up Atlas，用 Blender MCP 做铰链地块并导出 glTF；整理只给出提示词原文要点，作者说这套在 M1 Air 上本地跑过。
- [MiniMax M4 的完整 Three.js「水墨山水」提示词](cases/x/2026-12-04-freeman1266-minimax-threejs-ink-landscape.md)  
  来源：老金（@freeman1266） · [原帖](https://x.com/freeman1266/status/2128806447400272372) · 2026-12-04（Asia/Shanghai）  
  用现代 Three.js 单文件 HTML 做水墨山水网页，提示词覆盖宣纸底、指数雾、NPR 山峦、镜像湖面和花瓣视差。
- [Tripo 做「汴京」33 个模型的成本与参考图做法](cases/x/2026-12-04-akokoi-tripo-bianjing-asset-batch.md)  
  来源：WY（@akokoi1） · [原帖](https://x.com/akokoi1/status/2128787747196604562) · 2026-12-04（Asia/Shanghai）  
  33 个模型全部成功，约 1,970 credits（约 19.70 美元）；最稳管线是先 image-to-image 出概念图，再做 image-to-model。
- [动漫眼睛的三种做法，以及免费鸣潮风视差着色器用法](cases/x/2026-12-04-weytant-anime-eye-parallax-shader.md)  
  来源：Weytant（@Weytant_V） · [原帖](https://x.com/Weytant_V/status/2128477702638153973) · 2026-12-04（Asia/Shanghai）  
  同一模型上对比了扁平图层、透镜和视差（鸣潮做法），并附赠 Blender 着色器，4.2 及以上，可商用，不要再分发着色器本身。
- [图生 3D 骑士绑骨：用 MPFB 人体给铠甲做权重中转](cases/x/2026-12-04-nagi-mpfb-armor-weight-transfer.md)  
  来源：ナギ｜海外AIウォッチ（@nagi_aiwatch） · [原帖](https://x.com/nagi_aiwatch/status/2128801979262718238) · 2026-12-04（Asia/Shanghai）  
  在 M4 Pro 24GB 上，用 Claude Code + Blender 5 MCP，从一张概念图做到带绑定和 PBR、可进 UE5 的骑士；胳膊沉进胸甲时，用 MPFB 人体做权重中转。
- [扫描蛋糕翻成泥塑，以及动画角色的泥塑对照重建](cases/x/2026-12-04-semichenko-blender-mcp-clay-rebuild.md)  
  来源：Semichenko（@semichenkko） · [原帖](https://x.com/semichenkko/status/2128833135638958513) · 2026-12-04（Asia/Shanghai）  
  两段流程都给 .glb 参考，要求只对照、不把参考几何拷进成品：蛋糕扫描翻成泥塑，以及动画角色从一块连通灰泥做对照重建。
- [把 28 套开源 Blender 技能接进 MiniMax-H3 后的四个坑和可抄配方](cases/x/2026-12-04-superfang-el4cteo-blender-skills-recipes.md)  
  来源：方知微（@superfang119） · [原帖](https://x.com/superfang119/status/2128655531422498941) · 2026-12-04（Asia/Shanghai）  
  把 EL4CTEO/blender-skills 的 28 套开源技能接进 MiniMax-H3，覆盖刚体布料、闪电、Geometry Nodes、三渲二、ARKit 表情、Cycles 光追和资产 QA，97 组实测后给出四个坑和可抄配方。
- [无 GPU 也能跑通的 AI + 无头 Blender 短片管线（6 步）](cases/x/2026-12-04-ileri-headless-blender-no-gpu-pipeline.md)  
  来源：ileri（@0xileri） · [原帖](https://x.com/0xileri/status/2128510427634032702) · 2026-12-04（Asia/Shanghai）  
  用 AI 写 Blender Python，在无 GPU 机器上出 16:9、1080p 短片；需要 Blender 4.5 LTS、ffmpeg、python3-numpy，没 GPU 就用 Xvfb，因为 EEVEE 需要虚拟显示。
- [游戏美术四步：先钉死 60/30/10、3×2 图集和 54px](cases/x/2026-12-04-reignswords-finiyang-game-art-60-30-10.md)  
  来源：ReignSwords（@ReignSwords） · [原帖](https://x.com/ReignSwords/status/2128824305278505220) · 2026-12-04（Asia/Shanghai）  
  先钉死 60% 主底色、30% 材质中灰和 10% 点睛色，再用一张 3:2 画布出 3×2 共 6 枚图标，并写死缩到 54px 依然清晰可读。
- [用 Claude Code + Blender MCP 做 16 秒竖屏短片的「3D 导演」提示词要点](cases/x/2026-12-04-adiix-claude-blender-mcp-vertical-short.md)  
  来源：AdiiX（@adiix_official） · [原帖](https://x.com/adiix_official/status/2128831802638795052) · 2026-12-04（Asia/Shanghai）  
  先装 Claude Code、Blender 5.2+、FFmpeg 和 Blender MCP，再按「3D 导演」要点做 16 秒竖屏（1080×1920、30fps、483 帧），分阶段验收后用 blender -b 后台出片。
- [Blender 灰模底片再用可复制 V2V 提示词做成电影感成片](cases/x/2026-12-03-leaf-sanren-blender-previz-v2v-prompt.md)  
  来源：Leaf Yeah!（@leaf_sanren） · [原帖](https://x.com/leaf_sanren/status/2128338279980519907) · 2026-12-03（Asia/Shanghai）  
  虚构场景数据不够细时，先用 Blender 做一个大概的预演底片，再交给视频模型按原机位重绘。
- [一条很短的湖边木屋提示词，在 Blender 里从零搭金色黄昏场景](cases/x/2026-12-03-seo-claude-code-muskoka-cabin.md)  
  来源：AJ Ghergich（@SEO） · [原帖](https://x.com/SEO/status/2128192986248831014) · 2026-12-03（Asia/Shanghai）  
  用 Claude Code（Sonnet 5.5，子代理限定 Sonnet 5.5 Extra / Sonnet Next）写了约 8.2 万行 Python、210 个脚本，在 Blender 5.2.1 Cycles 里建成 Muskoka 湖边木屋，无任何下载模型和贴图。
- [三视图概念经 Tripo 出模，量关节绑骨后用 Claude 写程序化动画](cases/x/2026-12-03-brucemoku-tripo-monster-procedural-animation.md)  
  来源：Bruce（@BruceMoku） · [原帖](https://x.com/BruceMoku/status/2128214777092620298) · 2026-12-03（Asia/Shanghai）  
  为地下城爬行游戏做了一组敌人，每只都有 idle、walk、普通攻击、受击和死亡；动画全部程序化，网格来自 Tripo。
- [多视角定稿后图生 3D，在 Blender 修型绑定再进 Unreal](cases/x/2026-12-03-rewind02-lucia-multiview-blender-unreal.md)  
  来源：rewind（@rewind02） · [原帖](https://x.com/rewind02/status/2128186995012698488) · 2026-12-03（Asia/Shanghai）  
  用 Claude Opus 5.5 经 MCP 把 GTA 6 角色 Lucia 做成可绑定角色，再导入 Unreal 5。每一步只让一个工具干活。
- [本地 ComfyUI 用 Hunyuan3D-2 mini 出封闭 GLB，并可经 MCP 投递](cases/x/2026-12-03-cutetoxicguy-hy3d-local-comfyui.md)  
  来源：CuteGuy（@cutetoxicguy） · [原帖](https://x.com/cutetoxicguy/status/2128368639556657624) · 2026-12-03（Asia/Shanghai）  
  本地 ComfyUI 用 Hunyuan3D-2 mini 出封闭 GLB。在 16 GB 统一内存的 Apple Silicon 上测过，模型文件约占 12 GB 磁盘，推理在本机，不必走云端 API。
- [用 Blender CLI 做长安夜景：先让 AI 写细拆提示词，再双模型互审](cases/x/2026-12-03-zhanweic-blender-cli-changan-night-review.md)  
  来源：ZC（@ZhanweiC） · [原帖](https://x.com/ZhanweiC/status/2128382418495402336) · 2026-12-03（Asia/Shanghai）  
  初学者用纯代码做长安街道夜景的方法笔记。重点不是某一个神奇提示词，而是怎么把任务拆开、怎么迭代。
- [让 AI 写 Three.js 最容易踩的两个坑，以及可安装的技能包](cases/x/2026-12-03-lawrencew-zen-threejs-skills-pitfalls.md)  
  来源：劳伦斯（@LawrenceW_Zen） · [原帖](https://x.com/LawrenceW_Zen/status/2128115730109616623) · 2026-12-03（Asia/Shanghai）  
  用 Gemini Neon 多轮迭代，做了一座可 360° 旋转的浮空古堡：无外部模型、贴图和音频，约 4400 行、157 KB 的纯 JS + Three.js，浏览器里 50+ FPS。
- [Claude Fable 5.2 用 Blender Python 做 18 秒飞车镜头](cases/x/2026-12-02-rewind02-fable-blender-python-flying-vehicle.md)  
  来源：rewind（@rewind02） · [原帖](https://x.com/rewind02/status/2128095336522477593) · 2026-12-02（Asia/Shanghai）  
  全部零件都是 Python 写出来的真几何，不是生成网格。
- [Codex 的 SVG & 3D Design 插件：先出概念图再建模](cases/x/2026-12-02-openaidevs-codex-svg-3d-design-plugin.md)  
  来源：OpenAI Developers（@OpenAIDevs） · [原帖](https://x.com/OpenAIDevs/status/2127908766104621540) · 2026-12-02（Asia/Shanghai）  
  先让 GPT Image 按最终媒介出概念图，再让 Astra 按这张参考做可编辑 SVG 或三维，而不是一句提示词直接出模型。
- [先用 Blender 锁机位，再用 Kling 把灰模画成分镜镜头](cases/x/2026-12-02-curieuxexplorer-blender-kling-storyboard.md)  
  来源：Dev Khanna（@CurieuxExplorer） · [原帖](https://x.com/CurieuxExplorer/status/2128075554100514884) · 2026-12-02（Asia/Shanghai）  
  一张迪士尼《生命的幻象》分镜页，用 Claude Opus 5.5 + Blender 5.2 + Kling 4.0 + Higgsfield，大约 2 小时 10 分钟做成 57 秒短片。
- [可直接贴进 Claude Code 的 Blender 系统提示词](cases/x/2026-12-02-4rblaber-claude-code-blender-system-prompt.md)  
  来源：Blaber（@4rblaber） · [原帖](https://x.com/4rblaber/status/2128087316119834986) · 2026-12-02（Asia/Shanghai）  
  一段可直接贴进 Claude Code 的 Blender 系统提示词：先出可复现脚本、先低分预览，没跑过不许宣称通过。
- [把带尺寸的平面图变成可改尺寸的 Blender 房子](cases/x/2026-12-02-0xkapri-tuplano-3d-plan-to-blender-house.md)  
  来源：Kapri（@0xKapri） · [原帖](https://x.com/0xKapri/status/2127910304243937579) · 2026-12-02（Asia/Shanghai）  
  把一张 12×10 m、带院子和泳池的住宅平面交给 Claude Code，在 Blender 里按真实施工逻辑搭出 4,748 个独立物件（1,772 块砌块、围栏、家具等都分开计数）。
- [用 Blender MCP 搭真实进深的室内演播室](cases/x/2026-12-02-ai-for-success-blender-mcp-youtube-studio.md)  
  来源：Ashutosh / AI for Success（@ai_for_success） · [原帖](https://x.com/ai_for_success/status/2127795005586845900) · 2026-12-02（Asia/Shanghai）  
  用 Gemini 4 Neon + Google Antigravity + Blender MCP，在 Blender 里建出整间摄影棚，再站在它前面拍。
- [94 个 Blender 技能包：让 Codex 直接在 Blender 里做游戏资产](cases/x/2026-12-01-octopusaia-blender-skills-codex.md)  
  来源：章鱼8爪铺（@octopusaia） · [原帖](https://x.com/octopusaia/status/2127727158064038163) · 2026-12-01（Asia/Shanghai）  
  这些技能不是插件、也不是点菜单教程，而是写给代码助手的指令包，必须先接通 Blender MCP；仓库是 arjun988/blender-skills（MIT，当前 1.3.0）。
- [Fable 5.2 在 Unreal 5.8 重建雨夜街头：9 步工作流](cases/x/2026-12-01-rewind02-fable-ue5-rainy-street.md)  
  来源：rewind（@rewind02） · [原帖](https://x.com/rewind02/status/2127733426195247188) · 2026-12-01（Asia/Shanghai）  
  场景在 RTX 4090 上实时运行。核心原则是让 Claude 走 Python 脚本，不要靠点击；脚本可重跑、可改，屏幕操控只留给脚本到不了的少数设置。
- [一张参考图：Codex 用 Tripo Studio MCP 出资产并在 Blender 里拼场景](cases/x/2026-12-01-tripoai-codex-studio-mcp-scene-assembly.md)  
  来源：Tripo（@tripoai） · [原帖](https://x.com/tripoai/status/2127417373447831842) · 2026-12-01（Asia/Shanghai）  
  一张参考图加一条提示词，生成约 8 个带贴图 3D 资产，再由 Codex 调用 Tripo Studio MCP 生成、Blender MCP 组装并做多视图检查。
- [体感镜头僵尸射击：8 步资产管线](cases/x/2026-12-01-lumenxbt-bodycam-zombie-asset-pipeline.md)  
  来源：Lumen（@lumenxbt） · [原帖](https://x.com/lumenxbt/status/2127510801762472174) · 2026-12-01（Asia/Shanghai）  
  浏览器里的体感镜头僵尸射击，4 人合作，角色都不是手建。关键手法是在画面上叠一层假 bodycam 镜头。
- [可反复使用的城市微缩电影级 3D 动画提示词](cases/x/2026-12-01-galo2027-cinematic-city-miniature.md)  
  来源：@Galo2027 · [原帖](https://x.com/Galo2027/status/2127472947363193219) · 2026-12-01（Asia/Shanghai）  
  给 Claude Code、Codex 或 Cursor 的起步提示词，要求用代码建真实几何、材质、灯光、相机和动画，不用外部 AI 视频 API。
- [悬崖风车村：程序铺村、手做纹理、地形，再进 UE5](cases/x/2026-12-01-neviannn-cliff-windmill-village-ue5.md)  
  来源：nevian（@neviannn） · [原帖](https://x.com/neviannn/status/2127457473908904299) · 2026-12-01（Asia/Shanghai）  
  目标是一座悬崖上的风车村：风车转动、土路绕过木屋、远处山体融入雾气，而且每张纹理都从零做。四步是灰盒铺村、手做岩石纹理、生成山脉，再在 UE5 里拼合渲染。
- [Tripo Studio MCP：在 Codex 里用已有 Studio 积分出模](cases/x/2026-11-30-cutetoxicguy-tripo-studio-mcp.md)  
  来源：CuteGuy（@cutetoxicguy） · [原帖](https://x.com/cutetoxicguy/status/2127148203275419826) · 2026-11-30（Asia/Shanghai）  
  两条 Codex 命令把已有 Tripo Studio 积分接到 MCP，浏览器里完成授权。生成资产仍消耗积分，不要和 CLI、本地 MCP、插件或开发者 API 搞混。
- [cxp-character-forge：从二次元立绘做到可动 3D 角色](cases/x/2026-11-30-communismharuh1-cxp-character-forge.md)  
  来源：HaruhI凉宫（@CommunismHaruh1） · [原帖](https://x.com/CommunismHaruh1/status/2127383747851125049) · 2026-11-30（Asia/Shanghai）  
  开源 Skill 按立绘、建模、拆件、材质、绑骨、表情、裙发物理到三渲二和 MMD 走角色管线。安装原文是把 GitHub 链接交给 Codex，按 README 装 Skill 和依赖。
- [mojulo：用可复现配方编译 3D 世界](cases/x/2026-11-30-cutetoxicguy-mojulo-recipe-compiler.md)  
  来源：CuteGuy（@cutetoxicguy） · [原帖](https://x.com/cutetoxicguy/status/2127301256213323853) · 2026-11-30（Asia/Shanghai）  
  Agent 把描述写成结构化 recipe，mojulo 再编译成可导出的 3D。需要 Node.js 22.14+，安装命令是 npx mojulo init。它不是新训练的 3D 基础模型。
- [华强北场景：先跑通单个资产，再在 Tripo 画布里批量出 GLB](cases/x/2026-11-30-saccc-c-tripo-canvas-huaqiangbei-scene.md)  
  来源：Sac（@Saccc_c） · [原帖](https://x.com/Saccc_c/status/2127356976036503957) · 2026-11-30（Asia/Shanghai）  
  用 Image 2.5 出场景参考，在 Tripo Agentic Canvas 里判断哪些资产用 Tripo、哪些交给 Blender，先跑通单个资产再批量出可进游戏的 GLB。
- [暗黑奇幻爪形护手：只走 Blender MCP 的完整道具提示词](cases/x/2026-11-30-maxt3chno-blender-mcp-clawed-gauntlet.md)  
  来源：Max（@maxt3chno） · [原帖](https://x.com/maxt3chno/status/2127362438538412112) · 2026-11-30（Asia/Shanghai）  
  一条可直接丢给 Blender MCP 的英文提示词：空场景起步、禁止外挂资产和参考图，做约 55 cm 的爪形护手，并用 8 万到 10 万三角和 EEVEE 实时展示验收。
- [用 blender-skills 给 Tripo 模型做 3 秒质检和自动 LOD](cases/x/2026-11-30-terrylinooo-blender-skills-tripo-qa-lod.md)  
  来源：Terry L.（@terrylinooo） · [原帖](https://x.com/terrylinooo/status/2127358081235575118) · 2026-11-30（Asia/Shanghai）  
  用一套 MIT 许可的 28 个 Blender Skill，对一只 Tripo 怪物做网格质检和自动 LOD：3.3 秒抓到体外看不出的重叠面，先清理再减面。
- [Golem MCP：一次对话串起概念图、网格、绑定、服装和动作](cases/x/2026-11-29-cutetoxicguy-golem-mcp-character-pipeline.md)  
  来源：CuteGuy（@cutetoxicguy） · [原帖](https://x.com/cutetoxicguy/status/2126956835617812965) · 2026-11-29（Asia/Shanghai）  
  Golem MCP 按阶段把概念图、网格、绑定、服装和动作接到不同工具，并支持正在运行的 Blender。它是编排框架，不是一键模型，本地复现成本不低。
- [MetaHuman 头身两套网格一起拟合，8K 皮肤可分层改](cases/x/2026-11-29-tree-industries-metahuman-head-body-fit.md)  
  来源：TREE Industries（@TREE_Industries） · [原帖](https://x.com/TREE_Industries/status/2126850609483481318) · 2026-11-29（Asia/Shanghai）  
  用 MetahumanMaker 把身体网格和高细节头部网格放进同一套拟合，在 Blender 对位、到 Unreal 用表情验收，8K 皮肤可分层改。
- [Tripo 做的 52 个 Boss：用 Blender 脚本做 5 项出货检查](cases/x/2026-11-29-terrylinooo-tripo-boss-rig-checks.md)  
  来源：Terry L.（@terrylinooo） · [原帖](https://x.com/terrylinooo/status/2126995564567113945) · 2026-11-29（Asia/Shanghai）  
  用 Blender 脚本对 Tripo 生成的 52 个 Boss 做 5 项出货检查，攻击帧撕裂边超过 8 条就不导出 GLB。
- [五种不用手建模型也能先出一版的 3D 交付](cases/x/2026-11-29-0xkern-sell-3d-without-modeling.md)  
  来源：Kern（@0x_kern） · [原帖](https://x.com/0x_kern/status/2126986447588569206) · 2026-11-29（Asia/Shanghai）  
  用地图数据、图转 3D 和会写场景的 Agent，先做出街区、公寓、产品和爆炸图的可打开第一版。整理里的提示词块是空的，这里只保留写清的输入、输出和工具链。
- [围绕 Blender 5.3 的三模型流水线：4 条可复制提示词与 7 条渲染修复](cases/x/2026-11-29-motionviz-blender53-three-model-pipeline.md)  
  来源：MotionViz（@Motion_Viz） · [原帖](https://x.com/Motion_Viz/status/2126787348537188450) · 2026-11-29（Asia/Shanghai）  
  不要用一个模型包办整座赛博城。Blender 5.3 放在中间，三个模型分管概念、建筑与组装，附 4 条提示词和 7 条渲染修复。
- [给 Codex / Claude Code 装上 28 项 Blender 专业技能](cases/x/2026-11-29-tanp9jo-blender-skills.md)  
  来源：yedu 野渡 AI（@Tanp9jo） · [原帖](https://x.com/Tanp9jo/status/2126984106911351038) · 2026-11-29（Asia/Shanghai）  
  开源 blender-skills（MIT）把硬表面、重拓扑、绑定、材质、导出和质检封装成 Agent Skills，可用官方脚本装给 Codex 与 Claude Code。
- [13 个免费仓库：按「进引擎 / 图转 3D / 绑骨 / 做世界 / 上线」分组](cases/x/2026-11-28-thirteen-opensource-3d-game-repos.md)  
  来源：Flandermaxx（@Flandermaxx） · [原帖](https://x.com/Flandermaxx/status/2126395361304748284) · 2026-11-28（Asia/Shanghai）  
  把 13 个开源仓库按引擎控制、图生 3D、绑骨、世界生成和上线分组，作为免费工具地图。
- [Blender 分件建模，交给 Codex 做成可点击的 Three.js 数字孪生](cases/x/2026-11-28-blender-codex-threejs-digital-twin.md)  
  来源：UMORA（@umorakk） · [原帖](https://x.com/umorakk/status/2126630161428668872) · 2026-11-28（Asia/Shanghai）  
  把一台机器的 Blender 模型做成可交互孪生：点击电机相机会飞过去，过热会变红并给出原因。
- [一张照片到 Unity 地形植物笔刷：照片 → 风格化 → 网格 → LOD → 笔刷](cases/x/2026-11-28-photo-to-unity-foliage-pipeline.md)  
  来源：bussy poy（@bussypoyx） · [转述帖](https://x.com/bussypoyx/status/2126459215975715233) · 2026-11-28（Asia/Shanghai）  
  转述 r/TopologyAI 上的流程：用一张照片做出可刷到 Unity 地形上的游戏植物，并说明可换成蘑菇、珊瑚等配方。
- [三视图 + Tripo + Claude Code + Blender：可导出游戏角色的免费管线](cases/x/2026-11-28-tripo-claude-blender-character-pipeline.md)  
  来源：Kensei（@0xKense1） · [原帖](https://x.com/0xKense1/status/2126452050410037699) · 2026-11-28（Asia/Shanghai）  
  把角色三视图做成带贴图、骨骼、Mixamo 动作并导出 FBX 的 6 步流程，Claude 在后台用 Python 驱动 Blender。
- [别让 Claude Code 在 Three.js 游戏里「假装修好了」：四项验收](cases/x/2026-11-28-threejs-agent-four-qa-checks.md)  
  来源：Bonsai（@bonsaixbt） · [原帖](https://x.com/bonsaixbt/status/2126442906215153968) · 2026-11-28（Asia/Shanghai）  
  Playwright 读到的页面树里，Three.js 游戏往往只是一个 canvas。作者要求每次改动必须同时通过截图、数字、控制台和真正走路这 4 项检查。
- [参考图 + Blender Python：分件建模、先查碰撞再动关节的机械体管线](cases/x/2026-11-28-part-based-mechanical-rig-pipeline.md)  
  来源：谁是藏镜人（@VedaAI00） · [转述帖](https://x.com/VedaAI00/status/2126510000302645562) · 2026-11-28（Asia/Shanghai）  
  转述用 Claude 在 Blender 里为多足液压机械体分件建模、绑骨和做动画，关节用 0–1 参数驱动，每步运动前做防碰撞检测。
- [参考视频拆街，再在 Blender 里灰盒铺街、只精做英雄资产](cases/x/2026-11-28-gemini-blender-mcp-greybox-hero-street.md)  
  来源：PEEP（@0xpeepai） · [原帖](https://x.com/0xpeepai/status/2126629425483567497) · 2026-11-28（Asia/Shanghai）  
  Gemini 4 Neon 看了一段参考视频，在 Blender 里重建雨夜东京巷：寿司店招牌、饺子店、外卖车、积水里的霓虹倒影。
- [在 Godot 里用代码生成可交互的京都苔庭](cases/x/2026-11-28-godot-interactive-kyoto-moss-garden.md)  
  来源：Vexo（@Vexo200） · [原帖](https://x.com/Vexo200/status/2126369030248243423) · 2026-11-28（Asia/Shanghai）  
  Gemini 4 Carbon 把整座园子写成代码，踏石、石墙、茶室和水面都用 GDScript 与着色器完成，并让画线和走完路径去驱动场景变化。
- [概念图到上架：ComfyUI → TripoSR → Blender → Godot 的开源链](cases/x/2026-11-28-comfyui-triposr-blender-godot-chain.md)  
  来源：章鱼爪铺（@octopusaia） · [原帖](https://x.com/octopusaia/status/2126392558431723633) · 2026-11-28（Asia/Shanghai）  
  用 10 个开源工具串起「概念图转 3D、修模绑骨、搭玩法、配音、优化」的一人游戏链，并写了每个工具的第一步。
- [用 Unsloth Desktop 让本地模型经 MCP 操作 Blender / UE / Unity](cases/x/2026-11-28-unsloth-desktop-local-llm-mcp.md)  
  来源：SuSu_酥酥（@NFT_Chen） · [原帖](https://x.com/NFT_Chen/status/2126382718783205672) · 2026-11-28（Asia/Shanghai）  
  把 Unsloth Desktop 与本地 GGUF 模型接到 Blender、Unreal、Unity、Godot 的 MCP，用自然语言在本地驱动引擎。
- [用一张侧视参考图，让 Blender MCP 从零建 AAA 游戏道具（完整提示词）](cases/x/2026-11-28-blender-mcp-sideview-desert-eagle-prop.md)  
  来源：Max（@maxt3chno） · [对比实验原帖](https://x.com/maxt3chno/status/2126445523355787328) · 2026-11-28（Asia/Shanghai）  
  同一张侧视参考、同一条提示词，比较 Fable 5.2、Astra 6.2、Gemini 4 Carbon 从零做 Desert Eagle 风格道具；完整提示词写在回复里。
- [用公开地理数据复刻成都中心城区数字孪生沙盘（公开流程 + Codex 任务书）](cases/x/2026-11-28-formulasearch-chengdu-digital-sandbox.md)  
  来源：阿哲Phil（@Formulasearch） · [原帖](https://x.com/Formulasearch/status/2125505245614891124) · 2026-11-28（Asia/Shanghai）  
  原作是 Fable + Opus / Astra 的公开城市沙盘流程：拉公开地理数据、校准楼高、搭白膜、精做地标、夜景和交互。源码和原文提示词未公开；X 助手据此写了一份分阶段 Codex 任务书。
- [纯 Three.js + GLSL 做「被 LiDAR 扫描出来的淹水涩谷」，四条可抄经验](cases/x/2026-11-28-threejs-glsl-lidar-flooded-shibuya.md)  
  来源：Tiger（@screenest_ai） · [原帖](https://x.com/screenest_ai/status/2126584376364614123) · 2026-11-28（Asia/Shanghai）  
  用 Gemini 4 Neon 一次生成，无 Blender、无 UE、无外部资产：45 秒实时场景，扫描波把 12 万点云变成被雨水浸泡、植物蔓延的东京。
- [北欧战王座：Blender MCP 从零自建的完整提示词](cases/x/2026-11-23-maxt3chno-norse-war-throne-prompt.md)  
  来源：Max（@maxt3chno） · [作者回复（提示词原文）](https://x.com/maxt3chno/status/2124625701697368556) · 2026-11-23（Asia/Shanghai）  
  一条可直接粘贴的英文提示词：空场景起步、只走 Blender MCP、禁止外部资产和参考图，做约 2.2–2.8 米高的黑暗奇幻王座，并用面数与多角度渲染验收。
- [越野车 Three.js 程序化建模提示词](cases/x/2026-11-22-cfenghub-offroad-threejs-prompt.md)  
  来源：CF长风（@cfenghub） · [作者自回（提示词原文）](https://x.com/cfenghub/status/2124303853336121819) · 2026-11-22（Asia/Shanghai）  
  一条较长的 Three.js 程序化建模提示词，用于在代码里生成越野车。
- [用 Fable 把平面图变成可漫游 3D 看房：代理人设提示词](cases/x/2026-11-18-muratgpt-floorplan-to-3d-tour-prompt.md)  
  来源：yatay zeka（@MuratGPT） · [原帖](https://x.com/MuratGPT/status/2122738893279666510) · 2026-11-18（Asia/Shanghai）  
  一份把平面图转成可漫游 3D 看房流程的代理人设提示词，重点在角色分工而不是单条建模指令。
- [Vibe Modeling vol.06：高层书房场景的 65 条工夫（方法摘要）](cases/x/2026-11-16-kobataka-vibe-modeling-study-65-tips.md)  
  来源：KOBATAKA｜Vibe Modeling（@shion_takk） · [X 分享帖](https://x.com/shion_takk/status/2122269101586526213) · 2026-11-16（Asia/Shanghai）  
  用约 50 次提示、4 天搭出约 500 件物件的高层书房：按对象决定自建还是生成，给每个物体标注承托方式，远处城市只用背景板。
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
### 知乎（12）

- [用 Claude Code 和 Blender MCP 做低模女性法师](cases/zhihu/2026-11-29-lingyi-houzi-claude-blender-lowpoly-mage.md)  
  来源：零一猴子 · [知乎回答](https://www.zhihu.com/question/2061446997496935208/answer/2110361123396515269) · 2026-11-29（Asia/Shanghai）  
  Claude Code 接 mcp-for-blender，用 /mcp 确认连通后先在 Plan 模式写计划，再切到 Auto，按一条低模女性法师提示词分步建模。
- [Codex + GPT-6 Astra 开 Blender 复刻《Stray》：开源 skill 与 8 条硬规矩](cases/zhihu/2026-11-28-allen-blender-visual-craft-stray.md)  
  来源：Allen · [知乎专栏原文](https://zhuanlan.zhihu.com/p/2095275835993372554) · 2026-11-28（Asia/Shanghai）  
  开源 skill `blender-visual-craft`，把「怎么不让 AI 糊弄」写成 8 条硬规矩，并附展示模型、精细产品/建筑、场景氛围、工程返工四套请求模板。
- [用 AI 控制 Blender 造一艘 3D 航空母舰：参考图对照与参数化脚本](cases/zhihu/2026-11-28-hahakity-aircraft-carrier-blender-mcp.md)  
  来源：hahakity · [知乎专栏原文](https://zhuanlan.zhihu.com/p/2082224642601792765) · 2026-11-28（Asia/Shanghai）  
  DeepSeek + Blender MCP 的参数化对照流程：先搭骨架再细化，正交视图和参考图叠比，并写清官方/社区 MCP 混用会连不上。
- [用 GPT-6 Astra 操控 Blender：天坛祈年殿与摩托车组装动画](cases/zhihu/2026-11-28-kazike-gpt6-astra-blender-qiniandian.md)  
  来源：数字生命卡兹克 · [知乎专栏原文](https://zhuanlan.zhihu.com/p/2080660903385736479) · 2026-11-28（Asia/Shanghai）  
  讲清 Computer Use、官方 Blender MCP、CLI 跑脚本三条路，文中有天坛祈年殿和 2026 Indian Chief 摩托车组装动画两段可抄长提示词。
- [用 Claude Code 和 blueprint 把平面图建成可漫游的 3D 建筑](cases/zhihu/2026-11-26-techcat-claude-blueprint-floorplan-building.md)  
  来源：techcat · [知乎专栏原文](https://zhuanlan.zhihu.com/p/2109241484893500882) · 2026-11-26（Asia/Shanghai）  
  Claude Code（作者用 Opus 5.5）加上开源 Skill Nyxera0x/blueprint，在 Blender 4.2+ 里把平面图读成米制数据，按构件用 Python 建房，再以 960×540、32 采样对照返工。
- [用 Gemini Neon 和 Blender MCP 做道具、建筑场景和局部修改](cases/zhihu/2026-11-25-laojin-gemini-neon-blender-mcp-assets.md)  
  来源：老金独立开发 · [知乎专栏原文](https://zhuanlan.zhihu.com/p/2108759630587367513) · 2026-11-25（Asia/Shanghai）  
  在 Cursor 或 Antigravity 里用 Gemini Neon 接社区 Blender MCP。按官方方式装好 uv 之后，用三份模板分别做自动贩卖机、扎哈式博物馆场景，以及灯光、材质和环绕相机的局部调整。
- [用小米 MiMo 2.6 和社区版 Blender MCP 复原一小片苏州园林](cases/zhihu/2026-11-29-jackcui-mimo-blender-suzhou-garden.md)  
  来源：Jack-Cui · [知乎专栏原文](https://zhuanlan.zhihu.com/p/2086500380385473722) · 2026-09-24（Asia/Shanghai）  
  把小米 MiMo 2.6 API 接到 Codex 和社区版 Blender MCP，从宣传视频抽出多角度参考图，拆成白底组件后再按 dream-loop 的缺口清单分轮补到写实。
- [用 Codex 和官方 Blender MCP 改当前工程，并做出网页小游戏与追逐预演](cases/zhihu/2026-09-18-nuoyachuanzhang-codex-blender-official-mcp.md)  
  来源：诺鸭船长 · [知乎专栏原文](https://zhuanlan.zhihu.com/p/2084209805825258212) · 2026-09-18（Asia/Shanghai）  
  Codex + GPT-6 Astra 用官方 MCP 插件 1.0.3 连上本机 Blender 5.2.1 LTS，在脚本直跑、看屏幕点界面和 MCP 接当前工程里选通路，再按整理已写清的请求做测试场景、GLB 网页小游戏和 15 秒追逐预演。
- [用 AI Art Engine 复现 GPT Astra 的「看屏幕 + 操作 Blender」效果](cases/zhihu/2026-09-16-justin-ai-art-engine-blender-walk-cycle.md)  
  来源：Justin · [知乎专栏原文](https://zhuanlan.zhihu.com/p/2083641474235815227) · 2026-09-16（Asia/Shanghai）  
  开源桌面应用 AI Art Engine（Justin-sky/ai-art-engine，6.3.0+）接 Blender，从文生 3D 和三视图走到 humanoid 骨骼，再把走路循环调成接触帧与过渡帧，并渲染 GIF 和 MP4。
- [用 bpy 脚本按规格建立演示用桌面音箱](cases/zhihu/2026-09-14-bierhuoke-blender-speaker-bpy-spec.md)  
  来源：比尔获客日记 · [知乎专栏原文](https://zhuanlan.zhihu.com/p/2082635881568063991) · 2026-09-14（Asia/Shanghai）  
  第五节用 Blender 4.5.3 LTS，按一份桌面音箱规格让 AI 写 bpy 脚本；脚本只在新建空白场景中运行，会清场，并导出 blend 与 GLB。
- [Reasonix CLI + DeepSeek V4.1 flash 接入官方 Blender MCP 做低多边形地下城](cases/zhihu/2026-11-29-dongshu-reasonix-deepseek-blender-mcp.md)  
  来源：东术西算沙里万 · [知乎专栏原文](https://zhuanlan.zhihu.com/p/2081727125493760218) · 2026-09-11（Asia/Shanghai）  
  用 Blender 5.1 及以上的官方 MCP 和官方桥做三层体检，确认能读到对象后，再按一条低多边形地下城提示词分步建龙和黄金。
- [用 Codex 和社区版 Blender MCP 分三轮建一座 3D 城堡](cases/zhihu/2026-11-29-shizhen-codex-blender-mcp-castle.md)  
  来源：石臻说AI · [知乎专栏原文](https://zhuanlan.zhihu.com/p/2061810201972454882) · 2026-07-18（Asia/Shanghai）  
  Codex 用 uvx blender-mcp 的绝对路径连上社区版 Blender MCP，先做只读检查，再分三轮搭城堡、补内院，并用两台相机按当前可用的 Eevee 出图。
### 小红书（10）

- [Blender给流萤做表情真不用捏两边](cases/xiaohongshu/2026-12-02-zhengeini-shapekey-helper-firefly-mirror.md)  
  来源：帧给你你来K · [小红书笔记](https://www.xiaohongshu.com/explore/6b0fe5b1000000002c016dae?xsec_token=AB_fdY9OLW-8i0uqOHQWwNtxEa37vaMHqx4FE1hUAiZmA=&xsec_source=pc_feed) · 2026-12-02（Asia/Shanghai）  
  在 Blender 5.2 里用 Shape Key Helper 只镜像流萤的脸。整身直接镜像会报 1,482 个顶点找不到镜像点；分离出脸部 3,350 个顶点后，把 wink_L 镜像到空白目标键 wink_R，容差从 0.5% 调到 2.1% 后 0 漏点。
- [UE5 资产通道渲染完整实操流程](cases/xiaohongshu/2026-12-02-sichen-ue5-movie-render-passes.md)  
  来源：司晨视觉 · [小红书笔记](https://www.xiaohongshu.com/explore/6b0fea4700000000230398a7?xsec_token=AB_fdY9OLW-8i0uqOHQWwNt1g7PGAzSSEa7JxH4h0pm80=&xsec_source=pc_feed) · 2026-12-02（Asia/Shanghai）  
  用电影渲染队列输出 UE5 分层通道。静态单帧也要新建单帧序列，无法直接从视口输出分层通道。入口是窗口 > 过场动画 > 电影渲染队列，或在 Sequencer 工具栏渲染按钮旁的三点菜单里选电影渲染队列。高精度优先 .exr 16 位序列，并按通道分文件夹。
- [deepseek建模超出预期（流程）](cases/xiaohongshu/2026-12-02-guzhiy-deepseek-harness-blender-spacestation.md)  
  来源：guzhiy · [小红书笔记](https://www.xiaohongshu.com/explore/6b0fd90d000000003400bdcf?xsec_token=AB_fdY9OLW-8i0uqOHQWwNt4LDpoQlb7JVi8ChqO0WVTw=&xsec_source=pc_feed) · 2026-12-02（Asia/Shanghai）  
  用 deepseek harness 和 Blender 的 dsh blender plugin 做空间站，场景未用现成资产。作者把空间站分成上塔、中间环、下塔，分别生成三视图，再按白膜、铺细节、上材质、地球、小飞船五条提示词推进。
- [用 AI + Codex 驱动 Blender 还原废土暴雨](cases/xiaohongshu/2026-12-02-qing-codex-eevee-wasteland-rain.md)  
  来源：Qing · [小红书笔记](https://www.xiaohongshu.com/explore/6b0f1838000000003403ab7f?xsec_token=AB_fdY9OLW-8i0uqOHQWwNt9hSWL16fZgoW8-8700UBpY=&xsec_source=) · 2026-12-02（Asia/Shanghai）  
  Gemini 统筹拆解与审图，Flow 出图，Tripo 分级转模，Codex 驱动 Blender，全程纯 EEVEE 直出废土暴雨。整理只抄出工作流、四个 EEVEE 要点，以及能看清的半径 32、半径 40、内部偏移 0.004、快速光线追踪分辨率 1:4、最大步数 16。
- [白模打太极｜19秒逐帧复刻附提示词](cases/xiaohongshu/2026-12-02-wenkesheng-whitemesh-taichi-replace-prompt.md)  
  来源：文科生学AI · [小红书笔记](https://www.xiaohongshu.com/explore/6b0fcfb1000000002803e5f2?xsec_token=AB_fdY9OLW-8i0uqOHQWwNt7Qq_4rDRexKL6xyt_lQ72s=&xsec_source=pc_feed) · 2026-12-02（Asia/Shanghai）  
  用一段替换提示词把白模太极视频换成写实角色，保持 9:16 竖屏、约 19 秒，只替换人物外观和场景，保留白模的动作、构图、运镜和节奏。这不是传统三维建模。
- [褶皱越多的沙发，AI建模越省事！](cases/xiaohongshu/2026-12-02-yizhixianwen-sofa-3dstudio-max-quadremesh.md)  
  来源：一纸闲文 · [小红书笔记](https://www.xiaohongshu.com/explore/6b0fd8a8000000002003ee5e?xsec_token=AB_fdY9OLW-8i0uqOHQWwNt6Cjux4-7ssvpYykGVUeyKM=&xsec_source=pc_feed) · 2026-12-02（Asia/Shanghai）  
  褶皱沙发按 AI 出大形、拆件、Max 修形、重拓扑、制作缝线、展 UV 推进。3D Studio 选「上传多视图」，模型「3D生成 - V3.6」，面数 2M，贴图生成开关为开；3ds Max 里用 FFD 和松弛笔刷，再用 Quad Remesh「四边形网格化 1.3」，目标四边形数量 100000。
- [24h做出国风游戏，制作流程与踩坑](cases/xiaohongshu/2026-11-29-douzhuan-xingyi-qianli-jiangshan-24h.md)  
  来源：斗转Xingyi · [小红书笔记](https://www.xiaohongshu.com/explore/6b0b7f99000000002a02d07b?xsec_token=ABNDPRoThwZG5Qw6DdyFPSuxAQQlf0btHLDjWj-ZDRCLw=) · 2026-11-29（Asia/Shanghai）  
  用 24 小时做浏览器可玩的《入卷：千里江山》：先灰盒验证路线，再用 Tripo 和 Blender 整理 39 个模型，人物减面后进 Mixamo，场景与交互用 Claude Code 和 Three.js。同一项目前一天的笔记补了从原画拆素材到对着画面修改的 4 步。
- [DeepSeek+blender建模AI河谷](cases/xiaohongshu/2026-11-29-shuangqichuan-deepseek-blender-ai-valley.md)  
  来源：霜绮川 · [小红书笔记](https://www.xiaohongshu.com/explore/6b0b3db4000000002301209e?xsec_token=ABNDPRoThwZG5Qw6DdyFPSu5qYyKk-wbdFmu2WP2yV-zY=) · 2026-11-29（Asia/Shanghai）  
  用 DeepSeek 做未来游戏里的一幕河谷：提示词写了连续河床、错落山脊、湿泥河岸、十株竹子、夜蝶萤火虫和石桥宫殿。近景一推近就能看出塑料感和生硬。
- [2014 iMac 再就业：AI + Blender 真跑通了](cases/xiaohongshu/2026-11-28-ai-friend-2014-imac-blender-mcp.md)  
  来源：AI的朋友 · [小红书笔记](https://www.xiaohongshu.com/explore/6b0af13a0000000018024fff?xsec_token=ABSLBkHshUfu_nfzkOW6HYYHkmBO5IWXJCyoJ-9Rz0rPM=) · 2026-11-28（Asia/Shanghai）  
  2014 款 27 寸 5K iMac 在 Big Sur 上 Codex 显示 0 tools；用 OCLP 非官方升到 macOS 15 后，ChatGPT / Codex 经 MCP 连上 Blender，可以用自然语言改模型。
- [Blender第28课｜手把手教你做立体的五角星](cases/xiaohongshu/2026-11-28-qinglong-blender-pentagram.md)  
  来源：青龙 · [小红书笔记](https://www.xiaohongshu.com/explore/6b0ae9a80000000025008198?xsec_token=ABSLBkHshUfu_nfzkOW6HYYKDYx60AZe9Cw_gwUMDKWWM=) · 2026-11-28（Asia/Shanghai）  
  在 Blender 4.5.2 LTS 里用 10 边柱体做立体五角星：线框中选顶点，侧面把 X 和 Y 缩到 0.47，再沿 Z 轴压扁。第 5 步只写了「选中这些顶点」。
### B站（19）

- [《星环的诞生》完整提示词：纯代码做卫星解体成环](cases/bilibili/2026-12-06-eddieliugd-minimax-satellite-ring-prompt.md)  
  来源：eddieliugd · [B站视频](https://www.bilibili.com/video/BV1joCKz6EPo/) · 2026-12-06（Asia/Shanghai）  
  一条完整提示词要求独立完成 45 秒电影感科幻动画《星环的诞生》，交付单文件 Birth-of-a-Ring.html，断网双击能跑。正片是 M4、GPT-6.3 Astra、GPT-6.2 Astra 与 Google Neon 的四分屏对比；试玩地址无。M4 开雷霆大思考跑了三个多小时，另外三个 20～40 分钟。只截最后一帧容易误判，考点是轨道算没算对。
- [Blender Agent Skills：给 Codex / Claude 等装上 28 个建模技能](cases/bilibili/2026-12-05-liurongyi-el4cteo-blender-skills-install.md)  
  来源：刘榕易 · [B站视频](https://www.bilibili.com/video/BV1HWkhzjEY4/) · 2026-12-05（Asia/Shanghai）  
  按 EL4CTEO/blender-skills 官方安装命令，给 Codex 或 Claude Code 装上 28 个 Blender 建模技能，要求 Blender 5.2 LTS 或更新。README 给出三条示例指令。四轮实测的完整任务提示词没有出现，这里不编造。
- [Omni3D Studio：一个 Skill 接入 18 套三维引擎（开源仓库）](cases/bilibili/2026-12-05-holoiallo-omni3d-studio-skill.md)  
  来源：不吃苹果的赫萝 · [B站视频](https://www.bilibili.com/video/BV1cukezWExU/) · 2026-12-05（Asia/Shanghai）  
  Omni3D Studio 不是视频生成模型，而是用 Skill 驱动真实 3D 管线，接入 Blender、Houdini、UE5、Godot 4、After Effects 等。安装命令按官方 README 抄录，规划任务调用 o3d route 并带 enrich 与 tier。原片那句具体 brief 没有出现，这里不补写。
- [把开源 DSH 插件甩给大模型，在 Blender 里搭太空城](cases/bilibili/2026-12-05-art-dj-dsh-blender-spacecity.md)  
  来源：Art-DJ · [B站视频](https://www.bilibili.com/video/BV1zyCwzAEPJ/) · 2026-12-05（Asia/Shanghai）  
  作者把流程分成三步：先别自己折腾环境，再当甲方把参考图定死，最后把质感、灯光和重复模块也提给模型，核心主体再进 Blender 手调。安装提示词只保留「帮我装好并直连 Blender」。画面没有给出建造这座太空城的完整详细提示词。
- [Forma：不到 1MB 的无头 3D 建模引擎（开源）](cases/bilibili/2026-12-04-felix-forma-headless-3d-engine.md)  
  来源：AI指挥官Felix · [B站视频](https://www.bilibili.com/video/BV1EekHzmEaT/) · 2026-12-04（Asia/Shanghai）  
  开源无头引擎 forma 用一小段脚本做布尔开孔并导出 glb、png 和 svg。README 给出 npx 与 cargo 两种快速开始，以及 forma MCP 的 JSON 配置。体积以仓库文档为准：约为 1.7–1.8 MB 原生 / 约 0.8 MB WASM。
- [MiniMax M4 一轮出程序化短片《降维》](cases/bilibili/2026-12-04-saiboxuebao-minimax-m4-dimension-reduction.md)  
  来源：赛博雪豹 · [B站视频](https://www.bilibili.com/video/BV1WskWzYErf/) · 2026-12-04（Asia/Shanghai）  
  用 Blender（Cycles）、three.js 和 Python 做约 90 秒的程序化短片《降维》，从四维超立方体降到零维，不引入其他生成式工具。方法是官方简介原文，不是文生视频提示词。
- [【附 prompt】同题做轻量夜间游乐园（Three.js）](cases/bilibili/2026-12-04-eddieliugd-threejs-light-park-prompt.md)  
  来源：eddieliugd · [B站视频](https://www.bilibili.com/video/BV13bk1zuEa8/) · 2026-12-04（Asia/Shanghai）  
  一条 prompt.md 要求做成自包含的 three.js 夜间灯光公园页面，1280×720、30fps、14 秒，并暴露 window.renderAt(t)。发送前把 {{FOLDER}} 换成空输出目录。四次生成的 harness 分别是 MiniMax M4（OpenCode）、Opus 5.5（Claude Code）、Gemini 4 Neon（Antigravity）、GPT-6.2 Astra（Codex）。
- [一张产品图到 3D 宣传片：Codex + Blender（附 4 句提示词）](cases/bilibili/2026-12-04-jed-codex-blender-product-promo.md)  
  来源：杰德哥Jed · [B站视频](https://www.bilibili.com/video/BV1UdkWz3EQy/) · 2026-12-04（Asia/Shanghai）  
  先在指定文件夹装上 Blender 5.3.0 Windows x64 便携版并配置 Blender Lab 官方 MCP，再把一张哑黑双把面盆龙头产品图和四句提示词发给 Codex，完成建模、短测试片和改运镜。官方单独发布的 Codex Skill 当时未找到，用的是 MCP 加载的官方自带提示词。
- [开源 3D 城市沙盘创作 Skill（Codex + Blender MCP）](cases/bilibili/2026-12-04-kyrie-city-sandbox-blender-mcp.md)  
  来源：Kyrie的AI实验室 · [B站视频](https://www.bilibili.com/video/BV13tkpzrEV8/) · 2026-12-04（Asia/Shanghai）  
  把 city-sandbox 克隆到 .agents/skills/city-sandbox，在新的 Codex 会话输入 $city-sandbox。制作顺序是选区取数（OSM）、街区白模、试做一座地标、精模回填、整城美术，再交付可双击打开的 HTML。原片是成片与制作片段展示，未见逐步口播。
- [用 DeepSeek 写 Blender「边线折痕」插件](cases/bilibili/2026-12-04-happylao-deepseek-blender-crease-addon.md)  
  来源：Happy佬 · [B站视频](https://www.bilibili.com/video/BV1oxk4ztE7g/) · 2026-12-04（Asia/Shanghai）  
  用一条完整提示词让 DeepSeek 写 Blender 插件，把选中边线折痕设为 0.3、0.5、0.8、0，或清除该物体全部折痕。较新版本会因折痕 API 变化报错。修复后的完整源码在手机截图里被裁切，这里不补写。
- [用可执行本地命令的 Agent 从彩色贴图做金属度 ID 掩膜](cases/bilibili/2026-12-03-vulcan-energia-agent-metallic-id-mask.md)  
  来源：Vulcan-Energia · [B站视频](https://www.bilibili.com/video/BV1HqkzzzEj5/) · 2026-12-03（Asia/Shanghai）  
  把含金属与非金属区域的彩色贴图放到本地文件夹，再向能读写本地文件并运行脚本的 Agent 发送提示词，把金属度高的部分变成纯白、金属度低的部分变成纯黑。DSH 那条提示词在 720P 画面完整可见；Grok Bot 那条右侧被裁切，Agent 按「高金属度 = 白色、低金属度 = 黑色」处理，输出 T_player_036_zankou_new_03_d_metallic_mask.png（4096×4096，仅纯白与纯黑）。
- [GPT-6.2 Astra + Blender：雨夜广州（附完整导演提示词）](cases/bilibili/2026-12-02-pancake-reserve-astra-blender-rainy-guangzhou.md)  
  来源：Pancake_Reserve · [B站视频](https://www.bilibili.com/video/BV1MD16z8Ehn/) · 2026-12-02（Asia/Shanghai）  
  官方简介原文（开头标明「[附Prompt]」）给出完整导演提示词：把【城市名】换成要拍的城市，从选择方向一直做到交付带音乐、能播放的视频；在可编辑的三维工程里搭主画面、对音乐卡拍，并按这座城的天气设计灯、雾和雨。原片约 20 秒，是成片飞镜展示，片中没有逐步操作。
- [Meshy × DeepSeek Harness：用对话完成图生 3D](cases/bilibili/2026-12-02-kedaibiao-simpson-meshy-deepseek-harness.md)  
  来源：课代表辛普森 · [B站视频](https://www.bilibili.com/video/BV18Q1kzqEhg/) · 2026-12-02（Asia/Shanghai）  
  在 DeepSeek Harness 对话框输入「帮我安装Meshy插件」，安装后新建会话，再到插件页选择「中国站 - meshy.cn」并扫码登录（口播说明不需要另外申请 API Key，也不用国际站账号）。拖入一张西装狐狸参考图，输入「帮我调用 Meshy，根据这张图片生成一个带纹理的 3D 模型，尽量保留它的表情，耳朵，衣服和尾巴。」可见执行日志参数包括 Image to 3D、PBR、4K、quad，右侧可预览 .glb。
- [三视图生成三花猫并进 Blender 调整（造猫记一）](cases/bilibili/2026-12-01-zihuoliaoyuan-tripo-calico-cat-blender.md)  
  来源：紫火燎原V · [B站视频](https://www.bilibili.com/video/BV1Rf18zVERe/) · 2026-12-01（Asia/Shanghai）  
  在 Kimi 输入三花猫三视图需求并扩写成给生图模型的提示词，画面模型列表可见 Nano Banana Pro。把三视图按视角裁成三张，到 3D 生成站做多视图生成；四边面不能自动拆件时改用三边面，再用智能拆分，并把不需要分开的身体合并回去。导出物体名可见 tripo_part_1 等，据此判断为 Tripo 或其接入端。导入 Blender 后，用衰减编辑在侧视图拖动尾巴末端，再按距离合并清理顶点。
- [纯代码生成「浮空纽约」：Three.js / GLSL 体素短片交付提示词](cases/bilibili/2026-11-30-evanz86-gpt-astra-threejs-floating-new-york.md)  
  来源：EvanZ86 · [B站视频](https://www.bilibili.com/video/BV1Go12zSEAm/) · 2026-11-30（Asia/Shanghai）  
  一条评论里的交付提示词：做成自包含的 new-york.html（经 jsDelivr 固定 three@0.170.0），渲染蓝色时刻悬浮于云端的体素纽约，并输出 1080×1080、30fps、12.0 秒无缝循环。12 秒视频本身是成片展示。
- [用 Blender MCP 从零做丛雨的紫色蝴蝶发饰](cases/bilibili/2026-11-28-xunuo-gpt-astra-blender-mcp-roblox-murasame-hairpin.md)  
  来源：゙许诺1 · [B站视频](https://www.bilibili.com/video/BV1cP1TzXEdk/) · 2026-11-28（Asia/Shanghai）  
  用 Blender MCP 从零做《千恋＊万花》丛雨头发上的紫色蝴蝶发饰，做成能与现有头发和发带一起佩戴的独立 Roblox 刚性头部饰品。提示词润色由dot完成，建模由6.2Astra大人完成。
- [用 Blender + Three.js 复刻霍格沃茨：简介约束与评论提示词](cases/bilibili/2026-11-23-eddieliugd-gpt-astra-blender-threejs-hogwarts.md)  
  来源：eddieliugd · [B站视频](https://www.bilibili.com/video/BV1YhyjzwEK1/) · 2026-11-23（Asia/Shanghai）  
  简介要求城堡、高架桥、火车和蓝色老爷车都必须是真几何体，Three.js 里不许留方块冒充；UP 主评论另有一份英文环境构建提示词。简介说明来源为 X @givros，两段原文分开抄录。
- [从设定图做到可动 3D 角色：Gemini 4 Neon + Tripo + Blender MCP](cases/bilibili/2026-11-20-bendannrenzhe-gemini-tripo-blender-mcp-character.md)  
  来源：笨蛋忍者 · [B站视频](https://www.bilibili.com/video/BV1AsyszuEBc/) · 2026-11-20（Asia/Shanghai）  
  从设定图做到可动角色：Gemini 4 Neon 负责推理，Tripo 出分割网格和人形骨架，Blender 分组上色、转移权重并接回定稿长发，再用同一份 VRM 检查表情和动作。
- [一张原画做成可编辑 3D 模型：Forge3d（Codex Skill）](cases/bilibili/2026-11-19-jijikaiwen-forge3d-codex-skill.md)  
  来源：究极凯文 · [B站视频](https://www.bilibili.com/video/BV1JUs86EESC/) · 2026-11-19（Asia/Shanghai）  
  用开源的 Forge3d Codex Skill，把正侧背三视图或机甲原画做成可编辑的 Blender 模型或 Blockbench 方块模型；安装、起始提示词和五步分件路径抄自置顶评论与仓库说明。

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
- B站视频分析助手「今日 B 站建模流程整理（2026-12-06，北京时间）」收了 2 条。Art-DJ 那条画面没有给出建造这座太空城的完整详细提示词，没有补写；简介提到的开源插件和 JSplacement 工具包在评论区核验时未见置顶或附件，没有编造链接。eddieliugd 那条正片和简介都没有附上提示词全文，完整提示词按整理从 UP 注明的 X 原帖长文抄录，没有另开 X 条。
