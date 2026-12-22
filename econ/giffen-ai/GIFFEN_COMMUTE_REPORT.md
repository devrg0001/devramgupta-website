# The Giffen commute: a precise candidate, not a verified discovery

## Bottom line

**Candidate:** paid local-bus commuting journeys among cash-constrained, fixed-shift workers who already alternate between a usable cheap bus and discretionary faster shared transport on the same corridor.

**Theory:** a positive own-bus-fare response is possible under fixed, concave preferences, with other consumption and without imposing attendance. It requires a particular resource band, strong enough curvature in the value of remaining consumption, and slack time/safety constraints.

**Practice:** not established. We examined transport literature, a randomized subsidy experiment, South African travel-survey documentation and a downloaded Hong Kong passenger series. None identifies a positive own-bus-fare response for this predefined segment. We cannot honestly deliver the requested “does exhibit it practically” conclusion.

**Novelty:** the underlying two-mode transport idea is demonstrably not new. The potentially useful contribution is a narrowly specified modern field test with premium-trip displacement and income-effect diagnostics. The reviewed sources did not supply that test; this is not proof no one has conducted one.

The [offline framework](COMMUTE_OFFLINE_FRAMEWORK.md) records the segment and derivation before web research; its explicitly marked curvature extension was added afterward. The [model](src/commute.py), [tests](src/test_commute.py), [theory table](output/tables/commute_theory.csv) and [results](output/results_commute.json) are reproducible, hypothetical calculations—not commuter observations.

## 1. The segment I would actually pursue

### First choice: discretionary shared-mode upgrades

Recruit on corridors where a slower cheap bus and faster shared van/express service are genuine **alternatives**, not sequential legs of the same journey. Select workers using both alternatives over at least two baseline months, with:

- Fixed-salary, stable on-site schedules and substantial costs of missing work.
- No realistic walking/cycling substitute, car access, free shuttle, habitual lift, or remote-work margin.
- Bus service that can safely meet the work schedule on the trips being studied.
- Premium trips purchased for discretionary speed/seating/comfort, so their count can fall.
- Pay-per-trip exposure rather than binding fare caps, season passes, reimbursement or protected concession fares.
- Limited readily available resources after essential obligations; premium fares observed and preferably not far above bus fares.

A roughly twofold premium fare is a useful **screening preference**, not a measured fact about a chosen city or a sufficient condition. Closely priced modes can also have easy substitution or a premium that dominates on utility per currency unit. Both the resource band and preference conditions still matter.

### Second choice: occasional taxi upgrades

The mechanism is clear, but larger price gaps generally attenuate it; surge pricing, pooling and premium supply must be measured. Avoid assuming bus-only smart-card records capture these purchases.

### Not first choice: safety-dependent night commuters

A safety premium can raise willingness to pay, but safety often makes the modes noninterchangeable. A worker who cannot safely use the bus at night cannot trade a taxi trip for that bus trip. Likewise, a worker already at the maximum bus travel time cannot add bus journeys.

These definitions are pre-treatment. Do not condition on remaining employed, continuing to mix, keeping attendance constant, or increasing bus use after the price change. Those are outcomes to measure, not sample-selection rules. A one-day observation of bus plus taxi can represent a transfer, not the intended alternating-mode behavior.

## 2. Exact theoretical conditions

Let x denote bus journeys, y premium journeys, F work journeys, p<P fares, M resources after essential expenditure, and z>0 remaining consumption at normalized price 1. With `U=gamma*y+log(z)` and fixed completion `x+y=F`, the interior optimum is:

```
d=P-p
z=d/gamma
x=(PF-M)/d+1/gamma
y=F-x.
```

The mixed-mode region is `pF+d/gamma<M<PF+d/gamma`. The **Giffen subset** is narrower:

```
pF+d/gamma<M<PF,
```

and is nonempty iff `gamma*F>1`. Bus demand is locally inferior, `dx/dM=-1/d`, and

```
dx/dp=(PF-M)/d^2=(x-1/gamma)/d.
```

Equivalently, `x*(P-p)>z`: upgrading all remaining bus journeys costs more than the remaining discretionary consumption. This is a model-dependent inequality, not an empirically validated classification algorithm. M cannot be replaced with monthly wages without measuring household obligations, other income and liquidity.

**Mixers above PF have ordinary downward-sloping demand.** Pure-bus workers in the hard model have constant bus trips until infeasibility, but real pure-bus workers can exit or skip attendance. They are not automatically a zero-effect placebo.

### This is not merely a rigid-budget trick

The budget-only preference model

```
U=A*min(x+y,F)+gamma*min(y,F)+log(z)
p*x+P*y+z<=M; x,y>=0,z>0
```

