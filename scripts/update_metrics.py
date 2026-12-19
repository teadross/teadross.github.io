#!/usr/bin/env python3
"""
学术指标同步脚本（Google Scholar + Google Patents + 中国知网 CNKI）。

功能说明：
1. 从 Google Scholar（优先 SerpApi，未配置 Key 时通过 curl/urllib 直连主页）拉取论文数、引用数和美/欧专利数。
2. 从 Google Patents 按中文发明人姓名（林玠珉）实时拉取中国发明专利与 PCT 专利总数。
3. 尝试从中国知网（CNKI）拉取公开数据；若遇 403/验证码或未配置主页，则保留上次有效值，绝不归零。
4. 支持通过命令行参数手动校准 CNKI 数据或配置多源重叠去重扣减量。
5. 将汇总结果同步写入 _data/metrics.json（供 Jekyll 构建渲染）和 assets/data/metrics.json（供前端读取）。

运行示例：
  python3 scripts/update_metrics.py --dry-run
  python3 scripts/update_metrics.py
  python3 scripts/update_metrics.py --skip-network --cnki-papers 4 --cnki-citations 15
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from datetime import datetime, timezone
import html
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
from typing import List, Optional, Tuple
import urllib.error
import urllib.parse
import urllib.request


# 默认常量配置
DEFAULT_SCHOLAR_USER_ID = "2wnXZxgAAAAJ"
DEFAULT_AUTHOR_NAME_ZH = "林玠珉"
HTTP_TIMEOUT_SECONDS = 15
USER_AGENT = (
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
    "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36"
)

# 仓库内两个指标数据文件的相对路径
DATA_METRICS_REL_PATH = Path("_data/metrics.json")
ASSETS_METRICS_REL_PATH = Path("assets/data/metrics.json")


@dataclass
class SourceMetrics:
    """单个学术数据源（Google Scholar / Google Patents / CNKI）的统计快照。"""

    papers: int
    citations: int
    patents: int
    status: str
    fetched_at: str
    profile_url: str = ""
    note: str = ""


@dataclass
class OverlapConfig:
    """多源（Google Scholar、Google Patents、CNKI）重复收录时的去重扣减量。"""

    papers: int = 1
    citations: int = 0
    patents: int = 0


@dataclass
class MetricsTotals:
    """汇总后的三项核心指标数值。"""

    papers: int
    citations: int
    patents: int


@dataclass
class MetricsDisplay:
    """页面展示用字符串（全部来源实时拉取时显示精确值，含缓存兜底项时附加 '+'）。"""

    papers: str
    citations: str
    patents: str


@dataclass
class MetricsDocument:
    """落盘到 metrics.json 的完整强类型数据结构。"""

    updated_at: str
    deduplicate_overlap: OverlapConfig
    totals: MetricsTotals
    display: MetricsDisplay
    google_scholar: SourceMetrics
    google_patents: SourceMetrics
    cnki: SourceMetrics


def utc_now_iso() -> str:
    """返回标准 UTC ISO-8601 时间戳（精确到秒，末尾带 Z）。"""
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def parse_non_negative_int(value: object, default: int = 0) -> int:
    """将任意输入安全转换为非负整数，转换失败时返回默认值。"""
    if isinstance(value, bool):
        return default
    if isinstance(value, int):
        return value if value >= 0 else default
    if isinstance(value, str):
        # 去除千分位逗号和首尾空白后再解析
        cleaned = value.replace(",", "").strip()
        if cleaned.isdigit():
            return int(cleaned)
    return default


def is_patent_entry(title: str, publication_info: str, link: str) -> bool:
    """
    判断 Google Scholar 列表中的单条记录是否属于专利。

    判断依据：
    1. 链接指向 Google Patents；
    2. 发表载体或标题字段包含明确专利号格式（如 US Patent / CN Patent / WO / Patent App.）。
    """
    lower_link = link.lower()
    if "patents.google.com" in lower_link:
        return True

    combined = f"{title} {publication_info}"
    patent_patterns = [
        r"\bUS\s*Patent\b",
        r"\bCN\s*Patent\b",
        r"\bEP\s*Patent\b",
        r"\bWO\s*\d{4}",
        r"\bPatent\s+App\b",
        r"专利",
    ]
    for pattern in patent_patterns:
        if re.search(pattern, combined, re.IGNORECASE):
            return True
    return False


def compute_totals(
    gs_metrics: SourceMetrics,
    gp_metrics: SourceMetrics,
    cnki_metrics: SourceMetrics,
    overlap: OverlapConfig,
) -> MetricsTotals:
    """按“Google Scholar + Google Patents + CNKI - 去重扣减量”计算三项指标总值。"""
    # 使用 max(0, ...) 防止去重参数误填过大导致负数
    total_papers = max(0, gs_metrics.papers + gp_metrics.papers + cnki_metrics.papers - overlap.papers)
    total_citations = max(
        0,
        gs_metrics.citations + gp_metrics.citations + cnki_metrics.citations - overlap.citations,
    )
    total_patents = max(
        0,
        gs_metrics.patents + gp_metrics.patents + cnki_metrics.patents - overlap.patents,
    )
    return MetricsTotals(
        papers=total_papers,
        citations=total_citations,
        patents=total_patents,
    )


def build_display_values(
    totals: MetricsTotals,
    gs_metrics: SourceMetrics,
    gp_metrics: SourceMetrics,
    cnki_metrics: SourceMetrics,
) -> MetricsDisplay:
    """
    按每项指标各自的来源实况生成展示文本：
    - 论文与引用依赖 Google Scholar + CNKI：两者均为 live/manual_calibrated 时展示精确值，否则加 '+'；
    - 专利依赖 Google Scholar + Google Patents：两者均为 live 时直接展示精确数字（如 24）。
    """
    cnki_ready = cnki_metrics.status in ("live", "manual_calibrated")
    gs_live = gs_metrics.status == "live"
    gp_live = gp_metrics.status == "live"

    paper_suffix = "" if (gs_live and cnki_ready) else "+"
    citation_suffix = "" if (gs_live and cnki_ready) else "+"
    patent_suffix = "" if (gs_live and gp_live) else "+"

    return MetricsDisplay(
        papers=f"{totals.papers}{paper_suffix}",
        citations=f"{totals.citations}{citation_suffix}",
        patents=f"{totals.patents}{patent_suffix}",
    )


def create_default_document(
    scholar_user_id: str,
    author_name_zh: str = DEFAULT_AUTHOR_NAME_ZH,
) -> MetricsDocument:
    """当本地尚无 metrics.json 时，构造一份基于已知公开记录的安全初始基线文档。"""
    now_str = utc_now_iso()
    profile_url = f"https://scholar.google.com/citations?user={scholar_user_id}"
    patents_url = f"https://patents.google.com/?inventor={urllib.parse.quote(author_name_zh)}"

    gs = SourceMetrics(
        papers=13,
        citations=130,
        patents=1,
        status="baseline",
        fetched_at=now_str,
        profile_url=profile_url,
    )
    gp = SourceMetrics(
        papers=0,
        citations=0,
        patents=23,
        status="baseline",
        fetched_at=now_str,
        profile_url=patents_url,
    )
    # 已知中文公开论文：光学学报(2025)、光通信研究(2022)、硕士学位论文(2023)；其中光学学报与 GS 重叠 1 篇
    cnki = SourceMetrics(
        papers=3,
        citations=0,
        patents=0,
        status="baseline",
        fetched_at=now_str,
        note="CNKI/万方对无头请求有 403/验证码拦截，默认记录已知中文发表；可用 CLI 参数校准。",
    )
    overlap = OverlapConfig(papers=1, citations=0, patents=0)
    totals = compute_totals(gs, gp, cnki, overlap)
    display = build_display_values(totals, gs, gp, cnki)
    return MetricsDocument(
        updated_at=now_str,
        deduplicate_overlap=overlap,
        totals=totals,
        display=display,
        google_scholar=gs,
        google_patents=gp,
        cnki=cnki,
    )


def load_existing_document(
    json_path: Path,
    scholar_user_id: str,
    author_name_zh: str = DEFAULT_AUTHOR_NAME_ZH,
) -> MetricsDocument:
    """从已有 metrics.json 加载强类型文档；若文件不存在或损坏则返回默认基线。"""
    default_doc = create_default_document(scholar_user_id, author_name_zh)
    if not json_path.exists():
        return default_doc

    try:
        raw_text = json_path.read_text(encoding="utf-8")
        raw_obj = json.loads(raw_text)
    except (OSError, json.JSONDecodeError):
        return default_doc

    overlap_raw = raw_obj.get("deduplicate_overlap", {})
    overlap = OverlapConfig(
        papers=parse_non_negative_int(overlap_raw.get("papers"), default_doc.deduplicate_overlap.papers),
        citations=parse_non_negative_int(overlap_raw.get("citations"), 0),
        patents=parse_non_negative_int(overlap_raw.get("patents"), 0),
    )

    sources_raw = raw_obj.get("sources", {})
    gs_raw = sources_raw.get("google_scholar", {})
    gp_raw = sources_raw.get("google_patents", {})
    cnki_raw = sources_raw.get("cnki", {})

    gs = SourceMetrics(
        papers=parse_non_negative_int(gs_raw.get("papers"), default_doc.google_scholar.papers),
        citations=parse_non_negative_int(gs_raw.get("citations"), default_doc.google_scholar.citations),
        patents=parse_non_negative_int(gs_raw.get("patents"), default_doc.google_scholar.patents),
        status=str(gs_raw.get("status", default_doc.google_scholar.status)),
        fetched_at=str(gs_raw.get("fetched_at", default_doc.google_scholar.fetched_at)),
        profile_url=str(gs_raw.get("profile_url", default_doc.google_scholar.profile_url)),
        note=str(gs_raw.get("note", "")),
    )
    gp = SourceMetrics(
        papers=0,
        citations=0,
        patents=parse_non_negative_int(gp_raw.get("patents"), default_doc.google_patents.patents),
        status=str(gp_raw.get("status", default_doc.google_patents.status)),
        fetched_at=str(gp_raw.get("fetched_at", default_doc.google_patents.fetched_at)),
        profile_url=str(gp_raw.get("profile_url", default_doc.google_patents.profile_url)),
        note=str(gp_raw.get("note", "")),
    )
    cnki = SourceMetrics(
        papers=parse_non_negative_int(cnki_raw.get("papers"), default_doc.cnki.papers),
        citations=parse_non_negative_int(cnki_raw.get("citations"), default_doc.cnki.citations),
        patents=parse_non_negative_int(cnki_raw.get("patents"), default_doc.cnki.patents),
        status=str(cnki_raw.get("status", default_doc.cnki.status)),
        fetched_at=str(cnki_raw.get("fetched_at", default_doc.cnki.fetched_at)),
        profile_url=str(cnki_raw.get("profile_url", "")),
        note=str(cnki_raw.get("note", "")),
    )

    totals = compute_totals(gs, gp, cnki, overlap)
    display = build_display_values(totals, gs, gp, cnki)
    return MetricsDocument(
        updated_at=str(raw_obj.get("updated_at", default_doc.updated_at)),
        deduplicate_overlap=overlap,
        totals=totals,
        display=display,
        google_scholar=gs,
        google_patents=gp,
        cnki=cnki,
    )


def serialize_source(source: SourceMetrics) -> dict:
    """将单个 SourceMetrics 转为干净的可序列化字典（省略空字符串可选字段）。"""
    payload = {
        "papers": source.papers,
        "citations": source.citations,
        "patents": source.patents,
        "status": source.status,
        "fetched_at": source.fetched_at,
    }
    if source.profile_url:
        payload["profile_url"] = source.profile_url
    if source.note:
        payload["note"] = source.note
    return payload


def serialize_document(doc: MetricsDocument) -> str:
    """将强类型 MetricsDocument 序列化为格式整洁的 JSON 字符串。"""
    output = {
        "updated_at": doc.updated_at,
        "deduplicate_overlap": {
            "papers": doc.deduplicate_overlap.papers,
            "citations": doc.deduplicate_overlap.citations,
            "patents": doc.deduplicate_overlap.patents,
        },
        "totals": {
            "papers": doc.totals.papers,
            "citations": doc.totals.citations,
            "patents": doc.totals.patents,
        },
        "display": {
            "papers": doc.display.papers,
            "citations": doc.display.citations,
            "patents": doc.display.patents,
        },
        "sources": {
            "google_scholar": serialize_source(doc.google_scholar),
            "google_patents": serialize_source(doc.google_patents),
            "cnki": serialize_source(doc.cnki),
        },
    }
    return json.dumps(output, ensure_ascii=False, indent=2) + "\n"


def http_get_text(url: str) -> str:
    """
    发起只读 HTTP GET 请求并返回 UTF-8 解码文本。

    实现说明：
    - 优先调用系统 curl（原生 HTTP/2 与标准 TLS 握手，显著减少 Google Scholar 误判 403）；
    - 若环境无 curl，则自动回退到 Python 标准库 urllib.request。
    """
    curl_path = shutil.which("curl")
    if curl_path:
        result = subprocess.run(
            [
                curl_path,
                "-sS",
                "-L",
                "--fail",
                "--compressed",
                "--max-time",
                str(HTTP_TIMEOUT_SECONDS),
                "-A",
                USER_AGENT,
                "-H",
                "Accept-Language: en-US,en;q=0.9,zh-CN;q=0.8",
                url,
            ],
            capture_output=True,
            text=True,
            errors="ignore",
            check=False,
        )
        if result.returncode == 0 and result.stdout:
            return result.stdout

    request = urllib.request.Request(
        url,
        headers={
            "User-Agent": USER_AGENT,
            "Accept-Language": "en-US,en;q=0.9,zh-CN;q=0.8",
        },
    )
    with urllib.request.urlopen(request, timeout=HTTP_TIMEOUT_SECONDS) as response:
        raw_bytes = response.read()
    return raw_bytes.decode("utf-8", errors="ignore")


def parse_google_scholar_html(page_html: str) -> Optional[Tuple[int, int, int]]:
    """
    从 Google Scholar 个人主页 HTML 中提取（论文数, 总引用数, 专利数）。

    若页面包含验证码提示或缺少关键 DOM 节点，返回 None 以便外层安全降级。
    """
    lower_html = page_html.lower()
    if "gs_captcha" in lower_html or "unusual traffic" in lower_html:
        return None

    # 提取右上角统计表第一行第一列：总引用数（All Citations）
    citation_matches = re.findall(r'<td class="gsc_rsb_std">([\d,]+)</td>', page_html)
    if not citation_matches:
        return None
    total_citations = parse_non_negative_int(citation_matches[0], -1)
    if total_citations < 0:
        return None

    # 逐行解析成果列表，拆分论文条目与专利条目
    row_matches = re.findall(r'<tr class="gsc_a_tr">(.*?)</tr>', page_html, re.DOTALL)
    paper_count = 0
    patent_count = 0
    for row_html in row_matches:
        # 兼容 class 与 href 任意先后顺序，避免属性顺序变化导致漏抓
        anchor_match = re.search(
            r'<a\b([^>]*\bclass="[^"]*\bgsc_a_at\b[^"]*"[^>]*)>(.*?)</a>',
            row_html,
            re.DOTALL,
        )
        if not anchor_match:
            continue

        anchor_attrs = anchor_match.group(1)
        href_match = re.search(r'\bhref="([^"]*)"', anchor_attrs)
        item_link = html.unescape(href_match.group(1)) if href_match else ""
        item_title = html.unescape(re.sub(r"<[^>]+>", "", anchor_match.group(2))).strip()

        # 第二行灰字通常为期刊/会议或专利号信息
        gray_divs = re.findall(r'<div class="gs_gray">(.*?)</div>', row_html, re.DOTALL)
        pub_info = ""
        if len(gray_divs) >= 2:
            pub_info = html.unescape(re.sub(r"<[^>]+>", "", gray_divs[1])).strip()

        if is_patent_entry(item_title, pub_info, item_link):
            patent_count += 1
        else:
            paper_count += 1

    if paper_count == 0 and patent_count == 0:
        return None
    return paper_count, total_citations, patent_count


def parse_serpapi_scholar_json(payload_text: str) -> Optional[Tuple[int, int, int]]:
    """从 SerpApi google_scholar_author 响应 JSON 中提取（论文数, 总引用数, 专利数）。"""
    try:
        data = json.loads(payload_text)
    except json.JSONDecodeError:
        return None

    cited_by = data.get("cited_by", {})
    table_rows = cited_by.get("table", [])
    if not table_rows:
        return None
    citations_block = table_rows[0].get("citations", {})
    total_citations = parse_non_negative_int(citations_block.get("all"), -1)
    if total_citations < 0:
        return None

    articles = data.get("articles", [])
    paper_count = 0
    patent_count = 0
    for article in articles:
        title = str(article.get("title", ""))
        pub_info = str(article.get("publication", ""))
        link = str(article.get("link", ""))
        if is_patent_entry(title, pub_info, link):
            patent_count += 1
        else:
            paper_count += 1

    if paper_count == 0 and patent_count == 0:
        return None
    return paper_count, total_citations, patent_count


def parse_google_patents_xhr(payload_text: str) -> Optional[int]:
    """从 Google Patents XHR 查询响应中提取匹配专利总数。"""
    try:
        data = json.loads(payload_text)
    except json.JSONDecodeError:
        return None

    results = data.get("results")
    if not isinstance(results, dict):
        return None
    total_count = parse_non_negative_int(results.get("total_num_results"), -1)
    return total_count if total_count >= 0 else None


def fetch_google_scholar(
    scholar_user_id: str,
    previous: SourceMetrics,
    serpapi_key: Optional[str],
) -> SourceMetrics:
    """拉取 Google Scholar 最新指标；若失败则完整保留上一次有效快照（防归零）。"""
    now_str = utc_now_iso()
    profile_url = f"https://scholar.google.com/citations?user={scholar_user_id}"

    # 优先使用 SerpApi（GitHub Actions 云端环境最稳定）
    if serpapi_key:
        query = urllib.parse.urlencode(
            {
                "engine": "google_scholar_author",
                "author_id": scholar_user_id,
                "num": "100",
                "api_key": serpapi_key,
            }
        )
        api_url = f"https://serpapi.com/search.json?{query}"
        try:
            response_text = http_get_text(api_url)
            parsed = parse_serpapi_scholar_json(response_text)
            if parsed is not None:
                papers, citations, patents = parsed
                return SourceMetrics(
                    papers=papers,
                    citations=citations,
                    patents=patents,
                    status="live",
                    fetched_at=now_str,
                    profile_url=profile_url,
                    note="synced via SerpApi",
                )
        except (urllib.error.URLError, TimeoutError, OSError):
            pass

    # 未配置 SerpApi 或调用失败时，直连 Google Scholar 公开个人主页
    direct_url = (
        f"https://scholar.google.com/citations?user={urllib.parse.quote(scholar_user_id)}"
        "&hl=en&cstart=0&pagesize=100"
    )
    try:
        page_html = http_get_text(direct_url)
        parsed = parse_google_scholar_html(page_html)
        if parsed is not None:
            papers, citations, patents = parsed
            return SourceMetrics(
                papers=papers,
                citations=citations,
                patents=patents,
                status="live",
                fetched_at=now_str,
                profile_url=profile_url,
                note="synced via Google Scholar",
            )
    except (urllib.error.URLError, TimeoutError, OSError):
        pass

    # 抓取失败或被限流时，保留上一次有效指标，绝不覆写为 0
    return SourceMetrics(
        papers=previous.papers,
        citations=previous.citations,
        patents=previous.patents,
        status="cached_fallback",
        fetched_at=previous.fetched_at,
        profile_url=profile_url,
        note="保留上一次有效值（本次 Google Scholar 请求受限或超时）",
    )


def fetch_google_patents(
    author_name_zh: str,
    previous: SourceMetrics,
) -> SourceMetrics:
    """
    通过 Google Patents 公开查询接口按中文发明人姓名拉取专利总数（含 CN 与 PCT 申请）。
    失败时保留上一次有效快照，绝不归零。
    """
    now_str = utc_now_iso()
    profile_url = f"https://patents.google.com/?inventor={urllib.parse.quote(author_name_zh)}"
    xhr_url = (
        "https://patents.google.com/xhr/query?url="
        + urllib.parse.quote(f"inventor={author_name_zh}&num=50")
        + "&exp="
    )
    try:
        payload_text = http_get_text(xhr_url)
        patent_count = parse_google_patents_xhr(payload_text)
        if patent_count is not None and patent_count > 0:
            return SourceMetrics(
                papers=0,
                citations=0,
                patents=patent_count,
                status="live",
                fetched_at=now_str,
                profile_url=profile_url,
                note=f"synced via Google Patents (inventor={author_name_zh})",
            )
    except (urllib.error.URLError, TimeoutError, OSError):
        pass

    return SourceMetrics(
        papers=0,
        citations=0,
        patents=previous.patents,
        status="cached_fallback",
        fetched_at=previous.fetched_at,
        profile_url=profile_url,
        note="保留上一次有效值（本次 Google Patents 请求受限或超时）",
    )


def parse_cnki_scholar_html(page_html: str) -> Optional[Tuple[int, int, int]]:
    """
    从 CNKI 学者主页 HTML 中提取公开的（文献数, 总被引频次, 专利数）。

    注意：CNKI 对海外 IP 与无头请求常返回 403 或验证码页，检测到异常时返回 None。
    """
    lower_html = page_html.lower()
    if "verify" in lower_html or "captcha" in lower_html or "安全验证" in page_html:
        return None

    papers_match = re.search(r"总发文量[^0-9]{0,40}(\d+)", page_html)
    citations_match = re.search(r"总被引频次[^0-9]{0,40}(\d+)", page_html)
    patents_match = re.search(r"专利[^0-9]{0,30}(\d+)", page_html)

    if not papers_match and not citations_match:
        return None

    papers = parse_non_negative_int(papers_match.group(1), 0) if papers_match else 0
    citations = parse_non_negative_int(citations_match.group(1), 0) if citations_match else 0
    patents = parse_non_negative_int(patents_match.group(1), 0) if patents_match else 0
    return papers, citations, patents


def fetch_cnki(
    cnki_profile_url: Optional[str],
    previous: SourceMetrics,
) -> SourceMetrics:
    """尝试拉取中国知网（CNKI）指标；若未配置主页或触发反爬，则保留上一次有效值。"""
    target_url = cnki_profile_url or previous.profile_url
    if target_url:
        try:
            page_html = http_get_text(target_url)
            parsed = parse_cnki_scholar_html(page_html)
            if parsed is not None:
                papers, citations, patents = parsed
                return SourceMetrics(
                    papers=papers,
                    citations=citations,
                    patents=patents,
                    status="live",
                    fetched_at=utc_now_iso(),
                    profile_url=target_url,
                    note="synced via CNKI scholar profile",
                )
        except (urllib.error.URLError, TimeoutError, OSError):
            pass

    return SourceMetrics(
        papers=previous.papers,
        citations=previous.citations,
        patents=previous.patents,
        status="cached_fallback" if target_url else previous.status,
        fetched_at=previous.fetched_at,
        profile_url=target_url,
        note=previous.note or "CNKI 受 403/验证码限制，沿用上次有效值（可用 CLI 参数校准）",
    )


def apply_manual_overrides(
    cnki_metrics: SourceMetrics,
    overlap: OverlapConfig,
    args: argparse.Namespace,
) -> Tuple[SourceMetrics, OverlapConfig]:
    """应用用户在命令行中显式指定的 CNKI 校准值与多源去重参数。"""
    updated_cnki = SourceMetrics(
        papers=args.cnki_papers if args.cnki_papers is not None else cnki_metrics.papers,
        citations=args.cnki_citations if args.cnki_citations is not None else cnki_metrics.citations,
        patents=args.cnki_patents if args.cnki_patents is not None else cnki_metrics.patents,
        status=cnki_metrics.status,
        fetched_at=cnki_metrics.fetched_at,
        profile_url=args.cnki_url if args.cnki_url else cnki_metrics.profile_url,
        note=cnki_metrics.note,
    )

    # 若用户显式传入任意一项 CNKI 校准数值，标记为 manual_calibrated 并刷新时间戳
    if (
        args.cnki_papers is not None
        or args.cnki_citations is not None
        or args.cnki_patents is not None
    ):
        updated_cnki.status = "manual_calibrated"
        updated_cnki.fetched_at = utc_now_iso()
        updated_cnki.note = "通过 scripts/update_metrics.py 手动校准"

    updated_overlap = OverlapConfig(
        papers=args.overlap_papers if args.overlap_papers is not None else overlap.papers,
        citations=args.overlap_citations if args.overlap_citations is not None else overlap.citations,
        patents=args.overlap_patents if args.overlap_patents is not None else overlap.patents,
    )
    return updated_cnki, updated_overlap


def non_negative_int_arg(raw_value: str) -> int:
    """argparse 校验器：确保命令行传入的计数参数为非负整数。"""
    try:
        parsed = int(raw_value)
    except ValueError as exc:
        raise argparse.ArgumentTypeError(f"必须为整数，当前输入：{raw_value}") from exc
    if parsed < 0:
        raise argparse.ArgumentTypeError(f"不能为负数，当前输入：{parsed}")
    return parsed


def has_meaningful_change(old_doc: MetricsDocument, new_doc: MetricsDocument) -> bool:
    """
    判断新旧指标文档在实质数值、去重配置或来源状态上是否发生变化。

    用途：若无实质变动，沿用旧 updated_at 并跳过写盘，避免 GitHub Actions 产生空提交。
    """
    return (
        old_doc.totals != new_doc.totals
        or old_doc.display != new_doc.display
        or old_doc.deduplicate_overlap != new_doc.deduplicate_overlap
        or old_doc.google_scholar.papers != new_doc.google_scholar.papers
        or old_doc.google_scholar.citations != new_doc.google_scholar.citations
        or old_doc.google_scholar.patents != new_doc.google_scholar.patents
        or old_doc.google_scholar.status != new_doc.google_scholar.status
        or old_doc.google_patents.patents != new_doc.google_patents.patents
        or old_doc.google_patents.status != new_doc.google_patents.status
        or old_doc.cnki.papers != new_doc.cnki.papers
        or old_doc.cnki.citations != new_doc.cnki.citations
        or old_doc.cnki.patents != new_doc.cnki.patents
        or old_doc.cnki.status != new_doc.cnki.status
    )


def build_arg_parser() -> argparse.ArgumentParser:
    """定义命令行参数解析器。"""
    parser = argparse.ArgumentParser(
        description="更新个人主页的学术指标（Google Scholar + Google Patents + CNKI）。"
    )
    parser.add_argument(
        "--repo-root",
        type=Path,
        default=Path(__file__).resolve().parent.parent,
        help="仓库根目录路径（默认自动定位到脚本上级目录）",
    )
    parser.add_argument(
        "--scholar-id",
        default=DEFAULT_SCHOLAR_USER_ID,
        help=f"Google Scholar 用户 ID（默认：{DEFAULT_SCHOLAR_USER_ID}）",
    )
    parser.add_argument(
        "--author-zh",
        default=DEFAULT_AUTHOR_NAME_ZH,
        help=f"中文作者/发明人姓名（用于 Google Patents 实时查询，默认：{DEFAULT_AUTHOR_NAME_ZH}）",
    )
    parser.add_argument(
        "--cnki-url",
        default=os.environ.get("CNKI_PROFILE_URL", ""),
        help="可选：个人 CNKI 学者主页链接（也可通过环境变量 CNKI_PROFILE_URL 指定）",
    )
    parser.add_argument("--cnki-papers", type=non_negative_int_arg, default=None, help="手动校准 CNKI 论文数")
    parser.add_argument("--cnki-citations", type=non_negative_int_arg, default=None, help="手动校准 CNKI 引用数")
    parser.add_argument("--cnki-patents", type=non_negative_int_arg, default=None, help="手动校准 CNKI 专利数")
    parser.add_argument("--overlap-papers", type=non_negative_int_arg, default=None, help="多源重复论文扣减数")
    parser.add_argument("--overlap-citations", type=non_negative_int_arg, default=None, help="多源重复引用扣减数")
    parser.add_argument("--overlap-patents", type=non_negative_int_arg, default=None, help="多源重复专利扣减数")
    parser.add_argument(
        "--skip-network",
        action="store_true",
        help="跳过联网请求，仅使用本地缓存与命令行校准参数重新计算汇总",
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="仅打印将要生成的 JSON，不实际写入仓库文件",
    )
    return parser


def main(argv: Optional[List[str]] = None) -> int:
    """脚本主入口：加载基线 -> 拉取/校准多源数据 -> 汇总 -> 落盘。"""
    parser = build_arg_parser()
    args = parser.parse_args(argv)

    repo_root: Path = args.repo_root
    data_metrics_path = repo_root / DATA_METRICS_REL_PATH
    assets_metrics_path = repo_root / ASSETS_METRICS_REL_PATH

    # 1. 加载上一次有效数据，作为本次容错基线
    existing_doc = load_existing_document(data_metrics_path, args.scholar_id, args.author_zh)

    # 2. 按需拉取线上数据源（若 --skip-network 则直接沿用基线）
    if args.skip_network:
        gs_metrics = existing_doc.google_scholar
        gp_metrics = existing_doc.google_patents
        cnki_metrics = existing_doc.cnki
    else:
        serpapi_key = os.environ.get("SERPAPI_API_KEY", "").strip() or None
        gs_metrics = fetch_google_scholar(
            scholar_user_id=args.scholar_id,
            previous=existing_doc.google_scholar,
            serpapi_key=serpapi_key,
        )
        gp_metrics = fetch_google_patents(
            author_name_zh=args.author_zh,
            previous=existing_doc.google_patents,
        )
        cnki_metrics = fetch_cnki(
            cnki_profile_url=args.cnki_url.strip() or None,
            previous=existing_doc.cnki,
        )

    # 3. 叠加命令行手动校准值与多源去重参数
    cnki_metrics, overlap = apply_manual_overrides(
        cnki_metrics=cnki_metrics,
        overlap=existing_doc.deduplicate_overlap,
        args=args,
    )

    # 4. 汇总并构建输出文档；仅在有实质变动时刷新顶层 updated_at
    totals = compute_totals(gs_metrics, gp_metrics, cnki_metrics, overlap)
    display = build_display_values(totals, gs_metrics, gp_metrics, cnki_metrics)
    candidate_doc = MetricsDocument(
        updated_at=existing_doc.updated_at,
        deduplicate_overlap=overlap,
        totals=totals,
        display=display,
        google_scholar=gs_metrics,
        google_patents=gp_metrics,
        cnki=cnki_metrics,
    )
    changed = has_meaningful_change(existing_doc, candidate_doc)
    if changed:
        candidate_doc.updated_at = utc_now_iso()

    serialized = serialize_document(candidate_doc)

    if args.dry_run:
        sys.stdout.write(serialized)
        return 0

    # 5. 若仓库已有两份完全一致的文件且本次无实质变化，跳过写入避免空提交
    if (
        not changed
        and data_metrics_path.exists()
        and assets_metrics_path.exists()
        and data_metrics_path.read_text(encoding="utf-8") == assets_metrics_path.read_text(encoding="utf-8")
    ):
        print("[update_metrics] 指标无变化，跳过文件写入。")
        return 0

    # 同时写入 _data 与 assets/data，确保构建期与前端运行期数据完全一致
    data_metrics_path.parent.mkdir(parents=True, exist_ok=True)
    assets_metrics_path.parent.mkdir(parents=True, exist_ok=True)
    data_metrics_path.write_text(serialized, encoding="utf-8")
    assets_metrics_path.write_text(serialized, encoding="utf-8")
    print(
        f"[update_metrics] 已更新指标：papers={totals.papers}, "
        f"citations={totals.citations}, patents={totals.patents}"
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
