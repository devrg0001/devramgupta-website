# AI Giffen candidates: deeper public-evidence assessment

## Conclusion

**None of the four candidates is empirically verified as Giffen in the public sources examined.** New research supports useful AI-human substitution or complementarity, but the closest direct price-demand study finds a **negative**, not positive, LLM price elasticity. Your tutoring table can nevertheless be generated exactly by stable preferences, establishing possibility rather than observed behavior.

Rankings here are research-design judgments, not measured probabilities:

| Candidate | Verified public evidence | What it establishes | Giffen status / research priority |
|---|---|---|---|
| A. AI versus human tutoring | Randomized learning studies; official subscription pricing | AI can improve learning; often complements tutors | Unverified; clean household theory but pricing/substitutability obstacles |
| B. AI writing/translation versus professionals | Freelance-demand study reports declines in substitutable work | Human labor displacement after AI introduction | Unverified; strongest substitution evidence, not AI own-price evidence |
| C. AI support versus human support | 5,172-worker deployment study: 15% productivity increase | AI-assisted human productivity | Unverified; requires financing/quality/service-obligation model |
| D. Basic versus premium models | Provider-model-day price-demand study: −1.11 preferred estimate | Conventional negative short-run price response in its sample | Unverified; most measurable, but direct evidence does not support aggregate Giffen demand |

## 1. The strongest new price-demand evidence

**Demirer, Fradkin, Tadelis, and Peng (December 2025), _The Emerging Market for Intelligence: Pricing, Supply, and Demand for LLMs_, NBER Working Paper 34608.**

