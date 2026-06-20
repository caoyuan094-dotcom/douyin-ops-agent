import unittest

from services.api.main import landing_page_html


class ApiLandingTest(unittest.TestCase):
    def test_landing_page_links_to_available_endpoints(self):
        html = landing_page_html()

        self.assertIn("Douyin Ops Agent MVP", html)
        self.assertIn("/docs", html)
        self.assertIn("/health", html)
        self.assertIn("/orchestrate", html)

    def test_landing_page_is_operational_workbench(self):
        html = landing_page_html()

        self.assertIn("经营驾驶舱", html)
        self.assertIn("数据洞察", html)
        self.assertIn("选品评分", html)
        self.assertIn("上架合规", html)
        self.assertIn("合规红线", html)
        self.assertIn("runDataInsight", html)
        self.assertIn("runProductSelection", html)
        self.assertIn("runListingCompliance", html)
        self.assertIn("fetch('/orchestrate'", html)


if __name__ == "__main__":
    unittest.main()
