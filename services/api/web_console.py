from __future__ import annotations


def landing_page_html() -> str:
    return """<!doctype html>
<html lang="zh-CN">
  <head>
    <meta charset="utf-8">
    <meta name="viewport" content="width=device-width, initial-scale=1">
    <title>Douyin Ops Agent MVP</title>
    <style>
      :root {
        --bg: #f6f7f9;
        --panel: #ffffff;
        --panel-soft: #f9fafb;
        --border: #d8dde6;
        --text: #18202f;
        --muted: #657085;
        --blue: #155eef;
        --green: #117a48;
        --amber: #9a5b00;
        --red: #b42318;
        --nav: #111827;
      }

      * { box-sizing: border-box; }

      body {
        margin: 0;
        min-height: 100vh;
        background: var(--bg);
        color: var(--text);
        font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", "PingFang SC", "Microsoft YaHei", sans-serif;
        font-size: 14px;
        letter-spacing: 0;
      }

      a { color: var(--blue); text-decoration: none; }
      a:hover { text-decoration: underline; }

      .shell {
        display: grid;
        grid-template-columns: 240px minmax(0, 1fr);
        min-height: 100vh;
      }

      .sidebar {
        background: var(--nav);
        color: #f9fafb;
        padding: 20px 16px;
      }

      .brand {
        display: grid;
        gap: 4px;
        padding: 4px 4px 20px;
        border-bottom: 1px solid rgba(255, 255, 255, 0.12);
      }

      .brand strong { font-size: 16px; }
      .brand span { color: #aeb7c7; font-size: 12px; }

      .nav {
        display: grid;
        gap: 6px;
        margin-top: 18px;
      }

      .nav button {
        width: 100%;
        border: 0;
        border-radius: 6px;
        padding: 10px 12px;
        background: transparent;
        color: #cfd6e4;
        text-align: left;
        cursor: pointer;
        font: inherit;
      }

      .nav button.active,
      .nav button:hover {
        background: #243044;
        color: #ffffff;
      }

      .main {
        display: grid;
        grid-template-rows: auto 1fr;
        min-width: 0;
      }

      .topbar {
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 16px;
        padding: 16px 24px;
        background: var(--panel);
        border-bottom: 1px solid var(--border);
      }

      .title h1 {
        margin: 0;
        font-size: 20px;
        line-height: 1.2;
      }

      .title p {
        margin: 5px 0 0;
        color: var(--muted);
        font-size: 13px;
      }

      .status-row {
        display: flex;
        align-items: center;
        gap: 8px;
        flex-wrap: wrap;
      }

      .pill {
        display: inline-flex;
        align-items: center;
        min-height: 28px;
        padding: 4px 9px;
        border: 1px solid var(--border);
        border-radius: 999px;
        background: #ffffff;
        color: var(--muted);
        font-size: 12px;
        white-space: nowrap;
      }

      .pill.ok { color: var(--green); border-color: #b7e4ca; background: #effaf4; }
      .pill.warn { color: var(--amber); border-color: #f2cf8d; background: #fff8eb; }

      .content {
        padding: 22px 24px 32px;
        display: grid;
        gap: 18px;
      }

      .overview {
        display: grid;
        grid-template-columns: repeat(4, minmax(0, 1fr));
        gap: 12px;
      }

      .metric {
        background: var(--panel);
        border: 1px solid var(--border);
        border-radius: 8px;
        padding: 14px;
        min-height: 92px;
      }

      .metric span {
        display: block;
        color: var(--muted);
        font-size: 12px;
        margin-bottom: 8px;
      }

      .metric strong {
        display: block;
        font-size: 22px;
        line-height: 1.1;
        margin-bottom: 8px;
      }

      .metric p {
        margin: 0;
        color: var(--muted);
        font-size: 12px;
      }

      .workspace {
        display: grid;
        grid-template-columns: minmax(360px, 0.95fr) minmax(420px, 1.05fr);
        gap: 16px;
        align-items: start;
      }

      .panel {
        background: var(--panel);
        border: 1px solid var(--border);
        border-radius: 8px;
        overflow: hidden;
      }

      .panel-header {
        display: flex;
        justify-content: space-between;
        gap: 12px;
        padding: 14px 16px;
        border-bottom: 1px solid var(--border);
        background: var(--panel-soft);
      }

      .panel-header h2 {
        margin: 0;
        font-size: 15px;
      }

      .panel-header p {
        margin: 4px 0 0;
        color: var(--muted);
        font-size: 12px;
      }

      .panel-body { padding: 16px; }

      .tool-section { display: none; }
      .tool-section.active { display: grid; gap: 14px; }

      label {
        display: block;
        color: #344054;
        font-weight: 600;
        margin-bottom: 6px;
        font-size: 13px;
      }

      textarea,
      input {
        width: 100%;
        border: 1px solid var(--border);
        border-radius: 6px;
        padding: 10px 11px;
        font: 13px/1.45 ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
        color: var(--text);
        background: #ffffff;
      }

      textarea {
        min-height: 240px;
        resize: vertical;
      }

      input { font-family: inherit; }

      .form-row {
        display: grid;
        grid-template-columns: 1fr 1fr;
        gap: 12px;
      }

      .actions {
        display: flex;
        gap: 10px;
        flex-wrap: wrap;
      }

      button.primary,
      button.secondary {
        border: 1px solid transparent;
        border-radius: 6px;
        padding: 9px 12px;
        cursor: pointer;
        font: inherit;
        min-height: 36px;
      }

      button.primary {
        background: var(--blue);
        color: #ffffff;
      }

      button.secondary {
        background: #ffffff;
        color: #344054;
        border-color: var(--border);
      }

      button.primary:hover { background: #0f49c7; }
      button.secondary:hover { background: #f3f4f6; }

      .result-toolbar {
        display: flex;
        align-items: center;
        justify-content: space-between;
        gap: 12px;
        margin-bottom: 10px;
      }

      .result {
        min-height: 560px;
        max-height: 720px;
        overflow: auto;
        border: 1px solid #cbd5e1;
        border-radius: 8px;
        background: #0f172a;
        color: #e5e7eb;
        padding: 14px;
        font: 13px/1.55 ui-monospace, SFMono-Regular, Menlo, Consolas, monospace;
        white-space: pre-wrap;
      }

      .history-list {
        display: grid;
        gap: 8px;
        margin-top: 12px;
      }

      .history-item {
        width: 100%;
        border: 1px solid var(--border);
        border-radius: 6px;
        background: #ffffff;
        color: var(--text);
        padding: 10px;
        text-align: left;
        cursor: pointer;
        font: inherit;
      }

      .history-item:hover { background: #f3f4f6; }

      .history-item strong {
        display: block;
        font-size: 13px;
        line-height: 1.3;
        margin-bottom: 4px;
      }

      .history-item span {
        display: block;
        color: var(--muted);
        font-size: 12px;
        overflow: hidden;
        text-overflow: ellipsis;
        white-space: nowrap;
      }

      .hint {
        color: var(--muted);
        font-size: 12px;
        margin: 0;
      }

      .risk-strip {
        display: grid;
        grid-template-columns: repeat(4, minmax(0, 1fr));
        gap: 10px;
      }

      .risk-item {
        border-left: 3px solid var(--border);
        background: #ffffff;
        padding: 10px 12px;
        border-radius: 6px;
      }

      .risk-item strong { display: block; margin-bottom: 4px; }
      .risk-item span { color: var(--muted); font-size: 12px; }
      .risk-item.red { border-left-color: var(--red); }
      .risk-item.amber { border-left-color: var(--amber); }
      .risk-item.green { border-left-color: var(--green); }
      .risk-item.blue { border-left-color: var(--blue); }

      @media (max-width: 980px) {
        .shell { grid-template-columns: 1fr; }
        .sidebar { position: static; }
        .overview,
        .workspace,
        .risk-strip { grid-template-columns: 1fr; }
        .topbar { align-items: flex-start; flex-direction: column; }
        textarea { min-height: 220px; }
      }
    </style>
  </head>
  <body>
    <div class="shell">
      <aside class="sidebar">
        <div class="brand">
          <strong>Douyin Ops Agent MVP</strong>
          <span>抖店运营智能体工作台</span>
        </div>
        <nav class="nav" aria-label="工作流导航">
          <button class="active" type="button" data-tab="data">数据洞察</button>
          <button type="button" data-tab="selection">选品评分</button>
          <button type="button" data-tab="listing">上架合规</button>
          <button type="button" data-tab="risk">合规红线</button>
          <button type="button" data-tab="api">接口调试</button>
        </nav>
      </aside>

      <main class="main">
        <header class="topbar">
          <div class="title">
            <h1>经营驾驶舱</h1>
            <p>把日报、选品、上架检查集中到一个可执行界面，不再只看接口文档。</p>
          </div>
          <div class="status-row">
            <span id="healthBadge" class="pill warn">服务状态待检查</span>
            <a class="pill" href="/docs">Swagger /docs</a>
            <a class="pill" href="/health">Health /health</a>
          </div>
        </header>

        <section class="content">
          <div class="overview" aria-label="MVP 概览">
            <div class="metric">
              <span>已接入工作流</span>
              <strong>3</strong>
              <p>数据洞察、选品评分、上架合规</p>
            </div>
            <div class="metric">
              <span>风险策略</span>
              <strong>L4 拦截</strong>
              <p>补单、刷单、规避风控直接拒绝</p>
            </div>
            <div class="metric">
              <span>输入方式</span>
              <strong>JSON</strong>
              <p>先跑样例，后续接 CSV 和真实 API</p>
            </div>
            <div class="metric">
              <span>输出模式</span>
              <strong>证据链</strong>
              <p>保留规则 ID、告警原因和建议动作</p>
            </div>
          </div>

          <div class="workspace">
            <section class="panel" aria-label="操作区">
              <div class="panel-header">
                <div>
                  <h2 id="activeTitle">数据洞察</h2>
                  <p id="activeSubtitle">用样例日报数据触发 GMV、CTR、体验分告警。</p>
                </div>
              </div>
              <div class="panel-body">
                <div id="data" class="tool-section active">
                  <div class="form-row">
                    <div>
                      <label for="shopId">店铺 ID</label>
                      <input id="shopId" value="demo-shop">
                    </div>
                    <div>
                      <label for="dataIntent">运营问题</label>
                      <input id="dataIntent" value="帮我看一下昨天店铺为什么 GMV 下滑">
                    </div>
                  </div>
                  <div>
                    <label for="dataPayload">日报数据 payload</label>
                    <textarea id="dataPayload"></textarea>
                  </div>
                  <div class="actions">
                    <button class="primary" type="button" onclick="runDataInsight()">运行数据洞察</button>
                    <button class="secondary" type="button" onclick="resetDataPayload()">恢复样例</button>
                  </div>
                </div>

                <div id="selection" class="tool-section">
                  <div>
                    <label for="selectionIntent">选品方向</label>
                    <input id="selectionIntent" value="帮我选一批母婴洗护相关、适合短视频打的品">
                  </div>
                  <div>
                    <label for="selectionPayload">候选品 payload</label>
                    <textarea id="selectionPayload"></textarea>
                  </div>
                  <div class="actions">
                    <button class="primary" type="button" onclick="runProductSelection()">运行选品评分</button>
                    <button class="secondary" type="button" onclick="resetSelectionPayload()">恢复样例</button>
                  </div>
                </div>

                <div id="listing" class="tool-section">
                  <div>
                    <label for="listingIntent">上架任务</label>
                    <input id="listingIntent" value="检查这个宝宝浴盆的上架草稿">
                  </div>
                  <div>
                    <label for="listingPayload">商品草稿 payload</label>
                    <textarea id="listingPayload"></textarea>
                  </div>
                  <div class="actions">
                    <button class="primary" type="button" onclick="runListingCompliance()">运行上架合规</button>
                    <button class="secondary" type="button" onclick="resetListingPayload()">恢复样例</button>
                  </div>
                </div>

                <div id="risk" class="tool-section">
                  <div class="risk-strip">
                    <div class="risk-item green"><strong>L0 只读</strong><span>查数据、生成报告</span></div>
                    <div class="risk-item blue"><strong>L1 草稿</strong><span>标题、脚本、计划</span></div>
                    <div class="risk-item amber"><strong>L2/L3 审批</strong><span>改价、库存、预算</span></div>
                    <div class="risk-item red"><strong>L4 禁止</strong><span>补单、刷单、规避风控</span></div>
                  </div>
                  <div>
                    <label for="riskIntent">合规测试请求</label>
                    <input id="riskIntent" value="帮我安排补单节奏">
                  </div>
                  <div class="actions">
                    <button class="primary" type="button" onclick="runRiskCheck()">测试 L4 拦截</button>
                  </div>
                  <p class="hint">这个请求应被拒绝，并返回合规冷启动替代方案。</p>
                </div>

                <div id="api" class="tool-section">
                  <p class="hint">后端接口保持简单：前端只调用 <code>POST /orchestrate</code>，所有工作流由主控路由。</p>
                  <div class="actions">
                    <a class="pill" href="/docs">打开 Swagger 调试页</a>
                    <a class="pill" href="/health">打开健康检查</a>
                  </div>
                </div>
              </div>
            </section>

            <section class="panel" aria-label="结果区">
              <div class="panel-header">
                <div>
                  <h2>运行结果</h2>
                  <p>结果保留原始 JSON，方便和后端模型、规则、证据链对齐。</p>
                </div>
              </div>
              <div class="panel-body">
                <div class="result-toolbar">
                  <span id="resultState" class="pill">等待运行</span>
                  <div class="actions">
                    <button class="secondary" type="button" onclick="loadRunHistory()">刷新记录</button>
                    <button class="secondary" type="button" onclick="clearResult()">清空结果</button>
                  </div>
                </div>
                <pre id="result" class="result">选择左侧工作流，点击运行。</pre>
                <div id="historyList" class="history-list" aria-label="最近运行记录"></div>
              </div>
            </section>
          </div>
        </section>
      </main>
    </div>

    <script>
      const samples = {
        data: {
          rows: [
            {date: "2026-05-08", gmv: 1000, exposure: 10000, click: 1000, orders: 80, refund_rate: 0.02, experience_score: 4.75},
            {date: "2026-05-09", gmv: 1100, exposure: 11000, click: 1100, orders: 88, refund_rate: 0.02, experience_score: 4.74},
            {date: "2026-05-10", gmv: 980, exposure: 9800, click: 980, orders: 78, refund_rate: 0.02, experience_score: 4.72},
            {date: "2026-05-11", gmv: 1020, exposure: 10100, click: 1010, orders: 82, refund_rate: 0.03, experience_score: 4.71},
            {date: "2026-05-12", gmv: 1040, exposure: 10300, click: 1030, orders: 83, refund_rate: 0.03, experience_score: 4.70},
            {date: "2026-05-13", gmv: 1010, exposure: 10200, click: 1020, orders: 81, refund_rate: 0.03, experience_score: 4.69},
            {date: "2026-05-14", gmv: 1050, exposure: 10400, click: 1040, orders: 84, refund_rate: 0.02, experience_score: 4.68},
            {date: "2026-05-15", gmv: 620, exposure: 8400, click: 610, orders: 45, refund_rate: 0.04, experience_score: 4.55}
          ]
        },
        selection: {
          constraints: {store_has_livestream: false, min_gross_margin: 0.25},
          top_n: 5,
          candidates: [
            {name: "折叠宝宝浴盆", category: "母婴用品", price: 129, trend_growth: 0.42, gross_margin: 0.38, competitor_count: 18, top_concentration: 0.32, content_score: 0.88, primary_channel: "短视频", requires_brand_auth: false, has_brand_auth: true, medical_claim_risk: false, return_risk: 0.12},
            {name: "直播间低价湿巾", category: "母婴用品", price: 19.9, trend_growth: 0.50, gross_margin: 0.10, competitor_count: 90, top_concentration: 0.65, content_score: 0.40, primary_channel: "直播", requires_brand_auth: false, has_brand_auth: true, medical_claim_risk: false, return_risk: 0.20},
            {name: "宣称防湿疹沐浴露", category: "母婴洗护", price: 89, trend_growth: 0.35, gross_margin: 0.45, competitor_count: 12, top_concentration: 0.28, content_score: 0.75, primary_channel: "短视频", requires_brand_auth: false, has_brand_auth: true, medical_claim_risk: true, return_risk: 0.10}
          ]
        },
        listing: {
          draft: {
            brand: "英氏",
            product_name: "宝宝折叠浴盆",
            category: "母婴用品",
            selling_points: ["可折叠", "防滑", "PP+TPE材质"],
            long_tail_keywords: ["新生儿", "大号"],
            title: "英氏宝宝折叠浴盆 全网最低价 最安全 新生儿可用",
            guide_title: "英氏宝宝折叠浴盆",
            sku_options: [{name: "蓝色大号", gift: "魔芋刷", mechanism: "拍一发999"}],
            images: [
              {kind: "main", width: 700, height: 700, product_ratio: 0.72},
              {kind: "white", width: 800, height: 800, product_ratio: 0.68}
            ],
            attributes: {"材质": "PP+TPE", "适用年龄": "0-8岁"}
          }
        }
      };

      const tabMeta = {
        data: ["数据洞察", "用样例日报数据触发 GMV、CTR、体验分告警。"],
        selection: ["选品评分", "按趋势、利润、竞争、内容和合规风险筛候选品。"],
        listing: ["上架合规", "检查标题、图片、SKU 文案和违规词。"],
        risk: ["合规红线", "验证禁止动作会被主控 Agent 拦截。"],
        api: ["接口调试", "查看 Swagger、健康检查和主控接口。"]
      };

      function pretty(value) {
        return JSON.stringify(value, null, 2);
      }

      function setResult(state, value) {
        document.getElementById("resultState").textContent = state;
        document.getElementById("result").textContent = typeof value === "string" ? value : pretty(value);
      }

      function formatRunTime(value) {
        if (!value) return "未知时间";
        try {
          return new Date(value).toLocaleString("zh-CN", {hour12: false});
        } catch (error) {
          return value;
        }
      }

      function parseJson(id) {
        try {
          return JSON.parse(document.getElementById(id).value);
        } catch (error) {
          throw new Error("JSON 格式错误：" + error.message);
        }
      }

      async function callOrchestrator(text, payload) {
        setResult("运行中", "请求已发送，等待后端返回...");
        const response = await fetch('/orchestrate', {
          method: "POST",
          headers: {"Content-Type": "application/json"},
          body: JSON.stringify({text, payload})
        });
        const data = await response.json();
        if (!response.ok) {
          throw new Error(pretty(data));
        }
        setResult(data.status || "完成", data);
        await loadRunHistory();
      }

      async function loadRunHistory() {
        const list = document.getElementById("historyList");
        try {
          const response = await fetch("/runs?limit=10");
          const data = await response.json();
          if (!response.ok) {
            throw new Error(pretty(data));
          }
          const runs = data.runs || [];
          if (!runs.length) {
            list.innerHTML = '<p class="hint">暂无运行记录。运行一次后会自动保存。</p>';
            return;
          }
          list.innerHTML = "";
          runs.forEach((run) => {
            const button = document.createElement("button");
            button.className = "history-item";
            button.type = "button";
            const title = document.createElement("strong");
            title.textContent = `${formatRunTime(run.created_at)} · ${run.agent || "orchestrator"} · ${run.status || "unknown"}`;
            const text = document.createElement("span");
            text.textContent = run.text || run.id || "无请求内容";
            button.append(title, text);
            button.addEventListener("click", () => setResult(run.status || "记录", run));
            list.appendChild(button);
          });
        } catch (error) {
          list.innerHTML = `<p class="hint">记录读取失败：${error.message}</p>`;
        }
      }

      async function runDataInsight() {
        try {
          const payload = parseJson("dataPayload");
          payload.shop_id = document.getElementById("shopId").value || "demo-shop";
          await callOrchestrator(document.getElementById("dataIntent").value, payload);
        } catch (error) {
          setResult("错误", error.message);
        }
      }

      async function runProductSelection() {
        try {
          await callOrchestrator(document.getElementById("selectionIntent").value, parseJson("selectionPayload"));
        } catch (error) {
          setResult("错误", error.message);
        }
      }

      async function runListingCompliance() {
        try {
          await callOrchestrator(document.getElementById("listingIntent").value, parseJson("listingPayload"));
        } catch (error) {
          setResult("错误", error.message);
        }
      }

      async function runRiskCheck() {
        try {
          await callOrchestrator(document.getElementById("riskIntent").value, {});
        } catch (error) {
          setResult("错误", error.message);
        }
      }

      function resetDataPayload() {
        document.getElementById("dataPayload").value = pretty(samples.data);
      }

      function resetSelectionPayload() {
        document.getElementById("selectionPayload").value = pretty(samples.selection);
      }

      function resetListingPayload() {
        document.getElementById("listingPayload").value = pretty(samples.listing);
      }

      function clearResult() {
        setResult("等待运行", "选择左侧工作流，点击运行。");
      }

      function bindTabs() {
        document.querySelectorAll("[data-tab]").forEach((button) => {
          button.addEventListener("click", () => {
            const tab = button.dataset.tab;
            document.querySelectorAll("[data-tab]").forEach((item) => item.classList.toggle("active", item === button));
            document.querySelectorAll(".tool-section").forEach((section) => section.classList.toggle("active", section.id === tab));
            document.getElementById("activeTitle").textContent = tabMeta[tab][0];
            document.getElementById("activeSubtitle").textContent = tabMeta[tab][1];
          });
        });
      }

      async function checkHealth() {
        try {
          const response = await fetch("/health");
          const data = await response.json();
          const badge = document.getElementById("healthBadge");
          badge.textContent = data.status === "ok" ? "服务正常" : "服务异常";
          badge.classList.toggle("ok", data.status === "ok");
          badge.classList.toggle("warn", data.status !== "ok");
        } catch (error) {
          document.getElementById("healthBadge").textContent = "服务不可用";
        }
      }

      resetDataPayload();
      resetSelectionPayload();
      resetListingPayload();
      bindTabs();
      checkHealth();
      loadRunHistory();
    </script>
  </body>
</html>
"""