- [NBER abstract and provenance](https://www.nber.org/papers/w34608)
- [Public author-hosted PDF](https://andreyfradkin.com/assets/LLM_Demand_12_12_2025.pdf)
- [Saved PDF](data/raw/literature/LLM_Demand_12_12_2025.pdf)
- [Extracted Table 2 and discussion](data/raw/literature/LLM_Demand_12_12_2025.txt#L1142-L1182)

Table 2, printed page 37 (PDF page 38), reports 32,539 provider-model-day observations. Log-price coefficients are **−0.55 (SE 0.09), −1.08 (SE 0.19), and −1.11 (SE 0.22)** across specifications. The preferred third specification uses provider-model and date-model fixed effects with inference-performance controls. The authors explicitly say price endogeneity cannot be fully eliminated (introduction) and warn that OpenRouter's automatic routing can generate some observed price sensitivity (footnote 19).

Thus: the estimate suggests roughly **1.11% less provider-level token usage for a small 1% price increase**, conditional on the model and specification. It is preliminary observational evidence, not a randomized fixed-budget buyer experiment. It measures provider-model demand, not the market-level basic-tier quantity nor a selected constrained household's demand. It therefore **does not rule out a Giffen subgroup**, but is the closest evidence found and points toward ordinary downward-sloping demand.

Using a simple normal approximation, the preferred coefficient's 95% interval is −1.11 ± 1.96×0.22 = **[−1.54, −0.68]**. This calculation summarizes the reported uncertainty; it is not a replication or a correction for remaining endogeneity or routing confounds.

Do not confuse Giffen with Jevons: Giffen asks whether **higher own price increases quantity** at fixed nominal resources. Jevons concerns efficiency/lower costs increasing demand enough to offset resource savings. A negative elasticity larger than one in absolute magnitude is not Giffen behavior.

## 2. Candidate A — basic AI tutoring versus human tutoring

### Public evidence

**Tutor CoPilot randomized evaluation:** 783 tutors (388 treated, 395 comparison), 1,013 K–12 students. Tutor access to AI guidance raised topic mastery from 62% to 66% (**4 percentage points**); students of lower-rated tutors gained 9 percentage points. API costs were $1,419.66 for the treated tutors during the two-month study, approximately **$20 per tutor annually**, excluding salaries and other program costs.

Source: [J-PAL evaluation and linked working paper](https://www.povertyactionlab.org/evaluation/human-ai-cooperation-improve-tutoring-united-states).

**Kestin et al. (2025):** randomized crossover study in a Harvard undergraduate physics course (N=194), comparing a specially designed AI tutor with in-class active learning. It reports greater learning gains with the AI tutor. This is **not a comparison with purchased one-to-one human tutoring**, and neither study randomizes AI prices or household budgets.

Source: [open Scientific Reports article](https://pmc.ncbi.nlm.nih.gov/articles/PMC12179260/), DOI 10.1038/s41598-025-97652-6.

These findings establish pedagogical usefulness. Tutor CoPilot is evidence of **AI-human complementarity**, not necessarily substitution. The claim that AI is universally lower-quality or inferior as income rises is not established; in the Kestin setting the AI treatment performed better on the study's outcomes.

### Actual pricing weakens the proposed per-session story

Khanmigo publicly lists **$4/month or $44/year** for learners/families, not $1–$2 per session; teacher tools are free. [Official pricing](https://www.khanmigo.ai/pricing).

Subscription access and session consumption are different goods. A family might use more sessions after a subscription-fee rise because it cuts human tutoring, but that would be a response to a **fixed access fee**, not automatically upward-sloping demand for a per-session marginal price. A fee doubling from $4 to $8 absorbs another $4, whereas your invented table raises AI expenditure from $40 to $100. These are very different purchasing-power shocks.

For a binary subscription decision with no quantity margin, ordinary revealed preference prevents the same buyer from moving from nonpurchase at a lower fee to purchase at a higher fee under unchanged preferences, income, and other opportunities: the higher-fee purchase was already affordable at the lower fee. Intensive usage conditional on purchase needs separate analysis.

**Best test:** metered AI practice, a binding baseline tutoring budget, continuing human purchases, and comparable practice/learning units. Randomize the AI unit price without changing pedagogy or access, record both quantities, and independently vary the budget.

## 3. Your exact tutoring example is optimizable

Your table leaves the human quantity and unit price unspecified. Add these **hypothetical assumptions**, not market observations:

- human-session price stays at $6;
- budget stays at $100;
- both types contribute one comparable core practice unit;
- the student values reaching 50 core units, plus a small extra benefit from human personalization;
- stable utility: **U(x,y)=min(x+y,50)+0.05y**;
- prices: AI p changes; human P=6 stays fixed.

Maximize this concave utility subject to **px+6y≤100**, x,y≥0. For p<6/1.05, basic practice is cheaper per core-utility increment. At the 50-unit kink, the optimizing mixture solves:

**x=(6×50−100)/(6−p)=200/(6−p)**,

**y=(100−50p)/(6−p)**,

while 1≤p≤2. These solutions are nonnegative and exhaust the budget.

| AI unit price | AI sessions | Human sessions | AI spending | Human spending | Total spending |
|---:|---:|---:|---:|---:|---:|
| $1 | 40 | 10 | $40 | $60 | $100 |
| $2 | 50 | 0 | $100 | $0 | $100 |

This reproduces your exact example as **optimal choices under unchanged preferences**, not just budget-feasible invented bundles. AI price doubles and AI quantity rises **25%**. In the interior, ∂x/∂p=200/(6−p)²>0 and ∂x/∂M=−1/(6−p)<0. At p=1, the AI budget share is 0.4, budget elasticity −0.5, compensated own-price elasticity 0, and Marshallian own-price elasticity +0.2. The Slutsky identity gives 0−0.4×(−0.5)=+0.2.

At p>2, the student can no longer reach the 50-unit target using basic practice and buys x=100/p; demand then slopes downward. The $2 point is the boundary, not an indefinitely upward-sloping demand curve.

The $6 human price and equality of practice units are chosen for this mathematical example. Real human sessions may deliver very different learning outcomes; replace raw session counts with a credible task/learning-unit mapping. The model establishes an existence proof only. It neither fits observed preferences nor verifies any named tutoring service as Giffen.

See [computed tutoring table](output/tables/tutoring_example.csv), [model results](output/results_model.json), and [tests](src/test_analysis.py). The test checks these choices against an independent grid of feasible allocations.

## 4. Candidate B — writing/translation versus professional services

**Teutloff et al. (2025), _Winners and Losers of Generative AI: Early Evidence of Shifts in Freelancer Demand_, Journal of Economic Behavior & Organization.** The study partitions job postings into 116 skill clusters. Demand for substitutable skills such as writing and translation declined **20–50% relative to the counterfactual trend** after ChatGPT's launch, particularly short-duration work.

Source: [research institution's paper summary](https://www.etla.fi/en/publications/academic-publications/winners-and-losers-of-generative-ai-early-evidence-of-shifts-in-freelancer-demand/).

This is meaningful evidence that AI can replace some purchased human work. But the treatment is AI's introduction, **not a rise in AI's own price**. A decline in human job postings also does not measure the same buyers' AI quantities, resources, or income elasticity. You have evidence for one prerequisite (substitution), not the Giffen result.

**Tariffs matter:** DeepL's current official help page describes Growth as a fixed monthly/yearly fee including characters, with usage billing above included amounts and optional cost controls. The Developer plan has a 1,000,000-character total trial allowance; the legacy Free and Pro plans can no longer be purchased. Older search snippets quoting 500,000 free characters monthly refer to legacy plans. [Official plan description](https://support.deepl.com/hc/en-us/articles/360021200939-DeepL-API-plans).

Included allowances, free alternatives, and other AI providers complicate any single constant unit price and weaken the “no cheap substitute” premise. Translation can have a fixed deliverable (documents/words due by a deadline), making the throughput model useful, but professional quality, legal certification, and post-editing may make humans complements or indispensable inputs.

**Best test:** budget-constrained buyers with recurrent comparable documents and observed professional spending; stable translation quality; randomized marginal AI prices above allowances; complete measurement of free/other-provider substitution. Judge quality-adjusted completed translation, not just generated text.

## 5. Candidate C — AI support versus human support

**Brynjolfsson, Li, and Raymond (2025), _Generative AI at Work_, Quarterly Journal of Economics 140(2), 889–942.** Data from **5,172 support agents** show a **15% average increase in issues resolved per hour** following staggered AI-assistant introduction, with substantial heterogeneity.

Source: [Stanford publication abstract](https://www.gsb.stanford.edu/faculty-research/publications/generative-ai-work).

This is evidence of productivity improvement when humans use AI—not evidence that higher AI prices cause a business to fire humans and automate more. No randomized own-price rise with fixed corporate resources is reported in that abstract.

### Why ordinary firm demand is different

For a fixed support output/quality requirement, let a firm minimize input cost over the **same feasible technology set**. Let optimal bundles be (a₁,h₁) at AI price p₁ and (a₂,h₂) at p₂>p₁, with human price w fixed. Optimality gives:

p₁a₁+wh₁≤p₁a₂+wh₂,

p₂a₂+wh₂≤p₂a₁+wh₁.

Adding yields **(p₂−p₁)(a₂−a₁)≤0**, so **a₂≤a₁**. Ordinary cost-minimizing input demand cannot increase with its own price under these conditions. This revealed-preference argument also covers fixed contract costs if they are unchanged and part of the same cost function/feasible set.

To get your mechanism, add a **binding financing/budget constraint and a service/quality tradeoff**. The earlier utility/objective model then applies to the organization's service allocation rather than ordinary conditional input demand. If increased AI spending makes a minimum-fee human contract infeasible, the budget changes the feasible choices: the firm may switch discretely. That can be real upward-sloping *budget-constrained procurement*, but it is not established by the ordinary production model or by calling AI “necessary.”

**Best test:** organizations with fixed funding and obligations, observing service quality and resolved cases, not just token volume. Record contract minimums and show whether the effect is a discrete contract threshold, a quality reduction, or a continuous purchasing-power effect. Without that distinction, “Giffen-like procurement” is safer than “verified Giffen input.”

## 6. Candidate D — basic versus premium AI models

This remains the most directly measurable candidate. A buyer's routing logs can show that the **same tasks** move from premium to basic after a basic-price shock. But tasks and service quality must be fixed or measured, basic inference must be inferior as budgets rise, and premium usage must be available to sacrifice.

The NBER paper's −1.11 estimate is the most relevant contrary evidence found, with the limitations noted above. It also observes that most multi-model firms concentrate usage on one model, which cautions against assuming everyone routinely mixes basic and premium tiers.

OpenRouter's [State of AI study](https://openrouter.ai/state-of-ai), covering over 100 trillion tokens, explicitly labels its data **observational**. Its discussion of weak price sensitivity is not evidence of a positive own-price response or inferiority. Weakly negative demand, quality premiums, switching costs, and routing are different explanations.

The earlier local DeepSeek before/after case remains descriptive only: price changes coincided with quality changes; direct-provider pricing exposure on OpenRouter was not verified. This new literature does not turn that case into causal evidence.

**Best test:** a randomized basic-model discount under a fixed prepaid budget, with model versions/routing frozen and unchanged premium rates. Compare higher versus lower effective basic prices; measure both absolute basic quantity and quality-adjusted task completion. An independent budget arm tests inferiority. Do not infer Giffen demand from a larger basic *share* while all usage shrinks.

## 7. Assessment of the proposed “substitution trap” claims

- **Severe budget impact:** plausible for a ring-fenced constrained buyer; not established by aggregate AI adoption. Very cheap tools can be too small a budget share to generate the claimed purchasing-power shock.
- **Lack of substitutes:** needs direct evidence. Free plans, competing providers, self-hosting, scheduling, simpler software, and doing less work may be available. Specialist quality/security requirements may restrict these alternatives.
- **Dropping humans after AI gets more expensive:** possible under constrained mixed procurement, but not demonstrated by AI adoption or labor-displacement studies. Humans may instead be complementary.
- **Income effect dominance:** a condition to estimate, not an explanation proven by a positive correlation. Test basic demand's budget elasticity and compensated response separately where feasible.
- **Dominant necessity alone:** insufficient. A budget-constrained AI-only buyer has x=M/p, hence negative elasticity −1. Some premium alternative must remain to sacrifice for this particular mechanism.

## 8. What was verified and what remains missing

Verified here: public source statements above, exact negative price coefficients in the saved NBER PDF, the tutoring table's mathematical optimum, and disclosure of study designs and their limits. Numerical study findings are **published estimates**, not our replications. The local tutoring calculation is a **theoretical result**, not data from a household.

The search did not locate a public study demonstrating a positive AI own-price effect at fixed buyer resources with service quality held stable and inferiority identified. This is a targeted search, not a proof no such study exists. The conclusion should be:

> Basic AI may exhibit Giffen behavior in a constrained mixed-service regime. Public research establishes AI's usefulness, some displacement of professional work, and conventional negative LLM price responses, but does not yet verify any of these four AI services as Giffen goods.
