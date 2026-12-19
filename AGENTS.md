# AGENTS.md — 仓库协作与开发规范

本文件面向后续接手本仓库的 AI Agent（包括前端美化、视觉迭代、内容维护与自动化脚本开发）。修改任何文件前请先通读本规范。

---

## 1. 仓库定位与架构总览

本仓库是 **Jiemin Lin (林玠珉)** 的个人学术与工程主页，托管于 GitHub Pages（`https://teadross.github.io`），采用 **GitHub Pages 原生 Jekyll 构建** + **零前端构建工具（纯 CSS + 纯 ES6）** 的轻量架构。

### 目录职责速查

| 路径 | 职责 | 修改频率 |
|---|---|---|
| `_config.yml` | 站点全局配置、个人链接、集合路由、背景图路径、GitHub Pages 插件白名单 | 低 |
| `_config.dev.yml` | 本地开发覆盖配置（`http://127.0.0.1:4000`） | 低 |
| `_data/navigation.yml` | 顶部主导航项配置 | 低 |
| `_data/highlights.yml` | 首页底部 `Selected Highlights & Honors` 列表数据 | 中 |
| `_data/metrics.json` | 学术指标数据（供 Jekyll 构建期直接渲染） | 自动更新 |
| `assets/data/metrics.json` | 与 `_data/metrics.json` 完全镜像的静态 JSON（供前端运行期读取） | 自动更新 |
| `_layouts/` | 4 个核心页面骨架：`default.html`、`home.html`、`page.html`、`single.html` | 低 |
| `_includes/` | 4 个公共组件：`head.html`、`header.html`、`footer.html`、`metrics_bar.html` | 低 |
| `_pages/` | 主站点页面：`about.md`（首页）、`publications.html`、`talks.html`、`posts.html`、`cv.md`、`404.md` | 中 |
| `_publications/` | 论文集合（每篇 1 个 Markdown 文件，路由 `/publication/:path/`） | 中 |
| `_talks/` | 学术演讲集合（每场 1 个 Markdown 文件，路由 `/talks/:path/`） | 中 |
| `_posts/` | 知乎技术博客索引集合（路由保留各自 frontmatter `permalink`） | 中 |
| `assets/css/site.css` | 全局纯 CSS 样式表，顶部集中定义了所有浅色/深色设计变量 | 视觉迭代主入口 |
| `assets/js/site.js` | 极简原生 ES6 交互脚本（主题切换 + 默认英文/中文切换 + 学术指标明细展开） | 低 |
| `images/profile.jpg` | 个人头像 | 低 |
| `images/bg/` | 双侧淡化嘉然背景图：`diana-top.png`、`diana-bottom.png`（内置平滑羽化透明边） | 按需替换 |
| `scripts/update_metrics.py` | 学术指标抓取与汇总脚本（仅用 Python 3 标准库） | 低 |
| `scripts/test_update_metrics.py` | `update_metrics.py` 的单元测试 | 随脚本维护 |
| `.github/workflows/update-metrics.yml` | GitHub Actions 每周定时更新学术指标工作流 | 低 |

> 注意：`_site/`、`.bundle/`、`vendor/` 属于本地构建产物或依赖缓存，已在 `.gitignore` 中忽略，不要提交进 Git。

---

## 2. 强约束：代码风格与注释规范

全仓库所有代码（Python、JavaScript、CSS、HTML/Liquid）必须遵守以下规范：

1. **中文注释全覆盖**：
   - 每个文件顶部写明文件职责；
   - 每个函数 / 类 / CSS 模块都必须有清晰的中文注释；
   - 函数内部的关键逻辑行、边界条件或容错分支必须加简明中文行内注释。
2. **朴素、严谨、可读优先**：
   - 尽量使用清晰直白的标准语法，不炫技、不引入不必要的构建链（不要引入 Webpack/Vite/React/Tailwind 等重依赖，保持 GitHub Pages 原生开箱即用）。
   - **禁止隐式动态黑魔法**：例如在 Python 中禁止用无类型 `dict` 四处传参再配合 `getattr`/`setattr` 动态取值，必须使用 `@dataclass` 与显式类型标注；在 JavaScript 中使用清晰命名函数与显式 DOM 操作。
