"""Illustrative, not estimated: the 'Giffen liability' nominal-floor model.

A household must deliver a fixed nominal obligation B (rent, a bill, a
utility shut-off). Its cash Y does not cover it, leaving a closed shortfall
G = B - Y. The cheapest liquidity source is rationed by eligibility and can
supply only L. The residual G - L must come from an expensive instrument
whose fee f per dollar is financed/deducted, so the household must borrow a
GROSS principal that nets the residual:

    Q(f) = (G - L) / (1 - f),     dQ/df = (G - L)/(1 - f)^2 > 0
    eps  = (f/Q)(dQ/df) = f / (1 - f).

This is a positive own-price response with no preference assumptions. It is a
constrained-demand analog of Jensen-Miller's subsistence floor, and it is NOT
fitted to any observed data. The comparison table only records published
market-level elasticities for contrast; it is not a replication of them.
"""
import csv
import json
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]


def required_principal(G, L, f):
    """Gross principal that nets a forced shortfall G-L at financed fee f."""
    if G < 0 or L < 0:
        raise ValueError("Shortfall and capped cheaper liquidity must be nonnegative")
    if not (0.0 <= f < 1.0):
        raise ValueError("fee must lie in [0, 1) for a finite financed principal")
    residual = G - L
    if residual <= 0:
        return 0.0  # not in the rationed region: no expensive borrowing
    return residual / (1.0 - f)


def own_price_elasticity(f):
    """eps = f/(1-f), independent of the obligation size."""
    if not (0.0 <= f < 1.0):
        raise ValueError("fee must lie in [0, 1) for a finite elasticity")
    return f / (1.0 - f)


# Published market-level own-price findings, recorded only for contrast.
PUBLISHED_MARKET_ELASTICITIES = [
    dict(source="Karlan & Zinman, NBER w19106 / ReStud 2019 (Mexico, year 1)",
         estimate=-1.1, units="loan count vs rate", design="randomized rate offers"),
    dict(source="Karlan & Zinman, NBER w19106 / ReStud 2019 (Mexico, year 3)",
         estimate=-2.9, units="loan count vs rate", design="randomized rate offers"),
    dict(source="Fekrazad 2020, J. Banking & Finance (US state caps)",
         estimate=-0.85, units="usage vs rate", design="cap variation (range 0.7-1.0 in abs.)"),
    dict(source="Zhang & Quinn 2025, British Columbia caps ($23->$15)",
         estimate=-0.0, units="sign of slope", design="aggregate OLS, N=8 (slope negative)"),
    dict(source="Demirer, Fradkin, Tadelis & Peng 2025, NBER w34608 (LLM tokens, parallel market)",
         estimate=-1.11, units="log tokens vs log price", design="provider-model-day panel"),
]


def main():
    tables = ROOT / "output/tables"
    figures = ROOT / "output/figures"
    tables.mkdir(parents=True, exist_ok=True)
    figures.mkdir(parents=True, exist_ok=True)

    B, Y, L = 100.0, 60.0, 10.0
    G = B - Y

    rows = []
    for fee in [0.0, 0.10, 0.15, 0.20, 0.23, 0.30, 0.40, 0.50]:
        q = required_principal(G, L, fee)
        base = required_principal(G, L, 0.15)
        rows.append(dict(
            obligation=B, cash=Y, capped_cheaper_liquidity=L, shortfall=G,
            fee_per_dollar=fee, gross_principal=q,
            principal_vs_fee_015_pct=100 * (q / base - 1) if base else 0.0,
            own_price_elasticity=own_price_elasticity(fee),
            regime="rationed_giffen_region" if G - L > 0 else "cheaper_source_suffices",
            evidence_status="illustrative_nominal_floor_not_estimated"))
    with (tables / "floor_credit_demand.csv").open("w", newline="") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)

    # Sensitivity: the response exists only in the rationed region.
    sensitivity = []
    for shortfall in [0.0, 5.0, 10.0, 20.0, 40.0]:
        sensitivity.append(dict(
            shortfall=shortfall, capped_liquidity=L,
            regional_q_at_f_015=required_principal(shortfall, L, 0.15),
            regional_q_at_f_030=required_principal(shortfall, L, 0.30),
            elastic_at_f_015=own_price_elasticity(0.15) if shortfall > L else 0.0))

    result = dict(
        status="proposed_not_verified_theoretical_mechanism",
        mechanism="fixed nominal obligation + eligibility-rationed cheaper liquidity",
        formula=dict(principal="(G-L)/(1-f)", elasticity="f/(1-f)",
                     prediction="positive own-price response, preference-free"),
        parameters=dict(obligation=B, cash=Y, capped_cheaper_liquidity=L, shortfall=G),
        prediction_at_real_fees=dict(
            payday_15_per_100=own_price_elasticity(0.15),
            payday_23_per_100=own_price_elasticity(0.23)),
        verification=dict(
            aggregate_observed_range=[-2.9, -0.7],
            reading=("Published aggregate elasticities reject a blanket claim that short-term "
                     "credit is Giffen; they are measured on the total-volume margin, not on "
                     "already-rationed borrowers with a fixed obligation, so the intensive-margin "
                     "prediction in the mechanism remains untested rather than falsified."),
            published=PUBLISHED_MARKET_ELASTICITIES,
            rival_hypothesis=("Carvalho et al. 2024 attribute much of this demand to mistake "
                              "rather than floor-clearing optimization."),
            prior_art=("Poulsen & Rasmussen 2008, EJOR 191(2), find financial Giffen "
                       "effects under constrained (mortgage/portfolio) choice."),
            missing_ingredient=("fee shock applied only to already-rationed borrowers with the "
                                "obligation held fixed and measured")),
        limitations=[
            "Mechanical/constrained demand, not a preference-driven Giffen good.",
            "Requires the fee to be financed or deducted from proceeds.",
            "Requires the cheaper source to be truly capped at L.",
            "No organization- or household-level fee panel was available to test it."],
        sensitivity=sensitivity)
    (ROOT / "output/results_floor_credit.json").write_text(
        json.dumps(result, indent=2, allow_nan=False))

    fees = [0.0 + 0.005 * i for i in range(0, 190)]
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.plot(fees, [required_principal(G, L, z) for z in fees])
    ax.set(xlabel="Financed fee per dollar advanced", ylabel="Gross principal borrowed",
           title="Giffen liability: a fixed net obligation makes demand rise with its own price")
    fig.tight_layout()
    fig.savefig(figures / "floor_credit_demand.png", dpi=150)
    plt.close(fig)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
