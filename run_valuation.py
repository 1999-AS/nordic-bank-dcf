"""
Run full DCF valuation for all Nordic banks and export to Excel.
Usage: python run_valuation.py
"""

import sys
import os
import pandas as pd

sys.path.insert(0, os.path.dirname(__file__))
from dcf_engine import DDMValuationModel
from assumptions import ALL_BANKS, GLOBAL_ASSUMPTIONS


def run():
    g = GLOBAL_ASSUMPTIONS
    summary_rows = []

    with pd.ExcelWriter("../outputs/nordic_bank_dcf.xlsx", engine="openpyxl") as writer:

        for bank in ALL_BANKS:
            model = DDMValuationModel(
                bank,
                risk_free_rate=g["risk_free_rate"],
                equity_risk_premium=g["equity_risk_premium"],
                terminal_growth_rate=g["terminal_growth_rate"],
                horizon=g["horizon"],
            )
            result = model.intrinsic_value()
            sens = model.sensitivity_matrix()

            # Projection sheet
            result["projection_table"].to_excel(
                writer, sheet_name=f"{bank.name} – Projection", index=False
            )

            # Sensitivity sheet
            sens.to_excel(writer, sheet_name=f"{bank.name} – Sensitivity")

            summary_rows.append({
                "Bank": result["bank"],
                "Currency": result["currency"],
                "Cost of equity (%)": result["cost_of_equity_pct"],
                "PV dividends": result["pv_dividends"],
                "PV terminal value": result["pv_terminal_value"],
                "Intrinsic value": result["intrinsic_value"],
                "Market price": result["market_price"],
                "Upside / downside (%)": result["upside_pct"],
            })

            print(f"\n{'='*50}")
            print(f"  {bank.name} — DCF Valuation Summary")
            print(f"{'='*50}")
            print(f"  Cost of equity (CAPM): {result['cost_of_equity_pct']}%")
            print(f"  PV of dividends:       {bank.currency} {result['pv_dividends']:.1f}")
            print(f"  PV of terminal value:  {bank.currency} {result['pv_terminal_value']:.1f}")
            print(f"  Intrinsic value/share: {bank.currency} {result['intrinsic_value']:.1f}")
            print(f"  Market price:          {bank.currency} {bank.market_price}")
            sign = "+" if result["upside_pct"] >= 0 else ""
            print(f"  Implied upside:        {sign}{result['upside_pct']}%")

        # Summary sheet
        pd.DataFrame(summary_rows).to_excel(
            writer, sheet_name="Summary", index=False
        )

    print("\n✓ Saved to outputs/nordic_bank_dcf.xlsx")


if __name__ == "__main__":
    run()
