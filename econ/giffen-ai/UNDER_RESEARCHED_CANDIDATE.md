# A Giffen good nobody is looking for: the Giffen liability

This document answers a different question from [REPORT.md](REPORT.md) and [CANDIDATE_EVIDENCE.md](CANDIDATE_EVIDENCE.md).
Those asked whether a specific product class (AI) is Giffen. This one asks a prior question:
**where in the market structure has nobody even been looking, and what good would be there?**

The method requested was internal reasoning, not a market scan. So the argument below is
built from the *mechanism* that makes any Giffen good work, then asks which market has that
mechanism but has never been described in these terms. Verification comes afterwards, in
Section 5, and it is reported as it actually came out — including the strong contrary evidence.

## 1. Strip the Giffen good down to its engine

Every credible Giffen result in the literature is one mechanism wearing a costume:

1. a **floor** the household must clear (a required quantity of *something*);
2. a **cheap good** that clears the floor most economically;
3. an **expensive superior good** that delivers the floor plus an amenity;
4. a **binding budget**;
5. **no accessible cheaper substitute** for the cheap good.

Jensen and Miller (2008) do not find that Hunan households *like* rice more when it gets
expensive. They find that rice is the cheapest way to clear a **calorie requirement**, the
amenity good (meat) has to be sacrificed when real income falls, and the household must then
buy *more rice* to still clear the floor. The upward-sloping demand is the shadow of the floor.

This is why saturated searching has produced exactly one accepted real-world case (food
staples, plus weaker wheat/maize findings). Researchers keep re-running the *same engine on the
same floor* — calories — in new countries. The search has saturated **not because Giffen goods
are rare, but because searchers fix the floor's unit**.

## 2. The move nobody makes: change the *units of the floor*

The floor in the literature is **physical** — kilocalories. But nothing in the mechanism cares
that the requirement be measured in joules. A floor can be stated in:

- **nominal money** — a bill that must be paid: rent, a utility shut-off, a kid's school fee, a
  medical co-pay, an airtime/connectivity top-up needed to keep a phone that is itself the
  income source;
- **target income** — the daily earnings goal that informal and gig workers work to (the
  target-income behavior documented by Camerer, Babcock, Loewenstein and Thaler, 1997, for
  taxi drivers).

When the floor is *nominal*, the cheap good is not a foodstuff. It is an **instrument**: the
cheapest thing that closes the gap between the money you have and the money you must deliver.
That instrument exists in every constrained household's life and has a price: the **fee on
short-term credit** — payday loans, bank overdrafts, buy-now-pay-later late fees, and (the
least studied) mobile-money advances like M-Pesa/Fuliza-style "airtime credit."

Nobody calls any of these a Giffen good. They are described as traps, predatory products, or
behavioral mistakes. The reframing is the contribution: **the debt trap is a Giffen demand
curve.** And the reframing makes a sharp, falsifiable prediction that the existing literature
was not designed to test.

## 3. The candidate

> **The Giffen liability.** The good is *the principal dollars borrowed* from the cheapest
> available short-term credit instrument. Its price is the *fee per dollar advanced*.
> The floor is a fixed nominal obligation that the household must deliver.

The candidate satisfies all five conditions, in the same order as the food case:

| Condition | Food case (Jensen–Miller) | Giffen liability |
|---|---|---|
| Floor | minimum calories | fixed nominal obligation (e.g. rent) |
| Cheap good | rice | principal from high-cost credit |
| Superior good | meat | *cheaper* liquidity: savings, prime credit, a capped overdraft line |
| Binding budget | poor, subsistence zone | income < obligation; cash exhausted |
| No accessible cheaper substitute | no alternative staple | cheaper liquidity is **rationed by eligibility**, not merely absent |

The last row is the interesting one. In the food case, "no substitute" is *geographic* —
no other staple is stocked. In the credit case, the cheaper substitute **exists and is priced**,
but access to it is **rationed by creditworthiness**. This is the same structural role, an
institutional rationing constraint instead of a geographic one — and it is *documented*, not
assumed: Carvalho, Aruldas and colleagues' 2024 *Misfortune and Mistake* analysis of payday
borrowers found that only about **25% of borrowers had access to at least a week's worth of
cheaper liquidity**. Three-quarters of the market is, precisely, in the rationed region.

## 4. The falsifiable prediction

Let the obligation be `B`, available cash `Y`, closed shortfall `G = B − Y`. Let the cheaper
liquidity source be capped at `L` (an overdraft limit, a friend, a payday advance). The
residual `G − L` must come from the expensive instrument, whose fee `f` per dollar is financed
or deducted from proceeds, so the **net** amount the household receives is what matters. The
gross principal required is

```
Q(f) = (G − L) / (1 − f),      and therefore   dQ/df = (G − L)/(1 − f)^2 > 0.
```

That is a **positive own-price response with no preference assumptions at all** — it is the
arithmetic of a fixed *net* requirement with a financed fee. The own-price elasticity is

```
eps = (f/Q)(dQ/df) = f / (1 − f).
```

At a payday fee of $15 per $100 (`f = 0.15`) the prediction is **eps ≈ +0.18**; at $23/$100
(`f = 0.23`) it is **≈ +0.30**. The response is zero whenever `G ≤ L` (the household is not in
the rationed region) and the schedule steepens without bound as `f → 1`.

