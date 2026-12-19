/**
 * 个人主页前端交互脚本（纯原生 ES6，无任何第三方框架依赖）
 *
 * 职责范围：
 *   1. 管理浅色 / 深色主题切换并持久化到 localStorage。
 *   2. 管理首页学术指标栏的数据源明细展开/折叠，并在静态页面打开时同步最新 metrics.json。
 *
 * 编码约定：
 *   - 保持显式命名函数和清晰的控制流，不使用隐式动态属性反射或黑盒依赖。
 */

(function () {
  "use strict";

  // 本地存储主题偏好的键名
  const THEME_STORAGE_KEY = "site-theme";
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
   * 应用指定主题，并同步更新切换按钮的文案。
   * @param {"light" | "dark"} themeName 目标主题
   * @param {boolean} shouldPersist 是否写入 localStorage
   */
  function applyTheme(themeName, shouldPersist) {
    // 写入根节点属性，驱动 CSS 中 [data-theme="dark"] 变量生效
    document.documentElement.setAttribute("data-theme", themeName);

    const labelElement = document.getElementById("theme-toggle-label");
    if (labelElement) {
      labelElement.textContent = themeName;
    }

    if (shouldPersist) {
      try {
        window.localStorage.setItem(THEME_STORAGE_KEY, themeName);
      } catch (storageError) {
        // 隐私浏览模式下 localStorage 可能不可写，忽略即可，不影响当次切换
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
    const updatedEl = document.getElementById("metrics-updated");
    const gsEl = document.getElementById("breakdown-gs");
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
    if (updatedEl && typeof payload.updated_at === "string") {
      // 仅截取 YYYY-MM-DD 保持界面简洁
      updatedEl.textContent = "metrics synced · " + payload.updated_at.slice(0, 10);
    }
    if (gsEl && sources.google_scholar) {
      gsEl.textContent = formatSourceSummary(sources.google_scholar);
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
    initThemeToggle();
    initMetricsBreakdown();
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", onDomReady);
  } else {
    onDomReady();
  }
})();
