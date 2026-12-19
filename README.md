# Jiemin Lin (林玠珉) — 个人主页

这是 [teadross.github.io](https://teadross.github.io) 的源码仓库，基于 **GitHub Pages 原生 Jekyll** 静态生成，采用克制的学术 / 极客视觉风格，零前端框架和构建工具依赖，结构轻量、易于阅读与二次美化。

---

## 1. GitHub Pages 托管与构建原理

1. **托管机制**：GitHub Pages 对 `teadross/teadross.github.io` 仓库提供免费静态网站托管与 HTTPS 分发，推送代码到默认分支后会自动运行 Jekyll 生成静态 HTML/CSS/JS 并发布。
2. **数据与静态化**：由于 GitHub Pages 不提供后端服务器，论文数、引用数和专利数由 GitHub Actions（[.github/workflows/update-metrics.yml](.github/workflows/update-metrics.yml)）定时运行 [scripts/update_metrics.py](scripts/update_metrics.py) 汇总后写入静态 JSON，再由 Jekyll 与前端共同读取展示。

---

## 2. 仓库目录阅读指南

```text
teadross.github.io/
├── _config.yml                  # 站点核心配置（个人链接、路由规则、背景图路径、插件）
├── _config.dev.yml              # 本地开发预览覆盖配置（127.0.0.1:4000）
├── _data/
│   ├── navigation.yml           # 顶部导航栏配置
│   ├── highlights.yml           # 首页底部 Selected Highlights & Honors 列表
│   └── metrics.json             # 学术指标汇总（供 Jekyll 构建期直接渲染）
├── _layouts/                    # 页面骨架（全部仅 4 个，简洁无嵌套黑盒）
│   ├── default.html             # 全局骨架：淡化双侧背景图 + 页头 + 主体 + 页脚
│   ├── home.html                # 首页骨架：Hero 名片 + 指标栏 + 正文
│   ├── page.html                # 列表与文档页骨架（Publications/Talks/Posts/CV/404）
│   └── single.html              # 单篇论文 / 演讲 / 博客详情页骨架
├── _includes/                   # 公共 HTML 片段
│   ├── head.html                # SEO、样式表与防白屏主题初始化脚本
│   ├── header.html              # 顶部导航栏与明暗主题切换按钮
│   ├── footer.html              # 底部版权与社交外链
│   └── metrics_bar.html         # 实时学术指标栏与数据源明细面板
├── _pages/                      # 顶层页面
│   ├── about.md                 # 首页（/，兼容 /about/ 与 /about.html 重定向）
│   ├── publications.html        # 论文列表页（/publications/）
│   ├── talks.html               # 演讲列表页（/talks/）
│   ├── posts.html               # 知乎博客列表页（/posts/）
│   ├── cv.md                    # 简历页（/cv/，兼容 /resume 重定向）
│   └── 404.md                   # 404 页面
├── _publications/               # 论文条目（每篇一个 Markdown 文件）
├── _talks/                      # 学术演讲条目（每场一个 Markdown 文件）
├── _posts/                      # 知乎专栏文章索引（每篇一个 Markdown 文件）
├── assets/
│   ├── css/site.css             # 全局纯 CSS 样式表（顶部集中管理全部视觉变量）
│   ├── js/site.js               # 极简原生 ES6 交互脚本（主题切换、中英双语切换、指标明细）
│   └── data/metrics.json        # 与 _data/metrics.json 镜像的前端静态数据
├── images/
│   ├── profile.jpg              # 个人头像
│   └── bg/
│       ├── diana-top.png        # 右上角淡化嘉然背景图（平滑羽化透明 PNG）
│       └── diana-bottom.png     # 左下角淡化嘉然背景图（平滑羽化透明 PNG）
├── scripts/
│   ├── update_metrics.py        # Google Scholar + CNKI 学术指标同步脚本（纯标准库）
│   └── test_update_metrics.py   # 指标脚本单元测试
├── .github/workflows/
│   └── update-metrics.yml       # 每周自动同步学术指标的 GitHub Actions 工作流
├── Gemfile                      # 本地 Jekyll 运行依赖
├── AGENTS.md                    # 给其他 AI Agent 阅读的协作规范与约束
└── README.md                    # 本说明文档
```

---

## 3. 本地构建与预览

### 环境前提
- Ruby + Bundler（本仓库已包含 `Gemfile`，依赖缓存在本地 `vendor/bundle`）
- Python 3.9+（仅运行学术指标同步脚本与测试时使用，无需安装任何第三方 pip 包）

### 本地启动开发服务器
```bash
# 首次运行或更换机器时安装 Ruby 依赖
bundle install

# 启动本地实时预览（自动读取本地开发 URL）
bundle exec jekyll serve --config _config.yml,_config.dev.yml
```
启动后在浏览器打开 `http://127.0.0.1:4000` 即可预览完整站点。

### 仅做静态构建验证
```bash
bundle exec jekyll build
```
构建产物输出在 `_site/` 目录（已加入 `.gitignore`，不会提交到 Git）。

---

## 4. 日常维护指南

### 新增论文 / 演讲 / 博客
- **新增论文**：在 `_publications/` 下新建 `.md` 文件（参考现有文件 frontmatter 中的 `title`、`date`、`venue`、`paperurl`、`citation`、`permalink`），列表页和 CV 会自动收录。
- **新增演讲**：在 `_talks/` 下新建 `.md` 文件，填写 `venue`、`date`、`location` 和 `video_url`。
- **新增知乎博客**：在 `_posts/` 下新建 `YYYY-MM-DD-slug.md`，填写 `title`、`date`、`tags` 和 `external_url`。

### 更新近期亮点与奖项
- 直接编辑 [_data/highlights.yml](_data/highlights.yml)，按时间倒序增加一条即可（同步填写英文 `title`/`detail` 与中文 `title_zh`/`detail_zh`），无需改动任何 HTML。

### 中英双语切换机制
- 站点默认语言为英文（`data-lang="en"`），点击右上角 `中文` / `EN` 按钮即可实时切换并自动记住偏好（`localStorage` 键名 `site-lang`）。
- 如需修改页面文案，成对维护 `.i18n-en` 和 `.i18n-zh` 区块即可。

### 更换背景图或二次优化美术风格
- **替换嘉然背景图**：直接替换 `images/bg/diana-top.png` 和 `images/bg/diana-bottom.png`（建议使用带透明通道的羽化 PNG，保持同名即可自动生效）。
- **调整视觉主题**：打开 [assets/css/site.css](assets/css/site.css)，顶部的 `:root` 与 `[data-theme="dark"]` 集中管理了配色、字体、圆角、容器宽度以及背景图透明度（`--bg-art-opacity`），可直接迭代美术风格而不影响页面内容。

---

## 5. 学术指标自动更新（Google Scholar + CNKI）

### 运行方式
```bash
# 1. 试运行（只打印结果，不修改文件）
python3 scripts/update_metrics.py --dry-run

# 2. 实际同步并更新 _data/metrics.json 与 assets/data/metrics.json
python3 scripts/update_metrics.py

# 3. 手动校准中国知网（CNKI）指标或配置双源重叠去重扣减量
python3 scripts/update_metrics.py --skip-network \
  --cnki-papers 2 --cnki-citations 10 --cnki-patents 20 \
  --overlap-papers 2

# 4. 运行单元测试
python3 -m unittest scripts/test_update_metrics.py -v
```

### 云端定时更新配置建议
- GitHub Actions 工作流 [.github/workflows/update-metrics.yml](.github/workflows/update-metrics.yml) 默认每周一北京时间 10:00 自动执行，也可在 GitHub 的 **Actions** 页面点击 `Run workflow` 手动触发。
- **推荐配置**：在仓库 `Settings -> Secrets and variables -> Actions` 中添加：
  - Secret：`SERPAPI_API_KEY`（免费额度即可稳定拉取 Google Scholar，避免海外节点偶发限流）
  - Variable（可选）：`CNKI_PROFILE_URL`（你的知网学者主页链接）
- **防归零保护**：无论 Google Scholar 还是 CNKI，若当次抓取遇到验证码或网络超时，脚本均会保留上一次有效值并标记 `cached_fallback`，绝不会把主页数字覆写为 `0`。

---

## 6. 代码与注释规范

- 全仓库所有代码文件统一使用**中文注释**（包含文件职责说明、函数/模块注释以及关键代码行注释）。
- 坚持朴素清晰的标准写法，Python 侧使用 `dataclass` 强类型建模，前端侧采用无框架纯 CSS + 原生 ES6，确保任何开发者或 AI Agent 都能低成本接手。
