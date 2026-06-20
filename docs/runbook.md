# MVP 运行手册

## 本地验证

```bash
python3 -m unittest discover -s tests/unit -p 'test_*.py'
```

## 日报数据导入验证

```bash
python3 - <<'PY'
from pathlib import Path
from douyin_ops_agent.connectors.csv_importer import parse_daily_metrics_csv
from douyin_ops_agent.reports.daily_report import generate_daily_report

rows = parse_daily_metrics_csv(Path("tests/fixtures/daily_metrics.csv").read_text())
print(generate_daily_report("demo-shop", rows))
PY
```

## API 启动

```bash
python3 -m pip install -e '.[api]'
uvicorn services.api.main:app --reload
```

## 合规处理

- L0 查询和报告可以自动执行。
- L1 草稿可以自动生成，但由运营决定是否采纳。
- L2/L3 外部动作必须进入审批。
- L4 禁止动作直接拒绝，并给出合规替代方案。
