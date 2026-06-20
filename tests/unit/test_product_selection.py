import unittest

from douyin_ops_agent.reports.product_selection import rank_candidates


class ProductSelectionTest(unittest.TestCase):
    def test_filters_high_risk_candidates_and_ranks_viable_products(self):
        candidates = [
            {
                "name": "折叠宝宝浴盆",
                "category": "母婴用品",
                "price": 129,
                "trend_growth": 0.42,
                "gross_margin": 0.38,
                "competitor_count": 18,
                "top_concentration": 0.32,
                "content_score": 0.88,
                "primary_channel": "短视频",
                "requires_brand_auth": False,
                "has_brand_auth": True,
                "medical_claim_risk": False,
                "return_risk": 0.12,
            },
            {
                "name": "直播间低价湿巾",
                "category": "母婴用品",
                "price": 19.9,
                "trend_growth": 0.50,
                "gross_margin": 0.10,
                "competitor_count": 90,
                "top_concentration": 0.65,
                "content_score": 0.40,
                "primary_channel": "直播",
                "requires_brand_auth": False,
                "has_brand_auth": True,
                "medical_claim_risk": False,
                "return_risk": 0.20,
            },
            {
                "name": "宣称防湿疹沐浴露",
                "category": "母婴洗护",
                "price": 89,
                "trend_growth": 0.35,
                "gross_margin": 0.45,
                "competitor_count": 12,
                "top_concentration": 0.28,
                "content_score": 0.75,
                "primary_channel": "短视频",
                "requires_brand_auth": False,
                "has_brand_auth": True,
                "medical_claim_risk": True,
                "return_risk": 0.10,
            },
        ]

        report = rank_candidates(
            candidates,
            constraints={"store_has_livestream": False, "min_gross_margin": 0.25},
            top_n=5,
        )

        self.assertEqual(report["recommended"][0]["name"], "折叠宝宝浴盆")
        self.assertGreater(report["recommended"][0]["score"], 70)

        blocked = {item["name"]: item["block_reasons"] for item in report["blocked"]}
        self.assertIn("直播间低价湿巾", blocked)
        self.assertIn("同行主销渠道为直播且本店缺少直播能力", blocked["直播间低价湿巾"])
        self.assertIn("宣称防湿疹沐浴露", blocked)
        self.assertIn("存在医疗或功效夸大风险", blocked["宣称防湿疹沐浴露"])


if __name__ == "__main__":
    unittest.main()
