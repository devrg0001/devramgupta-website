"""Commute theory only: no fitted parameters or empirical observations."""
import csv
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def validate(p, P, M, F, gamma):
    if not all(math.isfinite(v) for v in (p, P, M, F, gamma)):
        raise ValueError("Parameters must be finite")
    if not 0 < p < P or min(M, F, gamma) <= 0:
        raise ValueError("Require 0<p<P and M,F,gamma>0")


def hard_demand(p, P, M, F, gamma):
    validate(p, P, M, F, gamma)
    if M <= p * F:
        raise ValueError("Full attendance with positive other consumption is infeasible")
    d = P - p
    y = min(F, max(0.0, (M - p * F) / d - 1 / gamma))
    x = F - y
    z = M - p * x - P * y
    return x, y, z


def utility(x, y, z, F, gamma, A):
    if min(x, y) < 0 or z <= 0:
        return -math.inf
    return A * min(x + y, F) + gamma * min(y, F) + math.log(z)


def soft_demand(p, P, M, F, gamma, A):
    """Global optimum, including missed trips, not a forced attendance solution.

    Remove dominated bundles with x+y>F. On the remaining triangle,
    utility is affine plus log(residual budget), and the two trip marginal
    utility/cost ratios cannot both satisfy an interior FOC unless equal.
    The optimum is on an axis or x+y=F; optimize each edge exactly.
    """
    validate(p, P, M, F, gamma)
    if not math.isfinite(A) or A <= 0:
        raise ValueError("A must be positive and finite")
    candidates = [(0.0, 0.0)]
    candidates.append((min(F, max(0.0, M / p - 1 / A)), 0.0))
    candidates.append((0.0, min(F, max(0.0, M / P - 1 / (A + gamma)))))
    if M > p * F:
        x, y, _ = hard_demand(p, P, M, F, gamma)
        candidates.append((x, y))
    x, y = max(candidates, key=lambda b: utility(
        b[0], b[1], M - p * b[0] - P * b[1], F, gamma, A))
    return x, y, M - p * x - P * y


def main():
    params = dict(P=2.0, M=65.0, F=40.0, gamma=0.2, A=1.0)
    rows = []
    for p in [0.8, 1.0, 1.1, 1.2, 1.4, 1.5, 1.6]:
        x, y, z = soft_demand(p=p, **params)
        rows.append(dict(bus_fare=p, **params, bus_trips=x,
                         premium_trips=y, other_consumption=z,
                         total_trips=x+y, evidence_status="hypothetical_global_optimum"))
    table = ROOT / "output/tables/commute_theory.csv"
    table.parent.mkdir(parents=True, exist_ok=True)
    with table.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    sensitivity = []
    for ratio in [2, 3, 5]:
        for g_over_x in [0, 0.4, 0.8]:
            # g/x=0 is the limiting fixed-envelope result, not finite gamma.
            sensitivity.append(dict(premium_bus_fare_ratio=ratio,
                inverse_gamma_over_bus_quantity=g_over_x,
                bus_quantity_pct=100 * (1-g_over_x) * 0.2 / (ratio-1-0.2)))
    results = dict(status="theory_verified_empirical_giffen_not_verified",
                   parameters=params, demand=rows, sensitivity=sensitivity,
                   sensitivity_status="interior_formula_only_not_city_calibration",
                   baseline=rows[1], fare_rise=rows[3],
                   bus_quantity_pct=100*(rows[3]['bus_trips']/rows[1]['bus_trips']-1))
    path = ROOT / "output/results_commute.json"
    path.write_text(json.dumps(results, indent=2, allow_nan=False) + "\n")
    print(json.dumps(results, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
