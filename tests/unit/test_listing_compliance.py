import unittest

from douyin_ops_agent.reports.listing_compliance import check_listing


class ListingComplianceTest(unittest.TestCase):
    def test_detects_forbidden_words_image_issues_and_generates_safe_titles(self):
        draft = {
            "brand": "英氏",
            "product_name": "宝宝折叠浴盆",
            "category": "母婴用品",
            "selling_points": ["可折叠", "防滑", "PP+TPE材质"],
            "long_tail_keywords": ["新生儿", "大号"],
            "title": "英氏宝宝折叠浴盆 全网最低价 最安全 新生儿可用",
            "guide_title": "英氏宝宝折叠浴盆",
            "sku_options": [
                {"name": "蓝色大号", "gift": "魔芋刷", "mechanism": "拍一发999"},
            ],
            "images": [
                {"kind": "main", "width": 700, "height": 700, "product_ratio": 0.72},
                {"kind": "white", "width": 800, "height": 800, "product_ratio": 0.68},
            ],
            "attributes": {"材质": "PP+TPE", "适用年龄": "0-8岁"},
        }

        report = check_listing(draft)

        self.assertTrue(report["requires_manual_review"])
        violation_codes = [item["code"] for item in report["violations"]]
        self.assertIn("FORBIDDEN_WORD", violation_codes)
        self.assertIn("MAIN_IMAGE_SIZE", violation_codes)
        self.assertIn("WHITE_IMAGE_RATIO", violation_codes)
        self.assertTrue(all(len(title) <= 30 for title in report["title_suggestions"]))
        self.assertTrue(all(len(title) <= 12 for title in report["guide_title_suggestions"]))
        self.assertIn("核心卖点", report["sku_copy"][0])


if __name__ == "__main__":
    unittest.main()
