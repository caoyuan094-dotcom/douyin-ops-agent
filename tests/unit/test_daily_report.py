import unittest

from douyin_ops_agent.reports.daily_report import generate_daily_report


class DailyReportTest(unittest.TestCase):
    def test_flags_gmv_drop_with_evidence_and_actions(self):
        rows = [
            {"date": "2026-05-08", "gmv": 1000, "exposure": 10000, "click": 1000, "orders": 80, "refund_rate": 0.02, "experience_score": 4.75},
            {"date": "2026-05-09", "gmv": 1100, "exposure": 11000, "click": 1100, "orders": 88, "refund_rate": 0.02, "experience_score": 4.74},
            {"date": "2026-05-10", "gmv": 980, "exposure": 9800, "click": 980, "orders": 78, "refund_rate": 0.02, "experience_score": 4.72},
            {"date": "2026-05-11", "gmv": 1020, "exposure": 10100, "click": 1010, "orders": 82, "refund_rate": 0.03, "experience_score": 4.71},
            {"date": "2026-05-12", "gmv": 1040, "exposure": 10300, "click": 1030, "orders": 83, "refund_rate": 0.03, "experience_score": 4.70},
            {"date": "2026-05-13", "gmv": 1010, "exposure": 10200, "click": 1020, "orders": 81, "refund_rate": 0.03, "experience_score": 4.69},
            {"date": "2026-05-14", "gmv": 1050, "exposure": 10400, "click": 1040, "orders": 84, "refund_rate": 0.02, "experience_score": 4.68},
            {"date": "2026-05-15", "gmv": 620, "exposure": 8400, "click": 610, "orders": 45, "refund_rate": 0.04, "experience_score": 4.55},
        ]

        report = generate_daily_report("shop-001", rows)

        self.assertEqual(report["shop_id"], "shop-001")
        self.assertEqual(report["summary"]["date"], "2026-05-15")
        alert_codes = [alert["code"] for alert in report["alerts"]]
        self.assertIn("GMV_DROP", alert_codes)
        self.assertIn("EXPERIENCE_SCORE_RISK", alert_codes)

        gmv_alert = next(alert for alert in report["alerts"] if alert["code"] == "GMV_DROP")
        self.assertEqual(gmv_alert["rule_id"], "data_gmv_drop_001")
        self.assertLess(gmv_alert["evidence"]["current_gmv"], gmv_alert["evidence"]["baseline_gmv"] * 0.7)
        self.assertIn("拆分流量、点击率、转化率、客单价和退款", gmv_alert["action"])


if __name__ == "__main__":
    unittest.main()