This is narrow and testable, and it is deliberately *not* the same claim as "payday loans are
Giffen." It is a conditional claim about the **intensive margin of already-rationed borrowers
whose obligation is fixed**.

[Computed demand schedule](output/tables/floor_credit_demand.csv) ·
[figure](output/figures/floor_credit_demand.png) · [machine-readable result](output/results_floor_credit.json)

## 5. The verification attempt — and what it actually found

I took the candidate to the best identified own-price evidence in this market. The honest
result is that **market-level credit demand is strongly downward-sloping**, i.e. a blanket
"payday credit is a Giffen good" is false. But the studies measure the wrong margin, and the
distinction is exactly the one Section 4 predicts.

| Study | Design | Own-price finding | Reading |
|---|---|---|---|
| Karlan & Zinman, *Long-Run Price Elasticities of Demand for Credit* (NBER w19106; ReStud 2019) | randomized rate offers, Mexico, 29 months | elasticity **−1.1** year 1, **−2.9** by year 3 | aggregate demand is normal and becomes *more* elastic |
| Karlan & Zinman, South Africa consumer-credit RCTs | large randomized rate cuts | very elastic to rate cuts, asymmetric | normal demand |
| Fekrazad (2020), payday rate caps, *JBF* | state cap variation | usage rises when caps fall; elasticity **0.7–1.0** | normal demand |
| Zhang & Quinn (2025/26), British Columbia payday caps | provincial caps $23→$17→$15 | **−6.6M CAD of volume per $1** fee | normal demand (N = 8 annual points) |
| Demirer, Fradkin, Tadelis & Peng (2025), NBER w34608 (LLM tokens, as a parallel) | provider-model-day panel | **−1.11** (SE 0.22) | normal demand in a different market |

So the aggregate elasticity in this exact market is somewhere around **−0.7 to −2.9**. My
mechanism predicts **+0.18 to +0.30**. Those cannot both describe the *same average borrower*.

The resolution is not hand-waving; it is a measurable composition claim. The published designs
price **all** borrowers uniformly and read **total** volume. A fee increase then moves:

- the **extensive margin** (fewer, and lower-need, borrowers) **down**, and
- the **rationed intensive margin** of Section 4 (bigger principal, fixed obligation) **up**.

Total volume is dominated by the first term, so the aggregate slope is negative **and is silent
about the sign of the second**. Testing the candidate requires conditioning on already-rationed
borrowers with a *fixed, measured* obligation and varying the fee — which is a different
estimand from every study in the table. The best available studies **do not falsify the
mechanism; they also do not support it.** Verdict: **proposed and structurally coherent,
empirically untested — not verified.**

Two further honest caveats:

- **Prior art exists, in theory.** Poulsen and Rasmussen (2008, *European Journal of Operational
  Research* 191(2), "Financial Giffen goods: Examples and counterexamples") show that
  Giffen effects *do* arise once portfolio choice is constrained (their example is mortgage
  choice), and are absent in the unconstrained Markowitz/Merton case. So "financial Giffen" is
  not virgin territory — but it was framed around mortgage/portfolio allocation, never around
  the constrained household's liquidity floor. My claim is the narrower and, I think, new one.
- **The competing explanation is behavioral, not Giffen.** Carvalho et al. (2024) attribute much
  of exactly this demand to *mistake*, not to an optimizing floor-clearing response. That is a
  serious rival hypothesis that the design in Section 4 would also have to separate.

## 6. A second candidate nobody is looking at: the Giffen *input*

The same engine, with the floor stated as a **target income** rather than an obligation, points
at a good that has, as far as this search found, *no* Giffen literature at all: the cheapest
**income-generating input** used by self-employed informal workers.

A boda-boda or taxi driver who works to a daily earnings target must, when the price of the
cheapest fuel input rises, drive *more* to hit the same target — and therefore buy *more* of the
cheapest fuel, because the cheaper-but-higher-grade alternative is barred by an upfront cost.
Here the floor (target earnings) is documented, the input price is observable, and the
prediction is the same sign as Section 4. This is the mirror image of the classic Giffen good:
not a *consumption* floor cleared by a staple, but an *earning* floor cleared by an input. The
search located the target-income labor-supply literature and the fuel-price literature, but no
study that joins them into an input-demand elasticity. **Unverified; flagged as the more
promising of the two, because the target-income floor is directly measurable.**

## 7. Verdict

- The under-explored direction is **not another staple**. It is the same mechanism with the
  floor's units changed from *physical* to **nominal**.
- The concrete, novel candidate is the **Giffen liability**: *the principal borrowed from the
  cheapest available short-term credit instrument, when a cheaper source is rationed by
  eligibility and the obligation is fixed*.
- It generates a **preference-free** prediction, `eps = f/(1−f)`, of roughly +0.18 to +0.30 in
  real payday/overdraft/mobile-advance fee ranges.
- The best identified evidence in the market gives **−0.7 to −2.9** at the *aggregate* level.
  That rejects the blanket claim but is measured on a different margin than the prediction, so
  the candidate stands as **proposed and untested**, not confirmed and not refuted.
- The right next step is the one the literature has not run: a fee shock applied **only to
  already-rationed borrowers, with the obligation held fixed and measured**.

Nothing here upgrades the project's headline verdict. There is still no second verified Giffen
good. There is now a *new place to look* that the field is not looking at, a sharp prediction,
and a test that would settle it.
