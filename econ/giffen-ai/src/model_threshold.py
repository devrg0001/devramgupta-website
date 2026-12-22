"""Illustrative, not estimated: fixed-preference basic/premium AI demand.

U(x,y) = min(x+y, K) + c*y; budget p*x + P*y <= M.
x and y are comparable task-equivalent units, not raw tokens.
For p < P/(1+c), the optimum is all-basic below pK, a mixture
at throughput K for pK < M < PK, and all-premium above PK.
No parameters are inferred from the public usage data.
"""
import csv
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[1]


def utility(x, y, K=100.0, c=0.05):
    return min(x + y, K) + c * y


def demand(p, P, M, K=100.0, c=0.05):
    if min(p, P, K) <= 0 or M < 0 or c <= 0:
        raise ValueError("Prices, K, and c must be positive; budget must be nonnegative")
    if p >= P / (1 + c):
        raise ValueError("This closed form requires basic AI to be cheaper per core utility unit")
    if M <= p * K:
        return M / p, 0.0, "below_target"
    if M >= P * K:
        return 0.0, M / P, "all_premium"
    return (P * K - M) / (P - p), (M - p * K) / (P - p), "giffen_mixture"


def main():
    tables = ROOT / "output/tables"
    figures = ROOT / "output/figures"
    tables.mkdir(parents=True, exist_ok=True)
    figures.mkdir(parents=True, exist_ok=True)
    p, P, M, K = 1.0, 5.0, 200.0, 100.0
    rows = []
    for price in [1.0, 1.1, 1.25, 1.5, 2.0, 2.5]:
        x, y, regime = demand(price, P, M, K)
        rows.append(dict(basic_price=price, premium_price=P, budget=M,
                         throughput_target=K, basic_quantity=x, premium_quantity=y,
                         expenditure=price*x+P*y, regime=regime,
                         evidence_status="illustrative_not_estimated"))
    with (tables / "model_demand_example.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)
    x, y, _ = demand(p, P, M, K)
    eta = -M / ((P-p)*x)
    own = p / (P-p)
    share = p*x/M
    result = dict(status="theoretical_example_not_empirical_verification",
                  utility="min(x+y,K)+c*y", parameters=dict(p=p,P=P,M=M,K=K,c=0.05),
                  baseline=dict(basic=x,premium=y,basic_budget_share=share),
                  local_elasticities=dict(marshall_own_price=own,budget=eta,
                                          hicks_own_price=0.0),
                  slutsky_residual=own-(0.0-share*eta),
                  price_25pct_change=dict(basic=rows[2]["basic_quantity"],
                                         premium=rows[2]["premium_quantity"],
                                         basic_quantity_pct=100*(rows[2]["basic_quantity"]/x-1)))
    # Exact user-supplied tutoring example under unchanged, concave utility.
    tutoring = []
    for price in [1.0, 1.25, 1.5, 1.75, 2.0, 2.5]:
        ai, human, regime = demand(price, 6.0, 100.0, K=50.0, c=0.05)
        tutoring.append(dict(ai_session_price=price, human_session_price=6.0,
                             budget=100.0, practice_target=50.0, ai_sessions=ai,
                             human_sessions=human, ai_spending=price*ai,
                             human_spending=6.0*human, regime=regime,
                             evidence_status="hypothetical_fixed_preference_optimum"))
    with (tables / "tutoring_example.csv").open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(tutoring[0]))
        w.writeheader()
        w.writerows(tutoring)
    result["user_tutoring_example"] = dict(
        utility="min(ai_sessions+human_sessions,50)+0.05*human_sessions",
        human_price_assumption=6.0, before=tutoring[0], after=tutoring[4],
        ai_quantity_pct_change=25.0,
        status="optimal_in_illustrative_model_not_observed_behavior")
    (ROOT / "output/results_model.json").write_text(json.dumps(result,indent=2,allow_nan=False))
    prices = np.linspace(0.7, 2.7, 200)
    fig, ax = plt.subplots(figsize=(7,4))
    for budget in [60, 200, 450]:
        ax.plot(prices,[demand(z,P,budget,K)[0] for z in prices],label=f"Budget {budget}")
    ax.set(xlabel="Basic price (illustrative currency units per task)",
           ylabel="Basic task-equivalent quantity",
           title="Illustrative demand: upward-sloping mixtures, then budget corner")
    ax.legend()
    fig.tight_layout()
    fig.savefig(figures / "model_demand.png",dpi=150)
    plt.close(fig)
    print(json.dumps(result,indent=2))


if __name__ == "__main__":
    main()