3. **数据与展示分离**：
   - 奖项/成绩放 `_data/highlights.yml`，导航放 `_data/navigation.yml`，指标放 `_data/metrics.json`，不要把结构化列表硬编码散落到多处模板中。
   - 视觉样式集中在 `assets/css/site.css` 的 CSS 变量中，便于后续专门做美术优化。

---

## 3. 内容与审美红线（不可违背）

1. **整体调性**：克制的学术 / 极客风格，严肃中带一点不动声色的幽默。
2. **保留原味文案**：不要把用户的个人风格改写得像模板简历（例如 `24/7 Certified First Aid Support` 和 `[Faith]` 彩蛋文案必须保留）。
3. **More About Me 板块顺序与呈现**：
   - **顺序必须为：先 `[Faith]`（嘉然），后 `Selected Highlights & Honors`**；
   - **不要给微信推文或榜单成绩添加缩略图大卡片**，保持低调纯文字条目 + 行内简洁外链标签；
   - ParseBench-2 成绩面向全球读者，**仅展示 Vision Track #1 与 Overall #2，不要写“中国第一”**；
   - 奖项链接只贴真实、可访问的官方/报道链接，没有公开页面的校内奖项不要强行加链接。
4. **双侧淡化嘉然背景图**：
   - 背景图由 `_layouts/default.html` 中的 `.page-backdrop` 渲染，通过 `assets/css/site.css` 的 `--bg-art-opacity`、`--bg-art-blend`、`--bg-art-filter` 控制淡化程度；
   - 后续美术优化可以调整构图、遮罩、透明度和色彩融合，但必须保证**浅色与深色模式下正文阅读对比度清晰**，且背景层始终 `pointer-events: none`。
5. **中英双语切换约定**：
   - 默认展示英文（`data-lang="en"`），右上角按钮支持切换中文（`data-lang="zh"`）并持久化到 `localStorage`（键名 `site-lang`）；
   - 页面文案通过 `.i18n-en` 与 `.i18n-zh` 成对维护，`_data/highlights.yml` 与 `_data/navigation.yml` 同步维护 `*_zh` 字段，不拆分两套 URL 路由，确保零死链与零首屏闪烁。
6. **零死链原则**：
   - 严禁破坏历史 URL：`/`、`/about/`、`/about.html`、`/publications/`、`/publication/*`、`/talks/`、`/talks/*`、`/posts/`、`/posts/*`、`/wordpress/blog-posts/`、`/cv/`、`/resume`、`/404.html`。
   - 保留所有论文、B 站演讲、知乎博客、GitHub、Google Scholar、ORCID、PR 与微信推文外链。

---

## 4. 学术指标同步机制约束

- `_data/metrics.json` 和 `assets/data/metrics.json` 必须始终保持内容一致（由 `scripts/update_metrics.py` 自动双写）。
- **严格防归零原则**：如果 Google Scholar 或 CNKI 抓取失败、超时或命中验证码，必须保留该数据源上一次的有效数值并标记 `cached_fallback`，严禁将已有数字覆写为 `0`。
- 不要尝试绕过验证码或反爬校验；CNKI 在海外 CI 环境受限时，以本地命令行手动校准（`--cnki-papers` / `--cnki-citations` / `--cnki-patents`）作为官方兜底手段。

---

## 5. 修改后的必做验证清单

每次完成改动后，在交付前请务必执行并确认通过：

1. **Jekyll 构建检查**（确保符合 GitHub Pages 原生构建要求，无 Liquid / YAML 报错）：
   ```bash
   bundle exec jekyll build
   ```
   注意：所有 Jekyll 布局与页面的 YAML Front Matter（`---`）必须严格位于第 1 行，不可在 `---` 之前写注释。
2. **Python 指标脚本单元测试**：
   ```bash
   python3 -m unittest scripts/test_update_metrics.py -v
   ```
3. **指标脚本离线演练检查**：
   ```bash
   python3 scripts/update_metrics.py --skip-network --dry-run
   ```
4. **检查 Git 状态**：确认没有把 `_site/`、临时文件或敏感密钥提交进仓库；除非用户明确要求，不要自动执行 `git push`。
