# 视觉风格与流式手绘动画系统规范 (Visual Styles & Stream Animator)

## 1. 11+1 视觉风格库架构

工作流支持 11 种动态流式手绘白板解说风格与 1 种经典商务图表风格（配置位于 `config/visual-styles.json`，由 `lib/visual-style-factory.mjs` 统一调度）：

| 序号 | 风格 ID | 中文名称 | 类型 | 底色 (CanvasHex) | 核心视觉特征与适用场景 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 1 | `minimal-whiteboard` | 极简粗线简笔白板风 | `handdrawn` | `#F6F1E3` | 粗黑马克笔线稿、极度克制点缀色、高信噪比白板教学 |
| 2 | `business-doodle` | 极简商务涂鸦风 | `handdrawn` | `#FDFBF7` | 商务蓝+活力橙、手绘坐标轴/漏斗/天平、财务与成本分析 |
| 3 | `warm-pencil` | 暖米黄素描白板风 | `handdrawn` | `#F5EFEB` | 暖调石墨铅笔触感、柔和复古素描、沉浸式知识科普 |
| 4 | `guofeng-flat` | 粗线扁平国风卡通 | `handdrawn` | `#FAF4ED` | 东方朱红+黛蓝、黑墨粗轮廓、传统网点运营与故事案例 |
| 5 | `viral-pop` | 爆款高热吸睛风 | `handdrawn` | `#FFFDF0` | 高饱和度荧光黄+暖橙、粗黑描边、强烈情绪反差与网感爆款 |
| 6 | `black-gold-tech` | 黑金科技发布会风 | `handdrawn` | `#1E1F22` | 深灰黑底、香槟金+银白冷光、系统架构与 AI 自动化 |
| 7 | `healing-journal` | 清新治愈手账风 | `handdrawn` | `#F9F8F3` | 莫兰迪低饱和色、柔和手账笔触、团队管理与日常交接 |
| 8 | `retro-collage` | 复古报纸拼贴风 | `handdrawn` | `#EFE8D8` | 粗糙新闻纸网点、复古印章、行业历史与标杆案例复盘 |
| 9 | `paper-metaphor` | 纸感隐喻拼贴风 | `handdrawn` | `#F6EFE6` | 剪纸质感、强隐喻符号（天平/锁扣/漏斗）、底层逻辑与认知破局 |
| 10 | `clay-3d` | 3D黏土趣味风 | `handdrawn` | `#F2ECE4` | 定格动画质感、圆润体块、具象操作小场景 |
| 11 | `cyber-neon` | 赛博霓虹漫画风 | `handdrawn` | `#1A1A26` | 极夜背景、青蓝+品红荧光光效、未来场景与智能 Agent |
| 12 | `original-chart` | 经典商务图表风 | `chart` | `#181D28` | 结构化 Canvas/HTML 图表、科技数据卡片、精确数值看板 |

---

## 2. 调度策略 (`VisualEngine`)

在 `config/pipeline.json` 的 `middleVisuals.visualEngine` 中配置：
- `"random"`（默认）：按权重在 11 种手绘风格（85%）与经典图表风格（15%）中随机选择，保持短视频视觉多样性；
- `"semantic"`：根据脚本关键词与系列类型进行语义自动路由（如价格/成本 $\to$ 商务涂鸦；AI/算法 $\to$ 黑金科技；反常识 $\to$ 纸感隐喻；快递现场 $\to$ 极简白板）；
- 指定风格 ID（如 `"paper-metaphor"`）：锁定全流程采用指定风格。

---

## 3. 中文重点词防乱码机制 (`add_key_text.py`)

- **原则**：文生图（AI生图）严禁直接生成汉字，由生图引擎生成 100% 纯净无字底图。
- **排版引擎**：`lib/stream-animator/add_key_text.py` 在顶部安全区（`Top: 140px ~ 380px`）通过 PIL 渲染系统 CJK 矢量字体（STHeiti / PingFang），带四角自动测光和对比度阴影保护，彻底杜绝 AI 汉字畸变乱码。

---

## 4. 流式笔迹与轮廓扫掠 (`stream_render.py`)

- **阶段时序分配**：
  - **Ink (墨线骨架)**：占总时长 45%~50%，笔尖连续滑行绘制黑白线稿；
  - **Contour-Wipe (轮廓感知扫掠添彩)**：占总时长 25%~30%，色彩顺轮廓平滑填充；
  - **Gaze (凝视停留)**：占总时长 20%~25%，完整画面清晰展示供观众理解吸收。
- **换笔停顿 (`pause_mode`)**：换笔时自适应微冻结 7 帧，呈现自然写画节奏。

---

## 5. 画中画圆形解说头像契约 (`compositeMiddleWithPipAvatar`)

- **位置与规格**：
  - 放置于屏幕右上角 `(X: 740, Y: 140)`，直径 $280\times 280$；
  - 外圈叠加精致发光装饰环（`circle_border.png`，尺寸 $290\times 290$，坐标 `X: 735, Y: 135`）；
- **母带面部精准裁剪规范**：
  - 母带视场裁剪中心：**$(X: 432, Y: 615)$**；
  - 裁剪尺寸：**$520\times 520$**（舒适胸像视场，头部占比约 55%~60%，发际线上方留白，露双肩与衣领）；
  - 缩放至 $280\times 280$ 后通过 `circle_mask.png` 进行 Alpha 合成；
  - 与母带解说音频 100% 毫秒级口型对齐。
