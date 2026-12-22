# Candidate: glucose test strips at the intermittent-sensor adoption cliff

## Offline proposal, recorded before the novelty search

**Good:** finger-prick blood-glucose test strips purchased by self-paying adults who already alternate between finger-prick monitoring and intermittently purchased continuous glucose monitoring (CGM) sensors.

**First-principles insight:** an expensive substitute need not be bought in divisible units. A fixed-duration sensor creates a lumpy upgrade. Raising the price of the cheap fallback can consume enough resources that a consumer drops an entire upgrade, causing a large jump in cheap-good quantity. The relative-price substitution incentive points toward the sensor, but the lost purchasing power can dominate. This is an **adoption-cliff** hypothesis, not merely the smooth two-mode commuting example.

The strongest proposed segment is self-paying, medically suitable intermittent CGM users with stable monitoring needs, no reimbursement, no easily available borrowing/transfers, and limited resources after essential spending. Clinical substitution must be appropriate for the individual. The hypothesis does not recommend changing a monitoring plan or reducing medically necessary checks. No experimental fare/medical-price increase is proposed.

## Exact hypothetical model

Let x be strip-based monitoring units, n in {0,1,2} fixed-duration sensors, p strip price, C sensor price, s strip units displaced per sensor, F monitoring target, M resources after essentials. Let z>0 other consumption at price 1. Use fixed preferences:

```
U=A*min(x+s*n,F)+v*n+log(z)
p*x+C*n+z<=M; x>=0; n in {0,1,2}.
```

This is a budget-only consumer problem, not an imposed equality. Units are illustrative effective monitoring units; actual CGM measurements and finger-prick checks are not literally interchangeable counts. The model assumes an independently defensible clinical plan mapping sensor coverage into displaced strip checks. Some strip checks remain necessary with CGM; the numerical example simplifies this and is not a clinical recommendation.

For any affordable n, choose

```
x_n=min(max(F-s*n,0), max((M-C*n)/p-1/A,0))
z_n=M-C*n-p*x_n.
```

Compare utilities across **all** affordable sensor choices. If completing the target is optimal in both n=0 and n=1, write

```
z0=M-pF; z1=M-C-p(F-s)
U1-U0=v+log(z1/z0)
d(U1-U0)/dp=(s*M-F*C)/(z0*z1).
```

Thus a strip-price increase lowers the relative utility of the sensor upgrade iff `M<F*C/s`. An actual reversal additionally requires the utility difference to cross zero, both regimes to remain feasible and complete, and other options not to dominate. If M>=F*C/s this particular adoption-cliff mechanism does not occur.

**Illustrative parameters, not prices or observed behavior:** F=120,s=60,C=60,M=100,A=1,v=1.1. At p=.25 the global optimum buys one sensor and 60 strip units, leaving z=25. At p=.35 it buys no sensor and 120 strip units, leaving z=58. Both use the same preferences and resources; two sensors cost 120 and are unaffordable at either price. All feasible below-target bundles must also be checked, rather than assuming target attainment.

This is a finite-price Giffen reversal: +40% own price, +100% quantity in the hypothetical model. It is not a positive derivative everywhere. Individual demand is flat within the full-monitoring regimes and jumps upward at the adoption threshold; at sufficiently high prices it falls when completion is no longer optimal/affordable. Heterogeneity in upgrade valuations can turn the individual jumps into an upward-sloping segment of average demand, but does not establish that an actual population has that distribution.

A resource increase can instead restore a sensor and lower strip demand: discrete inferiority. Usual differentiable Slutsky formulas must not be applied across an indivisible-choice jump. A strip price change that also changes strip quality, insurer coverage, prescribing rules or sensor price is not the isolated own-price effect.

## What would invalidate the practical candidate

- CGM access is continuous/insured rather than bought intermittently with cash.
- Strips and sensors are complements for the relevant clinical plan, so sensors do not displace enough strips.
- People simply ration monitoring, obtain free supplies, switch strip brands, or borrow instead.
- The strip expenditure shock is too small to cause any sensor purchase to change.
- The apparent price increase comes from buying a smaller pack or a different brand.
- Purchases reflect stockpiling, expiring stock, prescription changes, or insurance deductibles rather than consumption.
- The needed income band or sufficiently high preference for completing monitoring is empty in real users.

This is a candidate for independent literature and data checks. Neither novelty nor practical Giffen behavior is established at the offline stage.

## Subsequent literature check

### What appears distinctive—and what is not new

