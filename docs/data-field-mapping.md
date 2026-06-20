# 数据字段映射

## 罗盘/日报导入

| 原始字段 | 标准字段 | 类型 | 说明 |
| --- | --- | --- | --- |
| 日期 | `date` | string | `YYYY-MM-DD` |
| GMV | `gmv` | number | 当日成交金额 |
| 曝光 | `exposure` | number | 当日曝光量 |
| 点击 | `click` | number | 当日点击量 |
| 订单数 | `orders` | number | 当日成交订单数 |
| 退款率 | `refund_rate` | number | 0-1 小数 |
| 体验分 | `experience_score` | number | 店铺体验分 |

## 指标计算

| 指标 | 公式 |
| --- | --- |
| 点击率 CTR | `click / exposure` |
| 转化率 | `orders / click` |
| GMV 7 日均值 | 当前日之前最多 7 天 GMV 平均值 |

## 导入要求

- CSV 第一行必须是表头。
- 支持中文表头和部分英文表头。
- 暂时不处理跨店混合文件；一个文件对应一个店铺和一个数据口径。
