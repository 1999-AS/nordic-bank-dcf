# Nordic Bank DCF Valuation Model

A Dividend Discount Model (DDM) valuation of three major Nordic banks — **DNB**, **Nordea**, and **Handelsbanken** — built in Python with sensitivity analysis and Excel export.

---

## Methodology

Banks require a different valuation approach than industrial companies. Because regulatory capital is both an operational input and a financial output, the standard FCFF/WACC framework does not cleanly separate financing from operations.

This model uses the **two-stage Dividend Discount Model**:

```
Intrinsic Value = Σ [ DPS_t / (1 + Ke)^t ] + TV / (1 + Ke)^n

where:
  Ke  = Rf + β × ERP       (CAPM cost of equity)
  TV  = DPS_n+1 / (Ke - g) (Gordon Growth terminal value)
```

**Stage 1** — Explicit 5-year forecast at analyst consensus EPS growth.  
**Stage 2** — Fade to mature growth rate for years 6–10.  
**Terminal value** — Gordon Growth Model applied to year 10 DPS.

---

## Banks covered

| Bank | Exchange | Currency | Beta | Base EPS | Payout |
|------|----------|----------|------|----------|--------|
| DNB | Oslo Stock Exchange (OSE) | NOK | 0.90 | 21.5 | 70% |
| Nordea | NASDAQ Helsinki (NDA-FI) | EUR | 1.00 | 1.35 | 75% |
| Handelsbanken | Stockholm (SHB-A) | SEK | 0.80 | 8.20 | 65% |

---

## Assumptions

| Parameter | Value | Source |
|-----------|-------|--------|
| Risk-free rate | 3.5% | 10yr Nordic government bond avg |
| Equity risk premium | 5.0% | Damodaran (2024) |
| Terminal growth rate | 2.0% | Long-run nominal GDP |
| Horizon | 10 years | Standard for large-cap banks |

---

## Project structure

```
nordic-bank-dcf/
├── README.md
├── requirements.txt
├── models/
│   ├── dcf_engine.py        ← Core DDM valuation class
│   ├── assumptions.py       ← Bank-specific inputs
│   └── run_valuation.py     ← Main script + Excel export
├── notebooks/
│   └── Nordic_Bank_DCF.ipynb
└── outputs/
    └── nordic_bank_dcf.xlsx
```

---

## Usage

```bash
git clone https://github.com/[your-username]/nordic-bank-dcf
cd nordic-bank-dcf
pip install -r requirements.txt
python models/run_valuation.py
```

---

## Example output

```
==================================================
  DNB — DCF Valuation Summary
==================================================
  Cost of equity (CAPM): 8.00%
  PV of dividends:       NOK 89.4
  PV of terminal value:  NOK 128.9
  Intrinsic value/share: NOK 218.3
  Market price:          NOK 195.0
  Implied upside:        +11.9%
```

---

## Sensitivity analysis

Intrinsic value is tested across a matrix of terminal growth rates (1.0%–3.0%) and cost-of-equity adjustments (±1.5%), exported per bank in the Excel output.

---

## Limitations

- EPS and payout assumptions are based on public consensus estimates and may differ from actual outcomes
- Beta estimates based on 5-year monthly regression vs local index
- Model does not account for share buybacks separately from dividends
- FX is not hedged — cross-currency comparisons are indicative only

---

## References

- Damodaran, A. (2024). *Equity Risk Premiums: Determinants, Estimation and Implications*
- DNB Annual Report 2023
- Nordea Annual Report 2023
- Handelsbanken Annual Report 2023
- CFA Institute. *Equity Valuation: Applications and Processes*

---

*Built as part of preparation for a Corporate Finance internship application. For educational purposes only — not investment advice.*
