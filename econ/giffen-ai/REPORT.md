# Can a basic AI service be a Giffen good?

## Verdict

**A basic AI API is a plausible Giffen candidate for a narrowly defined class of budget-constrained organizations, but the public data examined here do not verify actual Giffen behavior.** We can demonstrate it in a coherent fixed-preference procurement model. We cannot responsibly claim to have discovered an empirically verified AI Giffen good.

The candidate is **basic-model inference for a fixed operational workload, purchased alongside premium-model inference**. It is not “AI” in general. Giffen behavior concerns a buyer, good, and price/budget range; it is not an intrinsic label for an entire technology.

This report is about AI specifically. For a broader search over *where else* to look — the "Giffen liability" nominal-floor framing, its preference-free prediction, and its verification attempt — see [UNDER_RESEARCHED_CANDIDATE.md](UNDER_RESEARCHED_CANDIDATE.md). Its verdict is likewise *proposed, not verified*.

### Evidence ladder

| Question | Finding | Status |
|---|---|---|
| Can an organization buy more basic AI when its own price rises? | Yes in the explicit model below | Theoretical existence proof |
| Does public usage rise around an AI pricing update? | Selected combined DeepSeek Flash usage rises 13.1% | Descriptive association |
| Was that usage increase caused by the price rise at fixed buyer budgets and fixed service quality? | Not identifiable from these data | Not verified |
| Is basic AI empirically inferior as buyer budgets rise? | Buyer-level budgets are absent | Not tested |
| Is there a causal benchmark for the mechanism elsewhere? | Jensen–Miller's randomized rice subsidies | Published evidence, not replicated here |

## 1. What would qualify as Giffen behavior?

For basic AI quantity x, own price p, and nominal procurement budget M, the key condition is:

**∂x/∂p > 0**, holding M, alternative prices, service quality, preferences, and operational conditions fixed.

This is not established by higher spending, a higher basic-model share, switching to basic AI after *premium* prices rise, or rising aggregate tokens during market growth. More retries or longer outputs are also not necessarily greater comparable service consumption.

The Slutsky decomposition is:

**ε_own = ε_compensated − s_basic × η_budget**.

Here ε_compensated ≤ 0 under standard regularity conditions, s_basic is the basic good's share of the relevant budget, and η_budget is its budget elasticity. For an inferior basic service (η_budget < 0), Giffen behavior requires:

**s_basic × |η_budget| > |ε_compensated|**.

Use the budget the buyer actually optimizes over. A ring-fenced AI budget can differ dramatically from a firm's overall expenditure. Platform-wide token shares are neither organizational budget shares nor estimates of inferiority.

## 2. A valid, explicit AI procurement model

Let:

- x = basic AI task-equivalent units;
- y = premium AI task-equivalent units;
- p and P = their unit prices, with basic cheaper;
- M = fixed nominal procurement budget;
- K = a core throughput target;
- c > 0 = incremental value of premium execution.

Fixed preferences:

**U(x,y) = min(x+y, K) + c y**,

subject to **p x + P y ≤ M**, x,y ≥ 0.

This utility is concave and monotone. Core throughput has high marginal value up to K; premium service remains valuable. Preferences do not change when prices change. For **p < P/(1+c)**, basic execution delivers core throughput more economically.

In the interior mixture, where **pK < M < PK**, the optimum lies at throughput K and exhausts the budget:

**x = (PK−M)/(P−p)**,

**y = (M−pK)/(P−p)**.

Therefore:

**∂x/∂p = (PK−M)/(P−p)² > 0**,

**∂x/∂M = −1/(P−p) < 0**.

A rise in basic price reduces purchasing power; the organization sacrifices premium execution to preserve core throughput. Basic AI is both inferior and Giffen in this region.

### Numerical existence proof — not a fitted empirical model

Take K=100, M=200, P=5, c=0.05:

| Basic price | Basic units | Premium units | Total units | Total expenditure |
|---:|---:|---:|---:|---:|
| 1.00 | 75 | 25 | 100 | 200 |
| 1.25 | 80 | 20 | 100 | 200 |
| 1.50 | 85.714 | 14.286 | 100 | 200 |
| 2.00 | 100 | 0 | 100 | 200 |
| 2.50 | 80 | 0 | 80 | 200 |

**A 25% own-price rise increases basic quantity by 6.67% at an unchanged budget.** These values are illustrative currency/task units, not actual API prices or observations.

At the initial bundle:

- basic budget share = 75/200 = **0.375**;
- budget elasticity = **−2/3**;
- own-price elasticity = **+0.25**;
- compensated own-price elasticity = **0** locally.

