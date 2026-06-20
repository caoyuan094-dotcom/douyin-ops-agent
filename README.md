# Douyin Ops Agent MVP

> Commercial use: this repository is published for portfolio/demo evaluation. Commercial use or resale requires written permission. See `COMMERCIAL_USE.md`.

## Screenshots

![Douyin Ops Agent dashboard](assets/screenshots/dashboard.png)

**Workflow console**

![Douyin Ops Agent workflow console](assets/screenshots/workflow-console.png)

**Data insight result**

![Douyin Ops Agent data insight result](assets/screenshots/data-insight-result.png)

**Listing compliance result**

![Douyin Ops Agent listing compliance result](assets/screenshots/listing-compliance-result.png)

**Swagger API debugger**

![Douyin Ops Agent Swagger API](assets/screenshots/swagger-api.png)

This repository is the first runnable scaffold for the Douyin Ops Agent landing plan.

## What is implemented

- Data Insight workflow: daily metrics summary and alerts.
- Product Selection workflow: candidate scoring and forced risk filtering.
- Listing Compliance workflow: forbidden-word checks, image checks, title and SKU copy suggestions.
- Lightweight Orchestrator: routes MVP intents and rejects prohibited actions.
- CSV importer: parses Douyin/Compass-style daily metric exports.
- Optional FastAPI entrypoint for integration testing.

## Run tests

```bash
python3 -m unittest discover -s tests/unit -p 'test_*.py'
```

## Run the API

Double-click start on macOS:

1. Open this folder in Finder.
2. Double-click `启动抖店智能体.command`.
3. Wait until Terminal prints `API: http://127.0.0.1:<port>`.
4. Open that address in your browser.

The double-click launcher starts from port `8010` and automatically tries the next port if it is already in use.

Command-line start:

```bash
./start.sh
```

The script creates `.venv`, installs API dependencies, runs unit tests, and starts the API at `http://127.0.0.1:8000`.

Open these URLs after startup:

- `http://127.0.0.1:8000/` for the MVP landing page.
- `http://127.0.0.1:8000/docs` for the Swagger API debugger.
- `http://127.0.0.1:8000/health` for the health check.

When code changes are made, restart the running server with `Ctrl+C` and then run `./start.sh` again. For automatic reload during local development, start with:

```bash
RELOAD=1 ./start.sh
```

Override host or port:

```bash
PORT=8010 ./start.sh
AUTO_PORT=1 PORT=8010 ./start.sh
APP_HOST=0.0.0.0 PORT=8000 ./start.sh
```

Skip dependency installation when `.venv` is already ready:

```bash
NO_INSTALL=1 ./start.sh
```

Enable auto reload during development:

```bash
RELOAD=1 ./start.sh
```

Manual start:

```bash
python3 -m pip install -e '.[api]'
uvicorn services.api.main:app --reload
```

Then call:

```bash
curl -X POST http://127.0.0.1:8000/orchestrate \
  -H 'Content-Type: application/json' \
  -d '{"text":"检查这个商品上架草稿","payload":{"draft":{"brand":"英氏","product_name":"宝宝折叠浴盆","selling_points":["可折叠","防滑"],"long_tail_keywords":["新生儿"],"title":"英氏宝宝折叠浴盆","guide_title":"折叠浴盆","sku_options":[{"name":"蓝色大号"}],"images":[{"kind":"main","width":800,"height":800,"product_ratio":0.82}],"attributes":{}}}}'
```

## Compliance boundary

The MVP deliberately rejects prohibited requests such as order brushing, fake transactions, and attempts to bypass platform risk controls. Store-changing and money-changing actions should remain draft-only until an approval service is added.

## Private Deployment / Customization

For ecommerce operation agent customization, private deployment, workflow integration, or business automation consulting, scan WeChat to contact me.

<img src="assets/wechat-qr.png" alt="WeChat QR code" width="220" />
