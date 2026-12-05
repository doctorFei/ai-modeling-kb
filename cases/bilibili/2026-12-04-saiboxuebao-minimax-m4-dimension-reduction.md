---
title: MiniMax M4 一轮出程序化短片《降维》
source_url: https://www.bilibili.com/video/BV1WskWzYErf/
source_label: B站视频
author: 赛博雪豹
published: '2026-12-04'
collected: '2026-12-05'
collected_from: B站视频分析助手「今日 B 站建模流程整理（2026-12-05）」第 5 条
summary: 用 Blender（Cycles）、three.js 和 Python 做约 90 秒的程序化短片《降维》，从四维超立方体降到零维，不引入其他生成式工具。方法是官方简介原文，不是文生视频提示词。
use_cases: 按简介里的目标、八级实现、渲染后期和已知坑，只用 Blender（Cycles）、three.js 与 Python 制作程序化短片《降维》。
tags:
- Blender
- Three.js
- 程序化
- 提示词
group: bilibili
slug: 2026-12-04-saiboxuebao-minimax-m4-dimension-reduction
timezone: Asia/Shanghai
---

# MiniMax M4 一轮出程序化短片《降维》

**一句话要点：** 用 Blender（Cycles）、three.js 和 Python 做约 90 秒的程序化短片《降维》，从四维超立方体降到零维，不引入其他生成式工具。方法是官方简介原文，不是文生视频提示词。

## 来源信息

