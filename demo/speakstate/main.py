"""最小 SpeakState API —— 海选证据位 B（curl 截图用）。

契约对齐：docs/report/04-incremental-v2.md §4
规则：只返回已有字段；不输出精确寿命天数。
"""

from __future__ import annotations

from pathlib import Path
from typing import Any

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, JSONResponse

app = FastAPI(
    title="Leo PHM SpeakState (Demo)",
    description="L2 备赛子集：公开/合成示意数据，非利欧生产数据。",
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# 证据位 A：看板 HTML（与 B 同源 SpeakState）
_BOARD_HTML = (
    Path(__file__).resolve().parents[2] / "docs" / "leo" / "code_artifact.html"
)

# 健康段（演示步 1）：无工单
_HEALTHY: dict[str, Any] = {
    "pump_id": "P-00",
    "scene": "secondary_water_supply",
    "uhs": 92,
    "level": "green",
    "weight_version": "uhs_weights_v0.1",
    "components": {
        "vib": 0.08,
        "thermal": 0.06,
        "hydraulic": 0.07,
        "electrical": 0.05,
    },
    "trends": {"vibration_rms_7d": "+2%", "freq_2x": "stable"},
    "hypotheses": [],
    "actions": [],
    "feishu_ticket_id": None,
    "updated_at": "2026-07-19T11:00:00Z",
}

# 卡片 A / §4 样例
_P01: dict[str, Any] = {
    "pump_id": "P-01",
    "scene": "secondary_water_supply",
    "uhs": 69,
    "level": "yellow",
    "weight_version": "uhs_weights_v0.1",
    "components": {
        "vib": 0.55,
        "thermal": 0.20,
        "hydraulic": 0.28,
        "electrical": 0.15,
    },
    "trends": {"vibration_rms_7d": "+18%", "freq_2x": "rising"},
    "hypotheses": [
        {
            "fault": "平行不对中",
            "confidence": 0.64,
            "evidence": [
                "2x工频幅值上升",
                "相位差接近180度",
                "vibration_rms_7d +18%",
            ],
        }
    ],
    "actions": ["核对对中", "检查弹性垫", "安排停机复检"],
    "feishu_ticket_id": "WO-20260719-001",
    "updated_at": "2026-07-19T12:00:00Z",
}

# 卡片 B
_P07: dict[str, Any] = {
    "pump_id": "P-07",
    "scene": "agriculture_irrigation",
    "uhs": 68,
    "level": "yellow",
    "weight_version": "uhs_weights_v0.1",
    "components": {
        "vib": 0.40,
        "thermal": 0.15,
        "hydraulic": 0.52,
        "electrical": 0.18,
    },
    "trends": {
        "pressure_pulsation": "rising",
        "broadband_hf": "rising",
    },
    "hypotheses": [
        {
            "fault": "叶轮汽蚀倾向",
            "confidence": 0.58,
            "evidence": [
                "压力脉动超基线",
                "高频宽带异常（回放窗T+3～T+5）",
            ],
        }
    ],
    "actions": ["查吸入液位/滤网", "核对NPSH", "必要时降载"],
    "feishu_ticket_id": "WO-20260719-002",
    "updated_at": "2026-07-19T12:05:00Z",
}

STORE: dict[str, dict[str, Any]] = {
    "P-00": _HEALTHY,
    "P-01": _P01,
    "P-07": _P07,
}


@app.get("/")
def root() -> dict[str, Any]:
    return {
        "service": "leo-phm-speakstate-demo",
        "endpoints": {
            "board": "/board",
            "health": "/health/{pump_id}",
            "list": "/pumps",
            "docs": "/docs",
        },
        "note": "Demo / 合成数据；无精确 RUL 字段",
    }


@app.get("/board")
def board() -> FileResponse:
    """证据位 A：解释卡看板，拉取同源 /health/{id}。"""
    if not _BOARD_HTML.is_file():
        raise HTTPException(status_code=404, detail="board_html_missing")
    return FileResponse(_BOARD_HTML, media_type="text/html; charset=utf-8")


@app.get("/pumps")
def list_pumps() -> dict[str, Any]:
    return {
        "pumps": [
            {
                "pump_id": pid,
                "uhs": s["uhs"],
                "level": s["level"],
                "feishu_ticket_id": s.get("feishu_ticket_id"),
            }
            for pid, s in STORE.items()
        ]
    }


@app.get("/health/{pump_id}")
def get_speakstate(pump_id: str) -> JSONResponse:
    key = pump_id.strip().upper()
    # 允许 p-01 小写
    if key not in STORE:
        # 尝试保留原大小写匹配
        if pump_id not in STORE:
            raise HTTPException(
                status_code=404,
                detail={"error": "pump_not_found", "known": list(STORE.keys())},
            )
        key = pump_id
    body = STORE[key]
    # 防御：禁止把寿命天数塞进响应（证据位验收）
    if "rul_days" in body or "remaining_life" in body:
        raise HTTPException(status_code=500, detail="forbidden_rul_field")
    return JSONResponse(content=body)
