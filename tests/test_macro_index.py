"""Unit tests for Lean Economics Macro & Supply Chain Cost Pressure Index."""

import unittest

from src.macro_supply_index import SYNTHETIC_MACRO_SERIES, MacroSnapshot, compute_cost_pressure


class TestMacroSupplyIndex(unittest.TestCase):
    def test_01_synthetic_series_computes_all_quarters(self) -> None:
        res = compute_cost_pressure(SYNTHETIC_MACRO_SERIES)
        self.assertEqual(res["periods_evaluated"], 4)
        self.assertEqual(res["series"][1]["risk_band"], "HIGH_PRESSURE")

    def test_02_negative_fx_does_not_inflate_pressure(self) -> None:
        res = compute_cost_pressure([MacroSnapshot("2026-T", 2.0, 9.0, -5.0, 1.0)])
        self.assertEqual(res["series"][0]["supply_cost_pressure_index"], 1.0)
        self.assertEqual(res["series"][0]["risk_band"], "LOW")


if __name__ == "__main__":
    unittest.main()
