# Expected Return dengan CAPM
risk_free = 0.05   # 5% risk-free rate
beta = 1.2         # beta saham
market_return = 0.12  # 12% expected market return

expected_return_capm = risk_free + beta * (market_return - risk_free)
print(f"Expected Return (CAPM): {expected_return_capm:.2%}")
