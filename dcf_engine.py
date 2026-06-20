"""
Nordic Bank DCF Valuation Engine
---------------------------------
Uses Dividend Discount Model (DDM) — the industry standard for valuing banks.
Banks are valued on distributable earnings, not FCFF, because capital is
simultaneously a regulatory input and an earnings output.

Author: github.com/[your-username]
"""

import numpy as np
import pandas as pd
from dataclasses import dataclass
from typing import Tuple


@dataclass
class BankAssumptions:
    name: str
    currency: str
    eps_base: float          # Base EPS (most recent full year)
    payout_ratio: float      # Dividend payout ratio
    beta: float              # Equity beta (market sensitivity)
    g1: float                # EPS growth rate, years 1–5 (%)
    g2: float                # EPS growth rate, years 6–horizon (%)
    market_price: float      # Current share price
    shares_outstanding: float = None  # millions


class DDMValuationModel:
    """
    Two-stage Dividend Discount Model for Nordic banks.

    Stage 1: Explicit dividend forecast over projection horizon
    Stage 2: Gordon Growth Model terminal value

    Cost of equity via CAPM:
        Ke = Rf + Beta * ERP
    """

    def __init__(
        self,
        assumptions: BankAssumptions,
        risk_free_rate: float = 3.5,    # % — 10yr Nordic gov bond
        equity_risk_premium: float = 5.0,  # %
        terminal_growth_rate: float = 2.0, # %
        horizon: int = 10,
    ):
        self.a = assumptions
        self.rf = risk_free_rate / 100
        self.erp = equity_risk_premium / 100
        self.tgr = terminal_growth_rate / 100
        self.n = horizon
        self.ke = self.rf + self.a.beta * self.erp  # CAPM

    def project_earnings(self) -> pd.DataFrame:
        """Project EPS and DPS over forecast horizon."""
        rows = []
        eps = self.a.eps_base
        for yr in range(1, self.n + 1):
            g = self.a.g1 / 100 if yr <= 5 else self.a.g2 / 100
            eps *= (1 + g)
            dps = eps * self.a.payout_ratio
            pv = dps / (1 + self.ke) ** yr
            rows.append({
                "Year": 2024 + yr,
                "Stage": "High growth" if yr <= 5 else "Mature growth",
                "EPS growth (%)": round(g * 100, 1),
                "EPS": round(eps, 2),
                "DPS": round(dps, 2),
                "PV of DPS": round(pv, 2),
            })
        return pd.DataFrame(rows)

    def terminal_value(self) -> Tuple[float, float]:
        """Gordon Growth Model: TV = DPS_n+1 / (Ke - g)"""
        df = self.project_earnings()
        last_dps = df["DPS"].iloc[-1]
        tv = last_dps * (1 + self.tgr) / (self.ke - self.tgr)
        pv_tv = tv / (1 + self.ke) ** self.n
        return round(tv, 2), round(pv_tv, 2)

    def intrinsic_value(self) -> dict:
        df = self.project_earnings()
        pv_divs = df["PV of DPS"].sum()
        tv, pv_tv = self.terminal_value()
        value = pv_divs + pv_tv
        upside = (value - self.a.market_price) / self.a.market_price * 100

        return {
            "bank": self.a.name,
            "currency": self.a.currency,
            "cost_of_equity_pct": round(self.ke * 100, 2),
            "pv_dividends": round(pv_divs, 2),
            "terminal_value": tv,
            "pv_terminal_value": round(pv_tv, 2),
            "intrinsic_value": round(value, 2),
            "market_price": self.a.market_price,
            "upside_pct": round(upside, 1),
            "projection_table": df,
        }

    def sensitivity_matrix(
        self,
        tgr_range: list = None,
        ke_adj_range: list = None,
    ) -> pd.DataFrame:
        """
        Sensitivity of intrinsic value to:
          - Terminal growth rate (rows)
          - Cost of equity adjustment (columns)
        """
        if tgr_range is None:
            tgr_range = [1.0, 1.5, 2.0, 2.5, 3.0]
        if ke_adj_range is None:
            ke_adj_range = [-1.5, -0.75, 0.0, 0.75, 1.5]

        rows = []
        for tgr in tgr_range:
            row = {"TGR (%)": tgr}
            for adj in ke_adj_range:
                m = DDMValuationModel(
                    self.a,
                    risk_free_rate=(self.rf + adj / 100) * 100,
                    equity_risk_premium=self.erp * 100,
                    terminal_growth_rate=tgr,
                    horizon=self.n,
                )
                result = m.intrinsic_value()
                col = f"Ke {adj:+.2f}%"
                row[col] = result["intrinsic_value"]
            rows.append(row)
        return pd.DataFrame(rows).set_index("TGR (%)")
