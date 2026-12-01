# 配图出处清单

本目录 `images/` 中的静帧全部截取自 Arthur Tasquin 官方 YouTube 成片，供 `README.md` 图解对照。不包含小红书再上传版本。文件按指南阅读顺序编号；`cover.jpg` 为第二集官方缩略图。

导出时做了裁切（去掉与内容无关的编辑器边栏、黑板留白等）和缩放（长边通常约 1080–1280 px，JPEG，单张小于约 800 KB）。未改画面内容，未添加我们自己的放大框或文字。第二集 00:09:18 一帧里的测光读数放大条，是原片中讲师加上的。

| 文件名 | 源视频 | 时间码 | 画面内容 | 原始帧 / 提取来源 |
| --- | --- | --- | --- | --- |
| `cover.jpg` | 第二集官方缩略图 | — | 官方标题卡：「Part 02: The PBL Workflow / Realistic and Physical Lighting in UE5」，背景为巷道夜景与暖光 | `part2-youtube/official-youtube-thumbnail-maxres.jpg`（1280×720） |
| `01-tokyo-alley-lighting-look.jpg` | 第二集 | 00:00:30 | 开场完成图：东京巷道屋顶与暖色光照，用来展示「调完是什么效果」 | `part2-youtube/frames/00-00-30_intro-later.png` |
| `02-four-lighting-units.jpg` | 第一集 | 00:06:24 | 四个光度单位总结表（名称、单位、参数、换算、现实用途、在 Unreal 中的用途） | `part1-youtube/frames/00-06-24_only-three-units.png`，裁切到表格 |
| `03-candela-lumen-beam.jpg` | 第一集 | 00:04:42 | 两束光的示意图，用来区分计入扩散角的 candela 与表示总光量的 lumen | `part1-youtube/frames/00-04-42_lumen-bulbs.png`（文件名来自抽帧标注；画面实际是光束对比） |
| `04-pbl-database-plugin.jpg` | 第二集 | 00:02:12 | PBL Database 插件窗口：Natural 页签，lux + Outdoors，Clear Sky / Early Morning，VALUE–MIN–MAX 与 EV100，页脚 Version 1.1 | 从 `part2-the-pbl-workflow.mp4` 于 00:02:12 提取后，裁切到插件窗口 |
| `05-extend-luminance-range.jpg` | 第二集 | 00:03:35 | 讲师打开的 Epic Auto Exposure 文档：Extend Default Luminance Range for EV100，以及开启前后的设置对比 | `part2-youtube/frames/00-03-35_project-settings-mid.png`，裁切到文档正文 |
| `06-hdr-viewmode-meters.jpg` | 第一集 | 00:08:48 | HDR (Histogram) EV100 视图：风景中的大球、Illuminance / Luminance 测光标签、下方直方图 | `part1-youtube/frames/00-08-48_calibration-squares.png`，裁切到视口与直方图 |
| `07-store-greyball-sampling.jpg` | 第二集 | 00:09:18 | 便利店场景中的 `PBL_GreyBall`，HDR Viewmode 测光，以及原片中讲师放大的 Illuminance 读数 | 从 `part2-the-pbl-workflow.mp4` 于 00:09:18 提取；保留视口与原片放大条 |
| `08-study01-morning-window.jpg` | 第二集 | 00:17:10 | Lighting Study 01 完成效果：清晨侧窗暖光打在室内灶台上（电影机信箱构图） | `part2-youtube/frames/00-17-10_ls01-end.png`，裁切到摄影机视口画面 |
| `09-study02-sunny-afternoon.jpg` | 第二集 | 00:20:40 | Lighting Study 02：晴朗午后，从街面抬头看建筑与明亮天空 | 从 `part2-the-pbl-workflow.mp4` 于 00:20:40 提取，裁切到摄影机视口画面 |
| `10-study03-sunset-alley.jpg` | 第二集 | 00:20:59 | Lighting Study 03 气氛：多云日落，阳光打在巷道立面上（较干净的完成镜头） | `part2-youtube/frames/scene-extra/00-20-59.542_scene-extra.png` |
| `11-study04-photo-reference.jpg` | 第二集 | 00:25:00 | Lighting Study 04 的出发点：讲师在日本拍摄的 RAW 照片，硬边阴影切过巷道 | `part2-youtube/frames/00-25-00_ls04-setup.png`，裁切到照片本身 |
| `12-study04-engine-match.jpg` | 第二集 | 00:26:22 | Lighting Study 04 引擎内状态：侧街路面上的硬边阳光与重阴影、绿色出租车 | 从 `part2-the-pbl-workflow.mp4` 于 00:26:22 提取，裁切到视口画面 |

源视频本地文件（不纳入本指南目录，也不应检入 GitHub 预览媒体库）：

- 第一集：`part1-youtube/part1-realistic-and-physical-lighting-in-ue5.mp4`（1920×1080，约 15:52）  
  https://www.youtube.com/watch?v=JoxgvwNFc8g
- 第二集：`part2-youtube/part2-the-pbl-workflow.mp4`（1920×1080，约 28:39）  
  https://www.youtube.com/watch?v=GsE0mDtxtiQ

官方章节备查：

- 第一集：00:00 Intro；01:00 Lighting Studies；02:53 What is PBL ?；07:00 Building a Database；10:41 Developing a Tool；13:50 Outro
- 第二集：00:00 Intro；01:19 PBL Database；03:10 Project Settings；04:30 HDR Viewmode；10:39 Unreal’s limitations；13:52 Lighting Study 01；17:23 Lighting Study 02；20:47 Lighting Study 03；24:42 Lighting Study 04；27:02 Conclusion

说明：第二集里便利店荧光灯校准出现在 HDR Viewmode 章节（约 00:05:24–00:10:07），不是 Lighting Study 01。Study 01 是清晨侧窗自然光。早期抽帧备注里曾把二者弄反，本清单与 `README.md` 已按官方章节和口述纠正。
