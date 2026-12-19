/**
 * 个人主页前端交互脚本（纯原生 ES6，无任何第三方框架依赖）
 *
 * 职责范围：
 *   1. 管理浅色 / 深色主题切换并持久化到 localStorage。
 *   2. 管理英文（默认）/ 中文双语切换并持久化到 localStorage。
 *   3. 管理首页学术指标栏的数据源明细展开/折叠，并在静态页面打开时同步最新 metrics.json。
 *
 * 编码约定：
 *   - 保持显式命名函数和清晰的控制流，不使用隐式动态属性反射或黑盒依赖。
 */

(function () {
  "use strict";

  // 本地存储主题与语言偏好的键名
  const THEME_STORAGE_KEY = "site-theme";
  const LANG_STORAGE_KEY = "site-lang";
  // 静态学术指标 JSON 的相对路径（由 scripts/update_metrics.py 定时生成）
  const METRICS_DATA_URL = "/assets/data/metrics.json";

  /**
   * 读取当前生效的主题名称。
   * @returns {"light" | "dark"} 当前主题
   */
  function getCurrentTheme() {
    const attrValue = document.documentElement.getAttribute("data-theme");
    return attrValue === "dark" ? "dark" : "light";
  }

  /**
   * 读取当前生效的界面语言（默认英文 en）。
   * @returns {"en" | "zh"} 当前语言代码
   */
  function getCurrentLang() {
    const attrValue = document.documentElement.getAttribute("data-lang");
    return attrValue === "zh" ? "zh" : "en";
  }

  /**
   * 同步更新右上角主题按钮的文案，使其适配当前主题与语言。
   */
  function updateThemeButtonLabel() {
    const labelElement = document.getElementById("theme-toggle-label");
    if (!labelElement) {
      return;
    }

    const currentTheme = getCurrentTheme();
    const currentLang = getCurrentLang();
    if (currentLang === "zh") {
      labelElement.textContent = currentTheme === "dark" ? "深色" : "浅色";
    } else {
      labelElement.textContent = currentTheme;
    }
  }

  /**
   * 应用指定主题，并按需写入 localStorage。
   * @param {"light" | "dark"} themeName 目标主题
   * @param {boolean} shouldPersist 是否持久化到本地存储
   */
  function applyTheme(themeName, shouldPersist) {
    // 写入根节点属性，驱动 CSS 中 [data-theme="dark"] 变量生效
    document.documentElement.setAttribute("data-theme", themeName);
    updateThemeButtonLabel();

    if (shouldPersist) {
      try {
        window.localStorage.setItem(THEME_STORAGE_KEY, themeName);
      } catch (storageError) {
        // 隐私浏览模式下 localStorage 可能不可写，忽略即可，不影响当次切换
      }
    }
  }

  /**
   * 应用指定语言（en 或 zh），更新按钮文案并按需写入 localStorage。
   * @param {"en" | "zh"} langCode 目标语言代码
   * @param {boolean} shouldPersist 是否持久化到本地存储
   */
  function applyLang(langCode, shouldPersist) {
    const normalizedLang = langCode === "zh" ? "zh" : "en";

    // 写入根节点属性，驱动 CSS 中 .i18n-en / .i18n-zh 显隐切换
    document.documentElement.setAttribute("data-lang", normalizedLang);
    document.documentElement.setAttribute("lang", normalizedLang === "zh" ? "zh-CN" : "en");

    // 按钮文案显示“将要切换到的目标语言”：英文下显示“中文”，中文下显示“EN”
    const langLabel = document.getElementById("lang-toggle-label");
    if (langLabel) {
      langLabel.textContent = normalizedLang === "zh" ? "EN" : "中文";
    }

    // 同步刷新主题按钮的中英文文案
    updateThemeButtonLabel();

    if (shouldPersist) {
      try {
        window.localStorage.setItem(LANG_STORAGE_KEY, normalizedLang);
      } catch (storageError) {
        // 隐私模式下忽略存储异常
      }
    }
  }

  /**
   * 绑定顶部主题切换按钮的点击事件。
   */
  function initThemeToggle() {
    const toggleButton = document.getElementById("theme-toggle");
    if (!toggleButton) {
      return;
    }

    // 初始化按钮显示文案，使其与首屏防闪烁脚本保持一致
    applyTheme(getCurrentTheme(), false);

    toggleButton.addEventListener("click", function () {
      const nextTheme = getCurrentTheme() === "dark" ? "light" : "dark";
      applyTheme(nextTheme, true);
    });
  }

  /**
   * 绑定顶部中英语言切换按钮的点击事件。
   */
  function initLangToggle() {
    const langButton = document.getElementById("lang-toggle");
    if (!langButton) {
      return;
    }

    // 初始化按钮文案，默认与首屏防闪烁脚本设定的 data-lang 保持同步
    applyLang(getCurrentLang(), false);

    langButton.addEventListener("click", function () {
      const nextLang = getCurrentLang() === "zh" ? "en" : "zh";
      applyLang(nextLang, true);
    });
  }

  /**
   * 格式化单个数据源（Google Scholar 或 CNKI）的拆分摘要文本。
   * @param {{ papers?: number, citations?: number, patents?: number, status?: string }} sourceData 单个数据源对象
   * @returns {string} 可读摘要文本
   */
  function formatSourceSummary(sourceData) {
    if (!sourceData) {
      return "unavailable";
    }
    const papers = typeof sourceData.papers === "number" ? sourceData.papers : 0;
    const citations = typeof sourceData.citations === "number" ? sourceData.citations : 0;
    const patents = typeof sourceData.patents === "number" ? sourceData.patents : 0;
    const status = typeof sourceData.status === "string" ? sourceData.status : "unknown";
    return "papers=" + papers + " · citations=" + citations + " · patents=" + patents + " (" + status + ")";
  }

  /**
   * 将从 metrics.json 读取到的最新指标安全写入页面 DOM。
   * 注意：若字段缺失则保留服务端 Jekyll 构建期已渲染的静态值，避免闪烁或归零。
   * @param {object} payload metrics.json 解析后的对象
   */
  function renderMetricsPayload(payload) {
    if (!payload || typeof payload !== "object") {
      return;
    }

    const display = payload.display || {};
    const totals = payload.totals || {};
    const sources = payload.sources || {};

    const papersEl = document.getElementById("metric-papers");
    const citationsEl = document.getElementById("metric-citations");
    const patentsEl = document.getElementById("metric-patents");
    const dateElements = document.querySelectorAll(".js-metrics-date");
    const gsEl = document.getElementById("breakdown-gs");
    const gpEl = document.getElementById("breakdown-gp");
    const cnkiEl = document.getElementById("breakdown-cnki");

    if (papersEl && (display.papers || typeof totals.papers === "number")) {
      papersEl.textContent = String(display.papers || totals.papers);
    }
    if (citationsEl && (display.citations || typeof totals.citations === "number")) {
      citationsEl.textContent = String(display.citations || totals.citations);
    }
    if (patentsEl && (display.patents || typeof totals.patents === "number")) {
      patentsEl.textContent = String(display.patents || totals.patents);
    }
    if (typeof payload.updated_at === "string" && dateElements.length > 0) {
      // 仅截取 YYYY-MM-DD，同步更新英文与中文两个日期占位节点
      const shortDate = payload.updated_at.slice(0, 10);
      dateElements.forEach(function (dateEl) {
        dateEl.textContent = shortDate;
      });
    }
    if (gsEl && sources.google_scholar) {
      gsEl.textContent = formatSourceSummary(sources.google_scholar);
    }
    if (gpEl && sources.google_patents) {
      const gpPatents = typeof sources.google_patents.patents === "number" ? sources.google_patents.patents : 0;
      const gpStatus = typeof sources.google_patents.status === "string" ? sources.google_patents.status : "unknown";
      gpEl.textContent = "patents=" + gpPatents + " (" + gpStatus + ")";
    }
    if (cnkiEl && sources.cnki) {
      cnkiEl.textContent = formatSourceSummary(sources.cnki);
    }
  }

  /**
   * 尝试通过 fetch 拉取最新的静态 metrics.json（仅在 HTTP/HTTPS 协议下执行）。
   */
  function refreshMetricsFromStaticJson() {
    // 若用户直接通过 file:// 协议打开本地 HTML，跳过 fetch 并沿用构建期渲染数据
    if (window.location.protocol !== "http:" && window.location.protocol !== "https:") {
      return;
    }

    window.fetch(METRICS_DATA_URL, { cache: "no-cache" })
      .then(function (response) {
        if (!response.ok) {
          throw new Error("HTTP " + response.status);
        }
        return response.json();
      })
      .then(function (payload) {
        renderMetricsPayload(payload);
      })
      .catch(function () {
        // 静默降级：保留 Jekyll 构建时已经渲染在 HTML 中的基线数字
      });
  }

  /**
   * 绑定学术指标栏的“明细展开/折叠”交互。
   */
  function initMetricsBreakdown() {
    const toggleButton = document.getElementById("metrics-toggle");
    const panelElement = document.getElementById("metrics-breakdown");
    if (!toggleButton || !panelElement) {
      return;
    }

    toggleButton.addEventListener("click", function () {
      const isExpanded = toggleButton.getAttribute("aria-expanded") === "true";
      const nextExpanded = !isExpanded;
      toggleButton.setAttribute("aria-expanded", nextExpanded ? "true" : "false");
      panelElement.hidden = !nextExpanded;
    });

    // 页面加载完成后异步校对一次最新 JSON
    refreshMetricsFromStaticJson();
  }

  /**
   * 页面 DOM 就绪后的统一入口。
   */
  function onDomReady() {
    initLangToggle();
    initThemeToggle();
    initMetricsBreakdown();
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", onDomReady);
  } else {
    onDomReady();
  }
})();
