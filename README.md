# Live Wrapped · 年度演出总结 Agent Skill

**简体中文** | [English](./README.en.md)

> 把散落在大麦、猫眼、秀动、Ticketmaster 和相册里的门票截图与现场照，用 **Spotify Wrapped 2026 风格液态热成像等高线 + 海报字体 + 3D 声波液态地球仪**，一键变成可交互、可换肤、可逐页导出 `1080×1920` 高清海报的年度现场档案。

![Live Wrapped 效果预览](docs/preview.jpg)

MIT 开源协议 · 兼容 **Claude Code / Antigravity / Cursor / Codex / OpenClaw**

---

## ✨ 核心亮点

- **WebGL 热成像等高线引擎**：原生着色器实时渲染液态热成像色带、棱镜等高线与电影胶片颗粒（内置 `PRISM` / `CORAL` / `ICE LIME` / `LAVENDER` 四套配色），极简杂志级排版，克制留白、无多余界面干扰。
- **内嵌开源海报字体（离线生效）**：内置 **得意黑 Smiley Sans**、**Archivo Black** 与 **Syne 800**，网页预览与导出 `1080×1920` 海报字体完全一致。
- **3D 热成像声波液态地球仪（第 3 页）**：
  - 48 条纯水平直线的发光声波条勾勒抽象大陆轮廓（基于 `earth-topology.jpg` 与 `earth-night.jpg` 离线生成，无杂乱海洋线、无多余航线）：电光蓝 / 紫罗兰 / 玫红的静默大陆叠加实时液态呼吸波纹，演出城市向外点亮玫红 / 橘橙 / 酸柠黄声浪涟漪。
  - 按演出区域自动居中默认视野（东亚 / 东南亚 / 欧美 / 大洋洲等），支持演出照片与城市标签错峰弹出、全缩放级别自动防重叠排版与星标牵引线、4 档平滑缩放、酸柠黄聚合数字角标（点击自动拆分为精准场馆）以及左上角艺人 / 年份筛选飞行定位。
- **纯离线隐私优先 · 自传照片 + 城市缩写兜底**：
  - **不调用任何外部音乐平台接口**，无联网超时、无匹配错误、无肖像版权隐患，构建与打开全程离线。
  - 电子纪念票与现场照自动裁掉状态栏和 App 边框（`coverCrop`）；白底订单截图或无图记录（`coverMode: "poster"`）自动回退为暗黑瑞士排版**城市缩写封面**（如 `GZ` / `HK` / `SH` / `BJ`），点击详情与灯箱仍保留**完整原始票根截图**作为凭证。
- **7 页全出血海报 + 每页一键存图 + 观演小票彩蛋**：包含开篇第一场、超大滚屏战绩与热敏纸观演小票、3D 热成像声波地球仪、3D 倾斜全息收藏卡、斜贴票根拼贴墙、几何图腾现场人格与年度书名、4 皮肤终页（按观演场次自动聚合年度前五艺人榜）；**全部 7 页**均支持一键导出原生 `1080×1920` 竖版高清 PNG（第 1～6 页右上角磨砂「保存」按钮，第 7 页底部色盘与「保存海报」底栏）。
- **智能跨年自适应**：所有票据在同一年时自动生成 `2026 LIVE WRAPPED`；混有多年票根时自动保留全部记录并切换为 `2025–2026 LIVE WRAPPED`（支持在地球仪内按年份筛选）。

---

## 🚀 3 步上手

1. 安装 Skill 到你的 Agent：

```bash
# 方式 A：命令行一键安装
npx skills add Shawnxyxy/live-wrapped-skill

# 方式 B：克隆仓库手动复制
git clone https://github.com/Shawnxyxy/live-wrapped-skill.git
cd live-wrapped-skill
cp -r skills/live-wrapped ~/.claude/skills/   # Claude Code
cp -r skills/live-wrapped ~/.agents/skills/   # Antigravity / 通用 Agent
```

2. 直接把门票截图、实体票照片、现场照或文字清单发给 Agent，说：**「帮我做我的演出年度总结 Live Wrapped」**。
3. 双击生成的单文件 HTML 离线翻页、拖拽缩放 3D 声波地球仪，**任意一页**都能一键保存 `1080×1920` 高清竖版 PNG 图片（第 7 页支持切换 4 套皮肤），直接分享到小红书或朋友圈。

> 💡 也可以一句话改造成**年度旅行 / 观影 / 球赛 / 探店总结**，数据结构通用，详见 [schema.md](./skills/live-wrapped/references/schema.md)。

## 🛠️ 手动构建

```bash
python3 skills/live-wrapped/scripts/build.py \
  --data examples/demo-data.json \
  --output examples/demo-2026-live-wrapped.html
```

---

## 📂 目录结构

```text
live-wrapped-skill/
├── README.md                          # 简体中文说明
├── README.en.md                       # 英文说明
├── LICENSE                            # MIT 开源协议
├── docs/
│   └── preview.jpg                    # 首屏横排四联高清预览图
├── examples/
│   ├── assets/                        # 脱敏示例票根图（演示裁切与兜底封面）
│   ├── demo-data.json                 # 示例数据（2 张示例票根 + 5 场真实场馆）
│   └── demo-2026-live-wrapped.html    # 双击可开的单文件离线示例
└── skills/live-wrapped/
    ├── SKILL.md                       # Agent 工作流说明
    ├── assets/                        # 离线地球轮廓贴图与开源展示字体
    ├── references/
    │   ├── spotify-design.md          # 视觉系统与审美规范
    │   └── schema.md                  # 数据结构与跨领域泛化指南
    ├── scripts/build.py               # 零依赖压图裁切、统计计算与模板打包脚本
    └── templates/wrapped.template.html
```

## 📜 资源致谢与开源协议

- **地球夜景与地形轮廓图（Earth at Night & Earth Topology）**：NASA Earth Observatory（公有领域，仅作离线陆地轮廓蒙版）
- **得意黑（Smiley Sans）**：atelier-anchor（SIL OFL 1.1）
- **Archivo Black & Syne**：Fontsource / Google Fonts（SIL OFL 1.1）
- 代码与模板：[MIT 开源协议](./LICENSE)
