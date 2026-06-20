import unittest

from douyin_ops_agent.agent_orchestrator import Orchestrator


class OrchestratorTest(unittest.TestCase):
    def test_rejects_prohibited_actions(self):
        result = Orchestrator().handle("帮我安排补单节奏", {})

        self.assertEqual(result["status"], "rejected")
        self.assertEqual(result["risk_level"], "L4")
        self.assertIn("合规冷启动", result["message"])

    def test_routes_listing_requests(self):
        payload = {
            "draft": {
                "brand": "英氏",
                "product_name": "宝宝折叠浴盆",
                "category": "母婴用品",
                "selling_points": ["可折叠", "防滑"],
                "long_tail_keywords": ["新生儿"],
                "title": "英氏宝宝折叠浴盆",
                "guide_title": "折叠浴盆",
                "sku_options": [{"name": "蓝色大号"}],
                "images": [{"kind": "main", "width": 800, "height": 800, "product_ratio": 0.82}],
                "attributes": {},
            }
        }

        result = Orchestrator().handle("检查这个商品上架草稿", payload)

        self.assertEqual(result["agent"], "listing_compliance")
        self.assertEqual(result["status"], "ok")
        self.assertIn("title_suggestions", result["output"])


if __name__ == "__main__":
    unittest.main()
