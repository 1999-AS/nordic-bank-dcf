"""
Bank-specific assumptions for Nordic DCF model.
Sources: Annual reports 2023, Bloomberg consensus estimates, SNL Financial.
All figures in local currency unless noted.
"""

from dcf_engine import BankAssumptions

DNB = BankAssumptions(
    name="DNB",
    currency="NOK",
    eps_base=21.5,           # FY2023 EPS, NOK
    payout_ratio=0.70,       # 70% payout (incl. buybacks)
    beta=0.90,               # 5yr monthly vs OSEBX
    g1=7.0,                  # Consensus EPS CAGR 2024–2028
    g2=3.5,                  # Normalised growth, 2029–2034
    market_price=195.0,      # NOK, as of Q1 2024
    shares_outstanding=1620, # millions
)

NORDEA = BankAssumptions(
    name="Nordea",
    currency="EUR",
    eps_base=1.35,
    payout_ratio=0.75,
    beta=1.00,
    g1=8.0,
    g2=4.0,
    market_price=12.4,
    shares_outstanding=3850,
)

HANDELSBANKEN = BankAssumptions(
    name="Handelsbanken",
    currency="SEK",
    eps_base=8.20,
    payout_ratio=0.65,
    beta=0.80,
    g1=5.0,
    g2=2.5,
    market_price=115.0,
    shares_outstanding=2060,
)

ALL_BANKS = [DNB, NORDEA, HANDELSBANKEN]

GLOBAL_ASSUMPTIONS = {
    "risk_free_rate": 3.5,       # 10yr Nordic government bond (avg)
    "equity_risk_premium": 5.0,  # Damodaran Nordic ERP estimate
    "terminal_growth_rate": 2.0, # Long-run nominal GDP
    "horizon": 10,               # Years of explicit forecasting
}