- **来源链接：** [B站视频](https://www.bilibili.com/video/BV1WskWzYErf/)
- **作者：** 赛博雪豹
- **发布日期：** 2026-12-04（Asia/Shanghai）
- **收录日期：** 2026-12-05（Asia/Shanghai）
- **收录来自：** B站视频分析助手「今日 B 站建模流程整理（2026-12-05）」第 5 条
- **适用场景：** 按简介里的目标、八级实现、渲染后期和已知坑，只用 Blender（Cycles）、three.js 与 Python 制作程序化短片《降维》。
- **标签：** `Blender` · `Three.js` · `程序化` · `提示词`

## 版权与出处

本文整理自作者的公开内容，仅供学习与参考，**不是本仓库作者的原创作品**。转载、改编或商用请遵守原作者和平台的许可；完整原文以源链接为准。外部资源的许可以简介原文中的说明为准。

## 可复制的提示词或关键步骤

B站视频分析助手的整理写明：视频标题为「minimax m4一轮出测试影片《降维》」。1 分 31 秒，2026-12-04 12:41（北京时间）发布。这条发布在昨日例行窗口之前，昨天所用关键词没有覆盖到，这次作为当天整理的补录。原片是成片展示，评论区没有再贴提示词。可复用方法来自官方简介原文。工具限定为 Blender（Cycles）+ three.js + Python，不要把这段当成普通文生视频提示词，也不要引入整理未写的生成式工具。

简介原文：

```text
【目标】
制作程序化动画短片《降维》，约 90 秒，1920×1080，24fps，H.264 + AAC 立体声 48 kHz。
从四维超立方体一路降到零维，共八级：四维 → 写实 → 日式动漫 → 油画（梵高《星月夜》画风）→ 卡通简笔画线稿 → 骨架（火柴鸟）→ 点 → 归零留白。
全程三轴读数（空间 / 色彩 / 时间）同步归零。不用人物。

【工具限定】
只用 Blender（Cycles）+ three.js + Python（numpy / Pillow / OpenCV），不引入其他生成式工具。
视频 1080p 即可，不要更高（机器带不动）。HDRI 用 8k，不用 16k / 24k。

【主体】
丹顶鹤，逆光剪影，以滑翔为主、慢扑翼。
程序化建模：躯干放样、覆羽膜、18 片次级飞羽 + 10 片初级飞羽叠瓦排列、拖曳双腿、11 根骨骼；
导出表面采样点、关节与 GLB 供后期使用。

【时间与数据】
- 用一个 timeline 模块作为唯一时间来源：级别边界、相机路径、HDRI 参数都写在里面；
 Blender 与 three.js 共用导出的 timeline.json。
- 相机路径：后侧方推近 10.5 → 7.5 m，俯仰 −0.6° → −1.0°，高度 0.25 → 0.35 m。

【各级实现】
1. 四维：鸟群分布在超立方体的 16 顶点 / 32 棱 / 24 面上，three.js 渲染鸟群 + 光带 + 镜面倒影。
  四维旋转前 12 秒匀速，12–14.5 秒减速到停；13–15 秒 w 塌缩；15–16 秒鸟落到鹤的表面采样点并融入。
  不要星芒。
2. 写实：照片级。真实拍摄的 HDRI（PolyHaven kloppenheim_06_puresky，8k，CC0）
  + 真实 DEM 远山（AWS Terrarium 瓦片，zoom 12）+ 极坐标镜面；机位由 DEM 搜索得出。
3. 动漫：对写实底片做 Python 滤镜（色阶硬化等）。
4. 油画：梵高画风。流场 = 边缘方向 + 旋涡（势函数旋度）；按亮度映射蓝色梯度；
  太阳、倒影周围与地平线带混入暖色；保留鹤的暗部轮廓；笔触逐笔显现。
5. 线稿：白纸 + 简笔画，用 three.js 出的鹤轮廓遮罩 + DEM 山脊线。
6. 骨架：火柴鸟，用关节数据。
7. 点 → 归零留白。

【渲染与后期】
- 写实底片分天空与鹤两套；动漫段（底片 818–1488）隔帧渲染，模拟"一拍二"，取帧上限钳到 1488。
- 合成、读数 HUD、编码、配乐都用 Python。
- 编码用 imageio_ffmpeg 自带的 ffmpeg（系统 PATH 里没有 ffmpeg）。

【配乐】
numpy 合成。级别之间两秒交叉淡化，全程平滑包络，不要突兀的一惊一乍
（50 ms 能量窗的最大跳变控制在 0.06 左右）。

【验收与交付】
- 每一级渲完抽帧看图验收；成片核对流信息并做一次完整解码校验。
- 交付：成片 mp4 + 一张 4:3 封面（1600×1200）。
- 中间帧在成片验收后清理（走回收站，可恢复）。

【已知坑】
- 长渲染用后台直接跑 blender.exe -b，不要依赖 Blender MCP 的作业层
 （曾多次"进程被外部杀掉"且不给原因）。
- 作业层会把输出目录追加进 sys.argv，argparse 用 parse_known_args。
- Windows 多进程 spawn 下子进程会重置模块级输出目录，输出路径要按任务传参。
- 相机 clip_end 默认 100 m 会裁掉远山和远处镜面，设成 500000。
- 镜面不要用单个超大四边形（对角线会漏光），用极坐标网格并补中心圆盘。
- cv2.xphoto 不存在；cv2.medianBlur 不支持 float32。
- 不要覆盖工作区里别的项目的同名脚本。

【外部资源（都无需凭据）】
- PolyHaven：https://api.polyhaven.com/assets?t=hdris&c=sunrise-sunset
 文件：https://api.polyhaven.com/files/\<id\>
- AWS Terrarium 瓦片：https://s3.amazonaws.com/elevation-tiles-prod/terrarium/12/\<x\>/\<y\>.png
```

## 备注

- 这条是当天整理对昨天漏检的补录，发布日仍是 2026-12-04，收录日是 2026-12-05。
- 简介原文按整理逐字放入代码块，含原有换行和缩进。外部资源占位符保留整理 Markdown 源里的反斜杠转义，没有改写成未转义的尖括号。
- 工具限定只有 Blender（Cycles）、three.js 和 Python（numpy / Pillow / OpenCV）。没有引入整理未写的生成式工具，也没有把这段改写成文生视频提示词。
- 视频可免费观看，整理写明未见付费墙。
