from __future__ import annotations

from typing import Any, Dict

from douyin_ops_agent.agent_orchestrator import Orchestrator
from douyin_ops_agent.run_history import append_run, list_runs
from services.api.web_console import landing_page_html

try:
    from fastapi import FastAPI
    from fastapi.responses import HTMLResponse
    from pydantic import BaseModel, Field
except ImportError as exc:  # pragma: no cover - exercised only without api extra
    FastAPI = None
    HTMLResponse = None
    BaseModel = object
    Field = None
    _IMPORT_ERROR = exc
else:
    _IMPORT_ERROR = None

if FastAPI is not None:
    app = FastAPI(title="Douyin Ops Agent MVP", version="0.1.0")

    class OrchestrateRequest(BaseModel):
        text: str = Field(..., min_length=1)
        payload: Dict[str, Any] = Field(default_factory=dict)

    @app.get("/", response_class=HTMLResponse)
    def landing_page() -> str:
        return landing_page_html()

    @app.get("/health")
    def health() -> dict:
        return {"status": "ok"}

    @app.get("/runs")
    def runs(limit: int = 20) -> dict:
        safe_limit = max(1, min(limit, 100))
        return {"runs": list_runs(safe_limit)}

    @app.post("/orchestrate")
    def orchestrate(request: OrchestrateRequest) -> dict:
        result = Orchestrator().handle(request.text, request.payload)
        record = append_run(request.text, request.payload, result)
        return {**result, "run_id": record["id"], "created_at": record["created_at"]}

else:
    app = None


def require_app():
    if app is None:
        raise RuntimeError("Install API dependencies with: python3 -m pip install -e '.[api]'") from _IMPORT_ERROR
    return app