Targeted searches on October 8, 2026 for `Giffen test strips`, `Giffen continuous glucose sensor`, and `Giffen blood glucose demand` did not locate a study of the proposed strip-price-induced sensor abandonment mechanism. That is a limited search result, **not proof of an entirely unresearched good**. Terminology-free or unpublished work may exist.

The general indivisibility mechanism is already established theory: [Rod Garratt (1997), *Indivisibilities, Inferior Goods, and Giffen Goods*](https://ideas.repec.org/a/cje/issued/v30y1997i1p246-51.html), Canadian Journal of Economics 30(1), 246–251. The inspected publisher-supplied abstract explicitly says an indivisible good can make a divisible good inferior and possibly Giffen. Full text was not inspected. Our possible novelty is the **specific modern glucose-monitoring application and subgroup**, not inventing lumpiness as a theory of Giffen demand.

Test-strip demand itself has been researched: [Karter et al. (2007), *Effect of Cost-sharing Changes on Self-monitoring of Blood Glucose*](https://pmc.ncbi.nlm.nih.gov/articles/PMC2292835/), American Journal of Managed Care 13(7), 408–416. Its natural-experiment cohorts examine 2000/2002 benefit changes; free strips did not increase utilization, and introducing coinsurance reduced it by approximately 1–3 strips/month. This is not positive own-price evidence. It does not test contemporary cash-paying intermittent-CGM users, but rules out claiming that glucose-strip demand has never been studied.

### Real-world ingredients are documented, not the reversal

[Ziegler et al. (published online 2020), *Intermittent Use of Continuous Glucose Monitoring: Expanding the Clinical Value of CGM*](https://pmc.ncbi.nlm.nih.gov/articles/PMC8120049/), DOI 10.1177/1932296820905577, discusses cost as a reason for noncontinuous CGM, self-payers, and using SMBG between CGM intervals. It distinguishes actual noncontinuous wearing from **intermittently scanned** CGM: the latter is a device-reading method and does not mean buying sensors intermittently. It is a clinical review, not a price-demand study, and does not establish the prevalence of our subgroup or causally link strip prices to sensor abandonment.

[Ewen et al. (2025), *Availability, prices and affordability of self-monitoring blood glucose devices: surveys in six low-income and middle-income countries*](https://pmc.ncbi.nlm.nih.gov/articles/PMC11865750/), DOI 10.1136/bmjph-2024-001128, surveys facility/online prices in 2022–2023. Its abstract reports median strip prices US$0.27–0.56 and substantial sensor affordability burdens. Its detailed results include Peru Libre sensor prices US$67 for 14 days and Indonesian online median sensor prices US$107. These are historical outlet prices, not patient transaction panels or calibrated parameters for the existence example. The abstract and detailed country discussion have differing coverage of sensor-price ranges; use country-specific statements rather than pretending one global range summarizes every product.

The documented affordability problems make the mechanism worth investigating, but also make **monitoring rationing** a strong competing explanation. Neither paper observes more strips following a strip-price increase. The actual displacement s, target F, remaining resources M and valuation v have not been estimated.

## Test that could distinguish it

Study independently occurring price changes for an unchanged strip product among baseline cash-paying alternating users, with stable sensor prices and clinical care. Track strip **consumption**, sensor-covered days, inventories, monitoring adherence, actual cash resources and coverage changes. A convincing pattern would be more strips with fewer sensor-covered days, not merely more strip spending or more strips after a sensor-price increase.

The model predicts concentration near the sensor adoption threshold and reversal after a sufficiently large resource top-up restores sensor use. Avoid selecting the threshold after looking at the outcome; establish baseline eligibility and evaluate uncertainty/multiple comparisons. Do not create harmful medical price increases or recommend cheaper monitoring substitutions. Any patient study requires appropriate clinical supervision, consent and ethics review.

## Verdict and reproducibility

**A potentially under-tested Giffen candidate, not a newly discovered empirical Giffen good.** The application is different from the prior commute candidate; the general economic mechanism has prior art. Evidence currently supports the existence of relevant ingredients, not the predicted positive own-price response.

The hypothetical bundles were checked by global comparison of all affordable sensor states and a 20,000-point strip grid within each state, including below-target and above-target purchases. The relative-utility derivative was independently checked by finite differences. Durable checks: [test_monitoring.py](src/test_monitoring.py). Run `python3 -m unittest discover -s src -p 'test_*.py' -v` from this project directory. These checks establish only model correctness, not medical suitability or empirical behavior.