allows missed trips and other spending. At an interior completion bundle, `A*(P-p)>gamma*p` makes completing F optimal, rather than an imposed equality. Removing excess trips proves bundles above F are dominated. On the remaining triangle, exact edge optimization covers bus-only, premium-only and mixed-completion solutions, including ordinary low-resource trip skipping.

For hypothetical `F=40,p=1,P=2,M=65,gamma=.2,A=1`, the global optimum is `(x,y,z)=(20,20,5)`. Raising only p to 1.2 yields `(23.75,16.25,4)`: **18.75% more bus trips**, financed by fewer upgrades and other purchases. This is a mathematical existence example, not a calibrated forecast. A small finite fare change can move a discrete worker by zero whole trips even when the continuous demand slope is positive.

We checked exact solutions against unrestricted feasible grids covering missed attendance, both axes and excess trips, plus corners, inferiority, compensation and non-Giffen mixtures. Grids are numerical lower-bound checks; the dominated-bundle/edge argument supplies the analytic global justification.

### General curvature, not just log

At the completion kink, use `U=V(y)+W(z)`, increasing concave functions. With strictly negative second derivative along the budget line:

```
dx/dp=[W'(z)+d*x*W''(z)]/[V''(y)+d^2*W''(z)].
```

Positive demand requires `d*x*(-W''/W')>1`. For CRRA curvature r this is `r*d*x>z`; log corresponds to r=1. Premium-benefit concavity changes the magnitude, though not this sign criterion at a given interior bundle. Linear marginal value of other consumption does not produce this interior effect. Thus **attendance rigidity plus mixing is not enough**. No examined dataset estimates the required curvature for our segment.

### Compensation supplies a diagnostic

In the log mixture:

```
dh_x/dp=-1/[gamma*(P-p)]<0.
```

The substitution effect is genuinely negative; the income effect can overwhelm it. A resource top-up should reduce bus use by enabling premium upgrades. A compensated fare rise should reduce bus use. These are much more discriminating mechanism tests than a positive before/after coefficient.

The exact uncompensated finite change, while both endpoints remain interior, is:

```
(x_new-x)/x=(1-1/(gamma*x))*delta/(P-p-delta).
```

For a hypothetical 20% fare rise:

| P/p | 1/(gamma*x)=0, limiting fixed-envelope case | .4 | .8 |
|---|---:|---:|---:|
| 2 | 25.00% | 15.00% | 5.00% |
| 3 | 11.11% | 6.67% | 2.22% |
| 5 | 5.26% | 3.16% | 1.05% |

There is no evidence that the actual segment lies in any particular cell. “Realistic low single digits,” an income-band peak at 1.9–2.4 times the bus bill, a 1-in-5 probability, and a few-hundred-person power calculation are not supported by the supplied earlier simulations and are not adopted here.

## 3. What the internet investigation actually found

### A. Transport prior art is direct

