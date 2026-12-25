# Live Wrapped Skill · 年度演出总结 Agent Skill

**Spotify Wrapped 2026 Thermal Aesthetic × 3D Liquid Soundwave Globe** — Turn scattered concert tickets into a single-file, zero-dependency, offline-ready interactive Story HTML + `1080×1920` shareable poster.

> 把散落在大麦、猫眼、秀动、Ticketmaster 和相册里的门票截图与现场照，用 **WebGL 液态热成像等高线 + 得意黑/Archivo Black 海报字体 + 抽象纯直线声波 3D 液态地球仪** 一键变成极简、可交互、可换肤、可导出 9:16 高清海报的年度现场档案。

![Live Wrapped Preview](./docs/preview.png)

👉 **在线试玩 Live Demo**：[打开 2025–2026 互动年报 Demo](https://shawnxyxy.github.io/live-wrapped-skill/examples/demo-2026-live-wrapped.html)（无需下载，手机或电脑浏览器直接滑动体验、拖拽旋转 3D 地球）

MIT License · 兼容 **Claude Code / Antigravity / Cursor / Codex / OpenClaw**

---

## ✨ 核心亮点

- **WebGL Spotify 2026 热成像等高线引擎**：原生 GLSL Fragment Shader 实时渲染液态热成像地形色带、棱镜等高线与电影胶片颗粒（内置 `PRISM` / `CORAL` / `ICE LIME` / `LAVENDER` 四套配色），极简杂志级编辑排版，克制留白、无多余界面干扰。
- **内嵌开源海报字体（离线生效）**：打包 **得意黑 Smiley Sans**（紧凑斜体中文）+ **Archivo Black** + **Syne 800**，网页预览与 `1080×1920` Canvas 导出海报保持一致张力。
- **王炸 · WebGL 热成像声波 3D 液态地球仪（第 3 页）**：
  - 48 条纯水平直线的发光声波条勾勒抽象大陆轮廓（基于 `earth-topology.jpg` + `earth-night.jpg` 离线生成，无杂乱海洋线、无多余航线），与全站 Spotify 2026 PRISM 视觉深度统一：极暗热成像等高线暗场、**电光蓝/紫罗兰/玫红**静默大陆叠加 **60fps 交叉液态呼吸波纹**，演出城市向外点亮 **玫红/橘橙/酸柠黄** 声浪涟漪。
  - 按演出区域自动分桶居中默认视野（东亚/东南亚/欧美/大洋洲等），支持演出照片与地名错峰弹性弹出、全缩放级别自动防重叠排版 + 细白星标牵引线、4 档平滑缩放、酸柠黄聚合数字角标（点击自动拆分为精准场馆）与左上角艺人/年份筛选 `FlyTo`。
- **纯离线隐私优先 · 用户自传照片 + 城市缩写兜底**：
  - **不调用任何外部音乐平台 API**，无联网超时、无错配风险、无肖像版权隐患，构建与打开完全离线。
  - 电子纪念票与现场照自动裁掉状态栏与 App 边框（`coverCrop`）；白底订单截图或无图条目（`coverMode: "poster"`）自动回退为暗黑瑞士排版**城市缩写封面**（`GZ` / `HK` / `SH` / `BJ`），点击详情与灯箱仍保留**完整真实订单截图**作为凭证。
- **7 页全出血海报 Story + 每页一键存图 + 观演小票彩蛋**：包含开场第一场、超大滚屏战绩 + 热敏纸观演小票、3D 热成像声波地球仪、3D 倾斜全息收藏卡、斜贴票根拼贴墙、几何图腾现场人格 +「年度书名」、4 皮肤终页（按观演场次自动聚合 **Top 5 年度现场艺人榜**）；**全部 7 页**均支持一键导出原生 WebGL/Canvas `1080×1920` 高清 9:16 PNG 海报（第 1～6 页右上角磨砂「保存」胶囊，第 7 页底部极简色盘 +「保存海报」底栏）。
- **智能跨年自适应**：同一年自动生成 `2026 LIVE WRAPPED`；混有多年票根自动保留全部记录并切换为 `2025–2026 LIVE WRAPPED`（支持地球仪按年份筛选）。

---

## 🚀 3 步使用 / Quick Start

1. 安装 Skill 到你的 Agent：

```bash
# 方式 A：CLI 一键安装
npx skills add Shawnxyxy/live-wrapped-skill

# 方式 B：克隆仓库手动复制 Skill
git clone https://github.com/Shawnxyxy/live-wrapped-skill.git
cd live-wrapped-skill
cp -r skills/live-wrapped ~/.claude/skills/   # Claude Code
cp -r skills/live-wrapped ~/.agents/skills/   # Antigravity / Universal
```

2. 直接把门票截图 / 实体票照片 / 现场照 / 文字清单发给 Agent，说：**「帮我做我的演出年度总结 Live Wrapped」**。
3. 双击生成的单文件 HTML 离线翻页、拖拽缩放 3D 声波地球仪，**任意一页**都能一键保存 `1080×1920` 高清 9:16 PNG 图片（第 7 页支持切换 4 套皮肤），直接发小红书 `#REDSkill` / 朋友圈。

> 💡 也可以一句话泛化为**年度旅行 / 观影 / 球赛 / 探店 Wrapped**，数据结构通用，详见 [schema.md](./skills/live-wrapped/references/schema.md)。

## 🛠️ 手动构建 / CLI Build

```bash
python3 skills/live-wrapped/scripts/build.py \
  --data examples/demo-data.json \
  --output examples/demo-2026-live-wrapped.html
```

---

## 📂 目录结构

```text
live-wrapped-skill/
├── README.md
├── LICENSE
├── docs/
│   └── preview.png                    # README 首屏横排四联高清预览图
├── examples/
│   ├── assets/                        # 脱敏示例票根图（演示 coverMode 与 coverCrop）
│   ├── demo-data.json                 # 含 2 张示例票根 + 5 场真实场馆示例
│   └── demo-2026-live-wrapped.html    # 双击可开的单文件离线 Demo
└── skills/live-wrapped/
    ├── SKILL.md
    ├── assets/                        # earth-night.jpg + earth-topology.jpg + Smiley Sans / Archivo Black / Syne
    ├── references/
    │   ├── spotify-design.md
    │   └── schema.md
    ├── scripts/build.py               # 零依赖压图裁切 + 内嵌资源 + 计算统计 + 注入模板
    └── templates/wrapped.template.html
```

## 📜 资源与开源致谢

- **Earth at Night (Black Marble) & Earth Topology**: NASA Earth Observatory (Public Domain, offline land-silhouette masks)
- **Smiley Sans (得意黑)**: atelier-anchor (SIL OFL 1.1)
- **Archivo Black & Syne**: Fontsource / Google Fonts (SIL OFL 1.1)
- Code & Template: [MIT](./LICENSE)
