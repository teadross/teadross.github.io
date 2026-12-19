#!/usr/bin/env python3
"""
scripts/update_metrics.py 的单元测试。

运行方式：
  python3 -m unittest scripts/test_update_metrics.py -v
"""

import json
from pathlib import Path
import tempfile
import unittest

from scripts import update_metrics as um


class UpdateMetricsTestCase(unittest.TestCase):
    """验证指标解析、多源去重汇总与防归零降级逻辑。"""

    def test_parse_google_scholar_html_separates_papers_and_patents(self) -> None:
        """验证 Google Scholar HTML 解析能正确拆分论文与专利，并提取总引用数。"""
        sample_html = """
        <html><body>
          <table>
            <tr><td class="gsc_rsb_std">130</td><td class="gsc_rsb_std">130</td></tr>
          </table>
          <table>
            <tr class="gsc_a_tr">
              <td>
                <a href="/citations?view_op=view_citation&id=1" class="gsc_a_at">Clos Network for OXC</a>
                <div class="gs_gray">J Lin, G Shen</div>
                <div class="gs_gray">IEEE Communications Magazine, 2023</div>
              </td>
            </tr>
            <tr class="gsc_a_tr">
              <td>
                <a href="https://patents.google.com/patent/US12568026" class="gsc_a_at">Optical Switching Apparatus</a>
                <div class="gs_gray">J Lin, G Shen</div>
                <div class="gs_gray">US Patent 12,568,026, 2026</div>
              </td>
            </tr>
          </table>
        </body></html>
        """
        result = um.parse_google_scholar_html(sample_html)
        self.assertEqual(result, (1, 130, 1))

    def test_parse_google_scholar_html_rejects_captcha_page(self) -> None:
        """验证遇到验证码页面时返回 None，不产生脏数据。"""
        captcha_html = "<html><div id='gs_captcha_ccl'>unusual traffic</div></html>"
        self.assertIsNone(um.parse_google_scholar_html(captcha_html))

    def test_parse_google_scholar_html_handles_reversed_anchor_attributes(self) -> None:
        """验证 class 位于 href 之前时仍能正确提取论文与专利。"""
        reversed_html = """
        <html><body>
          <td class="gsc_rsb_std">99</td>
          <tr class="gsc_a_tr">
            <td>
              <a class="gsc_a_at" href="https://patents.google.com/patent/CN999">Switching Patent</a>
              <div class="gs_gray">J Lin</div>
              <div class="gs_gray">CN Patent 999</div>
            </td>
          </tr>
        </body></html>
        """
        self.assertEqual(um.parse_google_scholar_html(reversed_html), (0, 99, 1))

    def test_parse_serpapi_json(self) -> None:
        """验证 SerpApi JSON 响应解析逻辑。"""
        payload = json.dumps(
            {
                "cited_by": {"table": [{"citations": {"all": 142}}]},
                "articles": [
                    {
                        "title": "Paper A",
                        "publication": "IEEE JLT, 2022",
                        "link": "https://ieeexplore.ieee.org/1",
                    },
                    {
                        "title": "Patent B",
                        "publication": "CN Patent 114000000A",
                        "link": "https://scholar.google.com/patent",
                    },
                ],
            }
        )
        result = um.parse_serpapi_scholar_json(payload)
        self.assertEqual(result, (1, 142, 1))

    def test_parse_google_patents_xhr(self) -> None:
        """验证 Google Patents XHR JSON 专利总数解析逻辑。"""
        payload = json.dumps({"results": {"total_num_results": 23}})
        self.assertEqual(um.parse_google_patents_xhr(payload), 23)
        self.assertIsNone(um.parse_google_patents_xhr("invalid json"))

    def test_compute_totals_with_overlap_deduplication(self) -> None:
        """验证三源相加并扣减重叠量时的汇总与展示后缀规则。"""
        gs = um.SourceMetrics(13, 130, 1, "live", "2026-12-19T00:00:00Z")
        gp = um.SourceMetrics(0, 0, 23, "live", "2026-12-19T00:00:00Z")
        cnki = um.SourceMetrics(3, 10, 0, "manual_calibrated", "2026-12-19T00:00:00Z")
        overlap = um.OverlapConfig(papers=1, citations=0, patents=0)

        totals = um.compute_totals(gs, gp, cnki, overlap)
        self.assertEqual(totals, um.MetricsTotals(papers=15, citations=140, patents=24))

        display = um.build_display_values(totals, gs, gp, cnki)
        # 全部来源均就绪时展示精确数字，不带 '+'
        self.assertEqual(display, um.MetricsDisplay(papers="15", citations="140", patents="24"))

    def test_cli_skip_network_and_manual_calibration(self) -> None:
        """验证命令行跳过网络请求并手动校准 CNKI 后，能同步写入两份 JSON 文件。"""
        with tempfile.TemporaryDirectory() as tmp_dir:
            root = Path(tmp_dir)
            exit_code = um.main(
                [
                    "--repo-root",
                    str(root),
                    "--skip-network",
                    "--cnki-papers",
                    "4",
                    "--cnki-citations",
                    "12",
                    "--overlap-papers",
                    "1",
                ]
            )
            self.assertEqual(exit_code, 0)

            data_file = root / "_data/metrics.json"
            asset_file = root / "assets/data/metrics.json"
            self.assertTrue(data_file.exists())
            self.assertTrue(asset_file.exists())
            self.assertEqual(data_file.read_text("utf-8"), asset_file.read_text("utf-8"))

            parsed = json.loads(data_file.read_text("utf-8"))
            # 默认 GS 基线 papers=13, citations=130, patents=1；GP patents=23；叠加 CNKI 并扣减 overlap=1
            self.assertEqual(parsed["totals"]["papers"], 16)
            self.assertEqual(parsed["totals"]["citations"], 142)
            self.assertEqual(parsed["totals"]["patents"], 24)
            self.assertEqual(parsed["sources"]["cnki"]["status"], "manual_calibrated")

    def test_noop_run_preserves_existing_timestamp(self) -> None:
        """验证指标无实质变动时不改写 updated_at，避免 CI 产生无意义空提交。"""
        with tempfile.TemporaryDirectory() as tmp_dir:
            root = Path(tmp_dir)
            first_exit = um.main(["--repo-root", str(root), "--skip-network"])
            self.assertEqual(first_exit, 0)
            before = (root / "_data/metrics.json").read_text(encoding="utf-8")

            second_exit = um.main(["--repo-root", str(root), "--skip-network"])
            self.assertEqual(second_exit, 0)
            after = (root / "_data/metrics.json").read_text(encoding="utf-8")
            self.assertEqual(before, after)

    def test_negative_cli_override_rejected(self) -> None:
        """验证命令行传入负数校准值时立即报错退出。"""
        with self.assertRaises(SystemExit) as ctx:
            um.build_arg_parser().parse_args(["--cnki-papers", "-3"])
        self.assertNotEqual(ctx.exception.code, 0)


if __name__ == "__main__":
    unittest.main()
