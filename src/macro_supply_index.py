"""Computes a Supply Chain Cost Pressure Index from macro indicators (offline synthetic demo + public BCB schema)."""

from __future__ import annotations

import json
from dataclasses import dataclass
from typing import Any, Dict, List


@dataclass(frozen=True)
class MacroSnapshot:
    period: str
    ipca_yoy_pct: float
    selic_annual_pct: float
    usd_brl_change_pct: float
    freight_index_change_pct: float


SYNTHETIC_MACRO_SERIES: List[MacroSnapshot] = [
    MacroSnapshot("2026-Q1", 4.1, 11.25, 2.5, 3.0),
    MacroSnapshot("2026-Q2", 4.4, 11.00, 4.8, 3.6),
    MacroSnapshot("2026-Q3", 4.6, 10.75, -1.2, 2.1),
    MacroSnapshot("2026-Q4", 4.2, 10.50, 0.8, 1.9),
]


def compute_cost_pressure(series: List[MacroSnapshot]) -> Dict[str, Any]:
    """Weighted composite score reflecting procurement and logistics cost pressure."""
    out = []
    for s in series:
        # Weighted supply-chain sensitivity: 35% inflation, 35% FX change, 30% freight
        pressure_index = round(
            0.35 * s.ipca_yoy_pct + 0.35 * max(0.0, s.usd_brl_change_pct) + 0.30 * s.freight_index_change_pct,
            2,
        )
        risk_band = "HIGH_PRESSURE" if pressure_index >= 4.0 else "MODERATE" if pressure_index >= 2.5 else "LOW"
        out.append(
            {
                "period": s.period,
                "ipca_yoy_pct": s.ipca_yoy_pct,
                "selic_annual_pct": s.selic_annual_pct,
                "usd_brl_change_pct": s.usd_brl_change_pct,
                "freight_index_change_pct": s.freight_index_change_pct,
                "supply_cost_pressure_index": pressure_index,
                "risk_band": risk_band,
            }
        )
    return {
        "dataset_type": "100_PERCENT_SYNTHETIC_MACRO_DEMO",
        "periods_evaluated": len(out),
        "latest_risk_band": out[-1]["risk_band"] if out else "NO_DATA",
        "series": out,
    }


if __name__ == "__main__":
    print(json.dumps(compute_cost_pressure(SYNTHETIC_MACRO_SERIES), indent=2))
