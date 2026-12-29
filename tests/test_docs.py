"""Small regression checks for the documentation hub.

The Oracle figures below were verified against the official OCI Always Free
resources page on 2026-12-08. If a provider changes its free tier, update the
guide and this test together instead of silently letting the guide go stale.
"""

import re
import unittest
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
GUIDE = ROOT / "docs" / "FREE-TIERS-CN.md"
README = ROOT / "README.md"

ORACLE_SOURCE = (
    "https://docs.oracle.com/en-us/iaas/Content/FreeTier/"
    "freetier_topic-Always_Free_Resources.htm"
)


class DocsTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.guide = GUIDE.read_text(encoding="utf-8")

    def test_markdown_links_have_http_targets(self):
        targets = re.findall(r"\]\(([^)]+)\)", self.guide)
        self.assertGreater(len(targets), 40, "guide links were not parsed")
        for target in targets:
            parts = urlsplit(target)
            self.assertIn(parts.scheme, ("http", "https"), target)
            self.assertTrue(parts.netloc, target)

    def test_oracle_figures_are_current(self):
        rows = [line for line in self.guide.splitlines() if line.startswith("| [Oracle Cloud]")]
        self.assertEqual(len(rows), 1, "expected exactly one Oracle Cloud row")
        row = rows[0]
        for expected in (
            ORACLE_SOURCE,
            "1,500 OCPU·时",
            "9,000 GB·时",
            "2 OCPU + 12GB",
            "20GB 对象/归档存储",
        ):
            self.assertIn(expected, row, expected)
        for stale in ("4 核 ARM", "24GB 内存", "对象存储 10GB"):
            self.assertNotIn(stale, row, stale)

    def test_gemini_free_tier_limits_are_current(self):
        """Gemma 4 has a 16k input-token/min cap that was once missing."""
        row = next(
            line for line in self.guide.splitlines()
            if line.startswith("- [Google AI Studio]")
        )
        for expected in (
            "Gemini 3.5 Flash",
            "Gemini 3 Flash",
            "Gemma 4",
            "25 万输入 token/分钟",
            "1.6 万输入 token/分钟",
        ):
            self.assertIn(expected, row, expected)

    def test_upstream_star_snapshot_is_current(self):
        """Upstream star count snapshot must not silently go stale."""
        self.assertIn("146k+ stars", self.guide)
        self.assertNotIn("145k+ stars", self.guide)
        self.assertNotIn("144k+ stars", self.guide)

    def test_database_free_tiers_match_vendor_pricing(self):
        """Turso and Neon free tiers were corrected against official pricing on 2026-12-29."""
        lines = self.guide.splitlines()
        neon = next(line for line in lines if line.startswith("- [Neon]"))
        turso = next(line for line in lines if line.startswith("- [Turso]"))
        for expected in ("100 项目", "1GB Postgres 存储", "10 个分支", "100 CU-hours"):
            self.assertIn(expected, neon, expected)
        self.assertNotIn("0.5GB", neon)
        for expected in ("5GB 总存储", "100 数据库", "5 亿行读", "1000 万行写", "3GB 同步"):
            self.assertIn(expected, turso, expected)
        for stale in ("9GB 总存储", "500 数据库", "10 亿行读"):
            self.assertNotIn(stale, turso, stale)

    def test_security_link_resolves(self):
        readme = README.read_text(encoding="utf-8")
        self.assertIn("[SECURITY.md](SECURITY.md)", readme)
        self.assertTrue((ROOT / "SECURITY.md").is_file())


if __name__ == "__main__":
    unittest.main()