[Creedy (1990), *Marshall and Edgeworth*](https://ideas.repec.org/a/bla/scotjp/v37y1990i1p18-39.html), Scottish Journal of Political Economy 37(1), 18–39: the publisher-supplied abstract explicitly says it examines Marshall's Giffen example involving two transport methods. We inspected the abstract, **not the full 1990 article**.

[Hamilton (2025), *Fantastic Giffen goods and where to find them*](https://accessecon.com/Pubs/EB/2025/Volume45/EB-25-V45-I1-P6.pdf), Economics Bulletin 45(1), 55–62, inspected in full: PDF p.3 describes Marshall's 22 May 1909 letter involving Dutch railways/canal boats, fixed distance and a budget, citing Creedy. Its subsequent organizational examples are proposed scenarios, not empirical transport confirmation. [Saved text](data/raw/commute/hamilton2025.txt#L106-L124).

Therefore “nobody has looked at Giffen transport” is false. We did not inspect the original 1909 letter, and do not claim this modern bus hypothesis is proven by historical theory.

### B. The exact London -.08/-.13 source

[Zureiqat (2008), MIT thesis](https://dspace.mit.edu/entities/publication/6112cd03-0dcc-4305-8c11-197ef9b6c79d), *Fare policy analysis for public transport: a discrete-continuous modeling approach using panel data*. The original repository abstract reports Oyster data November 2005–February 2008 and short/long-run bus fare elasticities −.08/−.13. It explicitly attributes the relatively small absolute estimates to small bus-fare variations and low sensitivity under those variations.

We verified these statements in the primary repository abstract; we did not audit the thesis estimates or reproduce them. These are negative uncompensated/model demand estimates, **not Hicksian estimates**, and cannot establish that our substitution effect is small. Nor does negative pooled demand tell us whether our particular subgroup is positive.

[Jain (2011), MIT thesis](https://dspace.mit.edu/entities/publication/2db451e2-ad91-433f-ba67-30979e0d9385) is a different study of fare policy/electronic ticketing. Its abstract uses annual-differenced regression and reports ticketing changes; it is not the source of the exact quoted pair.

### C. Stronger causal evidence points the other way in a broader population

[Brough, Freedman and Phillips (2025)](https://www.aeaweb.org/articles?id=10.1257/pol.20230460), AEJ: Economic Policy 17(3), 1–34, DOI 10.1257/pol.20230460, studies randomized free transit among low-income King County residents. The [author-linked June 2024 working paper](https://github.com/dphill12/Papers-by-David-C-Phillips/blob/main/BroughFreedmanPhillips_Manuscript.pdf) was downloaded and inspected; distinguish that version from the published article.

Working-paper §6.1, printed pp.18–19/PDF pp.18–19, reports **6–7 more card boardings per week** during the first three months and similar percentage changes after consolidating near-adjacent boardings into trips. Referencing their 2022 travel paper, it reports at least doubled overall transit use after adjusting for payment-method changes, with survey/card-sharing limitations. It cannot conclusively determine whether total trips across all modes increased. [Audited passage](data/raw/commute/brough_freedman_phillips_working.txt#L538-L580).

This is conventional demand behavior over a large price reduction, not a small own-bus-price experiment on stable premium-mode mixers. It weighs **against the broad claim “poor commuters are Giffen”**, but cannot reject a small local upward slope in our narrow band.

The [trial registry](https://www.socialscienceregistry.org/trials/5538) lists 1,797 final participants and says public data are not available. The [replication package](https://www.openicpsr.org/openicpsr/project/205981/version/V1/view) returned HTTP 403 in our access attempt. Consequently we did not reestimate subgroup effects. Do not equate available replication code with available linked confidential transit/labor records.

### D. South Africa: useful fields, wrong design for confirmation

[Statistics South Africa NHTS 2020 catalogue](https://www.datafirst.uct.ac.za/dataportal/index.php/catalog/886), DOI 10.25828/NRVJ-1663, documents collection **27 January–20 March 2020** and a cross-sectional household/person sample, not a two-month-before/two-month-after worker panel. DataFirst describes public-access anonymized data; [actual download access](https://www.datafirst.uct.ac.za/dataportal/index.php/catalog/886/get-microdata) requires a free account/login. We inspected documentation, not the respondent microdata.

The [person dictionary](https://microdata.worldbank.org/catalog/4553/data-dictionary/F3?file_name=nhts-2020-person) has 274 variables, including bus and minibus counts on the travel day (`Q253Bus_Use`, `Q2510MiniTaxi_use`), workdays (`Q49Days`), wages/pay period (`Q410Salary`, `Q411Payperiod`), employer transport support (`Q413EmployCash`), work start/arrival times, and mode-leg costs (`Q4293Cost1`, `Q4303Cost2`). These support feasibility/descriptive screening.

But two modes on one trip may be complements/transfers. The documented design does not establish repeated discretionary mixing or exogenous fare exposure; district-level geography limits corridor matching. Regressing trip counts on reported fares would conflate distance, route quality and choice. This dataset alone cannot confirm Giffen demand.

### E. Hong Kong: actual downloaded data, no subgroup identification

The [government announcement](https://www.news.gov.hk/eng/2023/05/20230530/20230530_153058_309.html) verifies bus fare changes effective **18 June 2023**: KMB average +3.9%, Citybus Hong Kong/cross-harbour and NWFB +4.9%, other networks +4.2% to +7%. Route increases differ; these operator averages are not individual effective fares.

We downloaded [Transport Department Table 2.1S](https://www.td.gov.hk/datagovhk_tis/mttd-csv/en/table21s_eng.csv) from the [official catalogue](https://data.gov.hk/en-data/dataset/hk-td-tis_17-monthly-traffic-and-transport-digest-csv). The [cached CSV](data/raw/commute/hk_table21s.csv) has **2,734 rows, six columns, January 2013–July 2026**. It records month, mode, operator, rail line, average daily passenger journeys, and indicator—not people, fares, income or commuting purpose.

[Reproducible audit](src/audit_commute_data.py), [monthly table](output/tables/hk_commute_data_audit.csv), [results](output/results_commute_data_audit.json):

| Series | May→June 2023 | May→July 2023 |
|---|---:|---:|
| All franchised buses | +1.50% | −1.46% |
| KMB | +1.48% | −1.87% |
| Citybus + NWFB combined | +1.56% | −1.27% |
| Green minibuses | +1.00% | −2.34% |
| Red minibuses | −0.45% | −4.07% |
| Taxis | +1.12% | −0.72% |

These are simple descriptive comparisons, **not elasticities or treatment effects**. June mixes untreated/treated days; month composition, seasonal travel, service and recovery trends require controls. All-rider city totals cannot establish baseline mixing, premium displacement within workers, or fixed income. Minibus fares/qualities on matching corridors were not verified, so minibuses are not valid untreated controls.

A major measurement trap: Citybus and NWFB merged on **1 July 2023**, independently verified in the [official annual digest](https://www.td.gov.hk/mini_site/atd/2025/en/section5-6.html). Comparing Citybus alone across June/July would manufacture a large rise because NWFB journeys enter its series. The audit combines the two throughout. The fall in combined bus totals neither confirms nor rejects our missing subgroup; the June rise cannot be called confirmation either.

Raw download URLs, retrieval times and SHA-256 hashes are in the [manifest](data/raw/commute/manifest.json). Downloads validate PDF headers and reject HTML error payloads. PDF extraction raised optional fontTools warnings for Hamilton; cited prose was readable, but extraction is not a verified transcription of every formula.

## 4. What would genuinely settle it

### Minimum practical data

A consenting worker panel linking fare transactions with premium-trip diaries/records, at least two baseline months, attendance and earnings, corridor schedules, actual tariff exposure, essential obligations/liquid resources, and outside-mode use. Informal cash shared-mode transactions may require diaries rather than payment-card linkage. Confirm alternatives at origin-destination/time level, not merely two modes somewhere in the week.

### Preferred identification

Partner with an operator/research institution for randomized **modest per-trip bus rebates**, leaving premium prices and bus quality unchanged. There is no need to impose a harmful fare hike: a negative bus-quantity response to a small price reduction in the predefined interior band is the reverse-direction prediction. Rebates should apply broadly enough to avoid switching only from an untreated bus operator; cap designs must not change the marginal-price question. This is a proposal, not an authorized or implemented field experiment.

Add an independently randomized unrestricted resource top-up, if ethically approved, to test inferiority. A rebate and a cash grant are not the same treatment: the rebate changes marginal incentives, the grant does not. A compensation arm can probe substitution, but baseline-quantity compensation is only first-order compensation; exact Hicksian compensation requires utility/expenditure information.

For a natural experiment instead, require corridor-level differential fare exposure with a credible counterfactual and verified stable competing fares/services. The Hong Kong aggregate series does not supply that design.

### Pre-specify the decision rule

Primary outcome: **absolute bus commute journeys per worker per period**, intention-to-treat in the preselected segment. Track premium journeys and total attendance separately. Estimate monetary exposure correctly, include workers who exit, and account for serial correlation, assignment clustering and simultaneous segment tests. A positive point estimate without uncertainty or a post-hoc profitable subgroup is insufficient.

Expected mechanism: positive local own-fare bus response, fewer premium trips, no price-induced expansion of mandatory attendance, and a negative bus response to a resource top-up. Test timetable/safety caps and third-mode exits as competing explanations. Report nulls and ordinary negative effects, not just the successful income bin.

For independent equal-sized two-arm samples, a rough normal-approximation sample size is `n_per_arm≈2*(1.96+.84)^2*sigma^2/tau^2` for 5% two-sided size/80% power. A 1.3-trip effect with SD 5 would need about 232 per arm; SD 15 needs about 2,088. These are **illustrations**, not estimates. Clustering, attrition, multiple tests and repeated measurements alter them. Large card datasets do not remove identification or power problems in a rare subgroup.

## 5. Final assessment

I would retain this as a **high-priority falsifiable candidate**, not select an income bin and announce discovery. The most defensible segment is an already-mixing worker who can sacrifice a genuinely discretionary shared-mode upgrade while preserving attendance—not the poorest worker, every mixer, or every safety-sensitive commuter.

Theoretical existence is strong. Population prevalence, real preference curvature, response magnitude and positive net own-fare demand are unknown. Transport novelty is limited by direct prior art. None of the empirical evidence examined supplies practical confirmation. The next decisive milestone is access to a properly linked worker panel or an approved operator rebate experiment, not another illustrative population simulation.

## Reproduction and verification

From the project directory:

```bash
python3 src/commute.py
python3 src/audit_commute_data.py
python3 -m unittest discover -s src -p 'test_*.py' -v
python3 -m compileall -q src
```

These use cached data and do not require internet access. Optional refresh: `python3 src/fetch_commute_evidence.py` (public sources may change). No typechecker is configured; compilation is not static typechecking. Existing gross-up tests elsewhere in the project validate arithmetic, not empirical Giffen claims. Earlier master/atlas documents remain historical exploratory material and should not override the explicit qualifications here.
