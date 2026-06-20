import unittest

from douyin_ops_agent.connectors.csv_importer import parse_daily_metrics_csv


class CsvImporterTest(unittest.TestCase):
    def test_parses_daily_metrics_with_chinese_headers(self):
        content = "\n".join(
            [
                "日期,GMV,曝光,点击,订单数,退款率,体验分",
                "2026-05-15,620,8400,610,45,0.04,4.55",
            ]
        )

        rows = parse_daily_metrics_csv(content)

        self.assertEqual(rows[0]["date"], "2026-05-15")
        self.assertEqual(rows[0]["gmv"], 620.0)
        self.assertEqual(rows[0]["exposure"], 8400.0)
        self.assertEqual(rows[0]["orders"], 45.0)
        self.assertEqual(rows[0]["experience_score"], 4.55)


if __name__ == "__main__":
    unittest.main()