The Slutsky equation yields 0 − 0.375×(−2/3) = +0.25. The kink allows the compensated quantity to remain constant locally; this is a special-case construction, not a universal prediction for smooth AI demand.

### Boundaries and applicability

When M≤pK, the buyer cannot reach its target and buys x=M/p, y=0; basic demand then slopes downward. When M≥PK, this stylized model buys only premium execution. Thus even this existence proof does not imply Giffen behavior at every budget or price.

Its substantive assumptions are demanding: a valuable core workload target, substitutable task execution, premium work that can be sacrificed, a binding budget, no sufficiently attractive cheaper third option, and no cheap borrowing or budget expansion. Raw tokens do not automatically satisfy task equivalence; different models, tokenizers, reasoning policies, failure rates, and retry behavior change the mapping.

See [model data](output/tables/model_demand_example.csv), [demand figure](output/figures/model_demand.png), and [model results](output/results_model.json).

## 3. Public AI evidence: what was actually checked

### Saved data

The analysis uses cached public responses obtained during this investigation:

1. OpenRouter's model rankings chart: **53 weekly labels**, with nine named top models plus an “Others” bucket per label, giving **530 rows** including Others. Named model observations are selected by rank; missing models must not be assigned zero.
2. OpenRouter's rolling-month leaderboard: **672 model/variant records**, representing **566 distinct model permaslugs**. It is an aggregate snapshot, not an organization-level panel.
3. AICostBudget pricing snapshots/events and genai-prices repository history: useful for locating possible events, but repository edit dates are not necessarily transaction-price effective dates. A dataset correction, provider switch, model successor, or alias redirect is not a clean price shock.
4. Direct verification of the DeepSeek [August announcement](https://api-docs.deepseek.com/news/news260813/).

### Crucial audit correction: leaderboard dates are not daily observations

For exactly the same DeepSeek V4.1 Flash model and date label, saved leaderboard views report:

| View | Date label | Tokens |
|---|---|---:|
| Day | 2026-10-06 | 5,107,537,657,195 |
| Week | 2026-10-06 | 29,575,737,542,111 |
| Month | 2026-10-06 | 77,457,355,475,229 |

These are different rolling-window aggregates. Treating dates in the monthly response as a daily panel creates fictitious longitudinal observations. The previous exploratory daily regressions, price/quantity panel, causal DiD/TWFE interpretations, and nonregular AIDS simulation have been withdrawn. Their outputs are segregated under `exploratory_unvalidated/`, not used as final evidence.

See [audit table](output/tables/rolling_view_audit.csv).

### Candidate event: DeepSeek V4 pricing update

The official announcement states that new pricing took effect **August 16, 2026, at 16:00 UTC**, with off-peak rates 50% below peak rates. Importantly, the announcement also describes **V4 Pro's GA release, agent improvements, reasoning controls for V4 Pro and Flash, and Responses API support**. It is therefore a joint product/pricing event, not price-only variation.

The cached third-party event record lists Flash input rates changing from $0.14 to $0.44 per million tokens and output rates from $0.28 to $1.32, with off-peak rates $0.22/$0.66. These historical amounts are **third-party-recorded rates**, not independently verified historical OpenRouter transaction prices. The official announcement verified here confirms the timing and rate schedule structure, not those old/new amounts.

Moreover, OpenRouter is an aggregator: its provider routes, caching, and customer billing can differ from DeepSeek's direct API. Applying DeepSeek's direct list-price increase to all OpenRouter usage would presume an exposure relationship we have not verified.

### Descriptive quantity calculation

Use weeks where both April and July Flash variants are explicitly present:

- Pre: weekly labels **August 3 and August 10**.
- Post: weekly labels **August 17, August 24, and August 31**.
- End before the September 10 model-retirement/redirect episode.

Combined mean reported tokens:

- pre: **15.3585 trillion**;
- post: **17.3641 trillion**;
- change: **+13.06%**.

This is a reproducible positive before/after association. It is **not an own-price elasticity or a causal price effect**. Two pre weeks, concurrent quality changes, a recently launched variant, growing market demand, selected leaderboard coverage, and unknown actual price exposure preclude identification. The choice of window is disclosed, not optimized to establish a positive effect.

See [weekly calculation](output/tables/deepseek_descriptive_weeks.csv), [usage figure](output/figures/deepseek_descriptive.png), and [audited results](output/results.json).

### What these data cannot establish

There are no buyer-level nominal budgets, stable workloads, premium substitution quantities, or randomized own-price changes. We cannot distinguish constrained buyers exhibiting Giffen behavior from growing demand, model upgrades, routing changes, new users, or changing token intensity. Nor can a negative aggregate association rule out Giffen behavior in a subset of buyers.

The appropriate conclusion is **not verified**, rather than “AI is Giffen” or “AI cannot be Giffen.” A targeted literature search in this investigation did not locate causal AI-service Giffen evidence; that search is not a systematic review or proof that none exists.

## 4. Causal benchmark: what successful verification looks like

Jensen and Miller (2008), *Giffen Behavior and Subsistence Consumption*, American Economic Review 98(4), 1553–1577, [DOI](https://www.aeaweb.org/articles?id=10.1257/aer.98.4.1553), [open manuscript](https://pmc.ncbi.nlm.nih.gov/articles/PMC2964162/).

They randomized staple-price subsidies among poor households in Hunan and Gansu. There were 1,300 households across both provinces and three survey waves. In Hunan, rice subsidies of 0.10, 0.20, or 0.30 yuan/jin changed price relative to an average baseline 1.2 yuan/jin.

Published Table 3 reports:

- Hunan rice, initial rice calorie share ≤0.80: elasticity **+0.451**, SE **0.170**, 997 household-change observations, column 3.
- Same subgroup with controls: **+0.466**, SE **0.159**, column 4.
- Initial rice calorie share >0.80: **−0.610**, SE **0.296**, column 5.

The +0.451 estimate means a 1% price increase produces approximately a 0.45% quantity increase locally for the relevant subgroup. These are **published estimates, not our replication**. The replication archive returned HTTP 403 during retrieval. Do not extrapolate this rice elasticity to AI or use it to predict the effects of very large AI price changes.

The transferable lesson is randomized price exposure and theoretically specified buyer heterogeneity—not importing a food coefficient into AI markets.

## 5. How to actually verify an AI Giffen good

### Preferred experiment

Recruit organizations with existing basic/premium procurement, binding approved budgets, and stable task types. Randomize basic-service discounts, preferably 0%, 10%, and 20%, rather than imposing unapproved price increases. Comparing full price with discounts tests whether higher effective prices increase demand. Keep the nominal procurement budget and premium prices fixed. Discounts must not be convertible to cash or silently offset by budget reallocation.

Freeze model versions, routing, quality, cache policy, and measurement conventions. Randomize at the organization level (or independent budget-owner level) to avoid spillovers. Run multiple budget cycles with a prespecified transition period and enough independent organizations; determine sample size through power simulations using pilot variance and clustering. Do not pick a sample size from platform token totals.

### Measurements

Record organization ID, assigned price, actual invoice components, budget/cap and actual binding status, model/version/provider, task category, task-equivalent basic and premium quantities, prompt/completion/cached/reasoning tokens, retries, success and quality measures, labor alternatives, budget top-ups, and timing. Separate consumption from prepaid credits and inventory.

### Prespecified estimands

Primary: the intention-to-treat effect of assigned basic-price treatment on basic task-equivalent quantity at unchanged nominal budgets. With an assigned price as an instrument for actual effective price, estimate a local price effect only if relevance and exclusion assumptions are defensible.

Estimate quantity effects and the budget-constraint interaction; do not condition on post-treatment “budget constrained” status. Define baseline strata before randomization: slack budgets, constrained mixed procurement, and basic-only corners.

Run an independently randomized budget/top-up arm to test inferiority (∂x/∂M<0). A compensated-price arm, with a prespecified baseline-bundle reimbursement, can help separate substitution from purchasing-power effects; finite reimbursements are approximations, not exact universal Hicksian compensation.

### Acceptance criteria for calling it verified

1. Own price variation is exogenous and actually affects the same basic service.
2. Basic quantity—not just spending or share—increases, with a positive uncertainty interval under valid organization-level inference.
3. Nominal budgets and alternative prices stay fixed in the primary arm.
4. Service quality/version and comparable-task definitions stay stable.
5. Premium substitution and the budget-response arm support the proposed inferiority mechanism.
6. The effect is robust to preregistered windows, missing-data treatment, and workload measures.
7. Report the exact subgroup and price/budget range, including null and opposite effects.

A natural experiment is a fallback only if price exposure, stable quality, parallel trends, uncontaminated comparison buyers, and provider routing are credible. The DeepSeek event examined here does not meet those requirements.

## 6. Reproducibility and limitations

Run the audited pipeline described in [README](README.md). It uses saved responses, makes no paid API calls, produces the final tables/figures/results, and tests the model against an independent feasible-vertex search plus numerical Slutsky and budget checks.

The final deliverable is a **validated theoretical example and audited descriptive case study**, not a new empirical discovery. Public platform statistics alone are insufficient to fulfill causal verification; organization-level experimental data are the missing ingredient.
