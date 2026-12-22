# Giffen Goods: A Corrected Theory, an Evidence Base, and a Ranked Candidate List

> **Subsequent audit:** the [commute report](GIFFEN_COMMUTE_REPORT.md) supersedes this document's constraint-count definition and transport novelty framing. Fixed extra constraints do not by themselves disqualify consumer Giffen demand; budget-only preferences can generate the commute effect. The full historical catalogue has not been re-audited.

*Version 2. Supersedes [MASTER_RESEARCH_PAPER.md](MASTER_RESEARCH_PAPER.md). Citations below were
located in a literature review and are reported as their authors state them, not as my own
measurements. Saved source PDFs live under `data/raw/literature/`.*

---

## 0. What version 1 got wrong

V1 was reviewed and the criticism was correct on every substantive point. Recording the errors is
part of the method, because they are all instances of the *same* mistake — letting a mechanism that
produces "more gross units" masquerade as Giffen demand.

1. **Slutsky sign error.** V1 wrote the Giffen condition as `x·(−dx/dM) > dh_x/dp`. Correct is
   `x·(−dx/dM) > −dh_x/dp`. Since `dh_x/dp ≤ 0`, the right-hand side must be the *magnitude* of the
   compensated effect. V1's version was too weak and would accept non-Giffen cases.
2. **The `b = 0` claim was false.** V1 said the single-instrument net-delivery wedge was "the
   general case" of its own-price result. It is not. With `b = 0`, quantity is `F/a`, *independent
   of price*, and the elasticity `p·b/Δ` is zero. The upward slope came from varying the
   **conversion coefficient**, which is a different comparative static entirely.
3. **Missing preference restriction.** For the two-constraint intersection to be optimal,
   `0 < γ < (P·a − p·b)/p` is required. V1 never stated it.
4. **Conflation — the central flaw.** V1 grouped genuine Giffen demand with mechanical gross-ups,
   quality/unit changes, production-input responses, and distress selling. These are not
   interchangeable, and calling them all Giffen erases the very distinction V1 tried to enforce.
5. **Contradictory corollary.** V1's remittance claim (lower fees → lower gross, higher net) broke
   its own fixed-target assumption.
6. **Unsupported novelty and history claims.** "Nobody looked," "no prior art," and "exactly one
   accepted case" are false. The literature is wide; kerosene, insurance, shochu, and family
   services all already carry Giffen claims.
7. **Numbering.** The catalogue claimed sixteen entries and contained fifteen, and the ranking
   table substituted a timing hypothesis for a good.

V2 fixes all seven. The strongest thing V1 had — the two-good requirement-and-amenity theorem — is
kept, with its conditions stated properly.

---

## 1. Definition, and the discipline that keeps it honest

A **Giffen good** is a good whose quantity demanded *rises* when its **own price** rises, holding the
budget constraint as the only constraint and holding the good's characteristics fixed. Everything
hinges on that last clause.

Holmgren (2024) states the distinction the literature already uses and V1 ignored:

> "Traditional economic theory suggests that a Giffen good exists when consumers buy more of a good
> when the price increases, *ceteris paribus*. Giffen **behavior** exists when the price of a good
> increases, but is due to another constraint."

So there are two defensible objects, and they are not the same:

- **Giffen good (strict)** — one constraint (the budget), own-price shock, all characteristics fixed.
- **Giffen behavior** — a *second* constraint is doing the work (a time constraint, an obligation, a
  ration). Creedy (1990) solves Marshall's transportation problem with two constraints; this is the
  canonical formal home of the second family.

And there is a third thing that is neither: a **gross-up**, where the *conversion coefficient*
between money paid and service delivered changes (a fee is deducted, a product spoils, a haircut
applies, package contents shrink). Quantity rises, but the good's own price and its characteristics
are not both fixed, so no ceteris-paribus own-price claim is being made.

**The master filter, therefore:** before calling anything Giffen, ask whether the *own price* moved,
whether *characteristics and coefficients* were held fixed, and whether a *second constraint* is
doing the work. If coefficients moved, it is a gross-up. If a second constraint did the work, it is
Giffen *behavior*. Only the first case is a Giffen good.

---

## 2. The formal theory

### 2.1 The Slutsky condition, correctly

For good `x` at price `p`, budget `M`:

```
dx/dp  =  ∂h_x/∂p  −  x · (∂x/∂M)
```

Since `∂h_x/∂p ≤ 0` under standard regularity, `dx/dp > 0` iff

```
x · ( − ∂x/∂M )   >   − ∂h_x/∂p .
```

Equivalently, in elasticities with budget share `s` and budget elasticity `η`:

```
ε  =  ε_compensated  −  s · η ,        Giffen iff   s · |η|  >  |ε_compensated| .
```

A large share, strong inferiority, and a small compensated response. Nothing about poverty per se.

### 2.2 The requirement-and-amenity model

Two instruments `x` and `y`, prices `p` and `P`, delivery coefficients `a` and `b` (delivered
service per unit purchased), requirement `F`, amenity parameter `γ`:

```
U(x, y)  =  min( a·x + b·y , F )  +  γ·y ,     p·x + P·y ≤ M .
```

`x` is the **efficient instrument** iff `p/a < P/b`, i.e. `Δ ≡ P·a − p·b > 0`.

**Statement of the theorem.** If

```
(i)   0 < γ < (P·a − p·b)/p        [the requirement binds: x is preferred below the floor]
(ii)  F·p/a  <  M  <  F·P/b         [affordable via x, not clearable by y alone]
```

then both constraints bind, and

```
x(p) = (F·P − b·M)/Δ ,        y(p) = (a·M − p·F)/Δ ,
∂x/∂p = b·(F·P − b·M)/Δ²  > 0 ,        ∂x/∂M = −b/Δ < 0 ,
ε_xp = p·b/Δ > 0; it need not be below 1 .
```

Three things to notice, and one to be careful about:

- **The strict interior is an interval in `M`,** `(F·p/a, F·P/b)`; derivatives at its endpoints require one-sided treatment. This is the formal content of
  "poor but not too poor": below it the requirement is unaffordable; above it the agent clears it
  entirely with the amenity instrument. Genuine Giffen behavior is always *local*.
- **The elasticity depends on prices and coefficients only** — not on `M`, not on `F`. It is
  predictable in advance. It rises in `b` and falls in `a`, so a low delivery coefficient
  *amplifies* the response.
- **Inefficiency amplifies it (worked example).** `F=100, a=b=1, p=1, P=5, M=200` gives
  `x=75, y=25, ε=0.25`. With `a=0.8`: `Δ=3`, `x=100, y=20, ε=0.333`; a 25% price rise to `p=1.25`
  moves `x` to `109.09`, **+9.1%**, against +6.67% under unit delivery.
- **The careful part.** This result requires `a` and `b` to be **fixed** across the price change.
  Differentiate with respect to `a` instead and you get `∂x/∂a < 0` — an ordinary efficiency
  response. **Moving `a` is a gross-up, not a Giffen effect.** This is exactly the line V1 blurred.

### 2.3 What the model does *not* deliver

- It does **not** contain the net-delivery wedge as an own-price case (see §0.2). The wedge belongs
  to a separate class, §3 Class B.
- It says nothing about supply. Forced liquidation (§3 Class C) requires a separate model.
- It assumes a fixed requirement within the period. Adaptation is §5 Framework F9, a hypothesis.

---

## 3. The taxonomy: four classes, not one

This is the structural repair V1 needed. Every candidate belongs to exactly one class, and only the
first class can be a Giffen good.

### Class A — True Giffen candidates
Own price ↑. Quantity ↑. Characteristics, coefficients, and all other prices fixed. One constraint.
Requires the requirement-and-amenity structure of §2.2. **This is the only class where "Giffen good"
is the right phrase.**

### Class B — Fixed-target gross-ups *(not Giffen)*
A fixed **net** target divided by a conversion coefficient that moves:
`Quantity = Target / (1 − coefficient)`. The trigger is a change in the *coefficient* (a deduction, a
spoilage rate, a haircut, a package size), not in the good's own price. These are legitimate and
often important — they explain why measured gross quantities rise during deterioration — but they
are a *different comparative static*. **Calling them Giffen erases the distinction §1 exists to make.**

### Class C — Other constrained responses
Production-input demand under an income target; supply under a nominal liability (forced
liquidation); intertemporal target saving. Each has its own literature and its own sign. Useful
analogues, not consumer Giffen goods.

### Class D — Measurement and quality artefacts
Rationing/congestion and unit contraction. Quantity appears to rise with price because either the
"price" includes a non-monetary component that moved, or the unit of quantity changed. These are
measurement problems with real welfare content, but they are not preference anomalies.

---

## 4. The evidence base

What has been claimed, and what survived. This is the part V1 lacked.

| Claim | Source | Verdict |
|---|---|---|
| **Bread/wheat, UK 1889–1904** | Stigler (1947) | **No** Giffen behavior |
| **Potatoes, Irish famine** | Rosen (1999); Read (2013) | **No** — potatoes, wheat, oats, barley all display normal demand in Cork |
| **Bacon pigs, Cork 1842–47** | Read (2013, 2017) | **Possible.** Positive price–quantity gradient in 1842–47, statistically strongest in exactly the years real incomes fell. Bacon was the cheapest meat; middle-class buyers traded down from beef. Consistent with Kohli's conjecture that *meat*, not potatoes, is where to look |
| **Quinine water, lab rats** | Battalio, Kagel & Kogut (1991) | **Yes** in a controlled laboratory budget setting |
| **Tortillas, Mexico** | McKenzie (2002) | **Inferior but not Giffen** |
| **Rice, Hunan; wheat, Gansu** | Jensen & Miller (2007, 2008) | **Strong** for rice, **weaker** for wheat. Randomized staple subsidies, ~1,300 households |
| **Rice, Bangladesh** | Lekhe et al. (2014) | Claimed |
| **Potatoes/bread, Russia 1990s** | Shachmurove & Szyrmer (2011) | Claimed, in a transition-economy subsistence setting |
| **Kerosene, US and Nigeria** | Bopp (1983); Arawomo (2019) | Claimed — **prior art for any "cheapest fuel" idea** |
| **Insurance as a service** | Hoy & Robson (1981); Briys, Dionne & Eeckhoudt (1989); Hau (2008) | Claimed — insurance is the classic *service* candidate |
| **Family services, Beijing** | Zheng et al. (2016) | Claimed |
| **Shochu (lowest-grade spirit)** | Baruch & Kannai | Satisfies a **necessary and sufficient** condition for Giffen behavior. Theory, not an estimated demand curve |
| **Study time / procrastination** | Holmgren (2024) | Constructed example of Giffen **behavior** under a second (time) constraint |

### Theory literature that constrains what is possible

- **Nachbar (1998)** gives a necessary and sufficient condition for a good to be Giffen, in terms of
  prices, preferences, and income.
- **Moffatt (2002)** asks whether Giffen behavior is compatible with the axioms of consumer theory;
  **Moffatt & Moffatt (2014)** establish the "reflexion property" and build an indirect utility
  function that is Giffen for *both* goods in non-overlapping price regions.
- **Sørensen (2007)** and **Landi (2015)** construct simple, smooth, conventional (monotone, convex)
  utility functions generating Giffen demand — so Giffen behavior is fully consistent with standard
  preferences and is a *local* property of the price space, not a pathology.
- **Doi, Iwasa & Shimomura** show Giffen behavior **can occur independent of the wealth level**, with
  a low budget share. This directly kills the "must be desperately poor" prior that V1 leaned on.
- **Le Van et al. (2019)** study demand and equilibrium with inferior and Giffen behavior.
- **Vallejo (2023)** notes that not all Giffen goods are inferior goods — leisure can be Giffen
  through a backward-bending labor supply.

### What this evidence base means for the strategy

Three corrections to the V1 worldview:

1. **The field has a wide candidate list, not one case.** V1's "exactly one accepted case" was wrong.
   The honest statement is: *one strong randomized field result (rice, Hunan), one weaker companion
   (wheat, Gansu), one laboratory confirmation, and a long tail of weaker claims.*
2. **Failure is the norm and it is informative.** Potatoes (twice), bread, and tortillas were all
   plausible candidates that failed. Most of the mechanisms in V1's catalogue have the same status.
3. **Wealth is not the binding requirement.** Per Doi et al., and per Read's middle-class bacon
   buyers, the search should not be limited to the poorest.

---

## 5. Frameworks

Ten, in the order they should be applied.

- **F1 — The ceteris-paribus discipline (master filter).** Own price moved; preferences, quality,
  unit size, delivery coefficients, and other prices fixed. Fail this and stop.
- **F2 — The two-class taxonomy.** Giffen *good* (one constraint) versus Giffen *behavior* (a second
  constraint doing the work). Holmgren (2024); Creedy (1990) for the two-constraint formal case.
- **F3 — The constraint-counting rule.** Zero constraint changes but a coefficient change → gross-up
  (neither). One constraint → classical Giffen. Two constraints → Giffen behavior.
- **F4 — Wealth independence.** Doi, Iwasa & Shimomura: Giffen behavior need not require poverty or
  a large budget share. Widen the search beyond subsistence households.
- **F5 — The requirement-unit framework.** Requirements can be stated in calories, protein,
  lumens, warmth, meat quality, hydration, connectivity, relief, social adequacy, or *time*. The
  literature has used calories and, sporadically, meat quality and time. The rest are open — but
  each still has to pass F1.
- **F6 — The substitution trap.** If the *rival's* price rose and the cheap good's quantity rose,
  that is ordinary substitution. Only own-price movements count.
- **F7 — The boundary/region principle.** The Giffen region is an interval — in `M` the model gives
  `[F·p/a, F·P/b)`, and in price it ends where the next-best option takes over. Effects are local;
  wide-range averages dilute them to nothing.
- **F8 — The delivered-quantity principle.** Where a coefficient is below one, measure *delivered*
  service, not purchased units. Where the coefficient itself moves, you are in Class B and should
  say so.
- **F9 — The adaptation principle (hypothesis).** Requirements are rigid immediately and re-anchor
  later, so any Giffen effect should be largest at short horizons and may vanish in annual data.
  This is a *hypothesis*, not a derived result, and V1 was wrong to present it as a conclusion.
  Note it is consistent with the cab-driver debate below.
- **F10 — Gross-up is not Giffen.** The rule that the whole of Class B exists.

**On the worker-fuel candidate specifically.** V1 leaned on daily income targeting. That is
contested: Camerer, Babcock, Loewenstein & Thaler (1997) found the negative wage elasticity that
motivated targeting, but Farber (2008), Buchholz (2015), and experimental work (Brandon, 2023) have
challenged or reinterpreted it, and Fisher (2025) argues drivers are neoclassical when they know
wages precisely. So the target-income mechanism cannot be assumed; it must be demonstrated.

---

## 6. The corrected candidate list

Numbered once, classed, with honest prior-art labels. **None is verified.**

### Class A — true Giffen candidates

**A1. The Giffen Rung** — the cheapest *accessible* fuel in a household's energy stack (crop residue,
firewood), with the next accessible rung as the amenity good and modern fuel behind a lump-sum
barrier. *Weakest link:* the modern fuel must be genuinely outside the choice set. *Prior art:*
kerosene claims exist (Bopp 1983; Arawomo 2019), so the idea is not new, but *rung-level* own-price
elasticities stratified by wealth appear unexplored. **Best candidate.**

**A2. The Giffen Nutrient** — the cheapest source of a nutrient (protein, iron, vitamin A): pulses,
offal, dried fish. The requirement is nutritional, not caloric. *Strength:* it is a direct test of the
generator on a second requirement in the same households — a far stronger test than replicating
calories in a new country. **Best candidate.**

**A3. The Giffen Meat** — the cheapest *acceptable* meat (bacon offal cuts, cheap cuts) as the
amenity downgrade for non-poor buyers, with better meat as the superior good. *Why it is now
elevated:* Read's Cork bacon-pig evidence is the strongest non-staple historical result, and Kohli
argued meat is more likely than potatoes to be Giffen. *Open question:* the same middle-class
substitution could be ordinary trade-down, so the own-price test (F1) must be run carefully.
**Strong candidate.**

**A4. The Giffen Vice** — the cheapest coping substance under a relief/functioning requirement.
*Prior art:* Baruch & Kannai show the lowest-grade spirit satisfies a necessary and sufficient
condition. So the theoretical case is made. What is open is an *estimated* own-price elasticity with
a sign flip between dependent and casual users. *Weakest link:* users already at the cheapest option
have nothing to sacrifice. **Interesting, partly pre-empted.**

**A5. The Giffen Ceremony** — the cheapest input meeting a rigid social standard (funeral, dowry).
*Weakest link (from the review):* a rigid ceremony bill predicts higher *spending*, not higher
*quantity*. A quantity channel must be specified — e.g. more cheap units replacing one premium unit —
and that is not automatic.

**A6. The Giffen Insurance** — the cheapest policy meeting a coverage requirement. *Prior art:*
insurance is the classic claimed service case (Hoy & Robson 1981; Briys et al. 1989; Hau 2008).
Listed for completeness; treat as pre-empted.

**A7. The Giffen Time** — study time, commuting, or any time-input under a *time* requirement, with
recreation as the amenity good. This is Giffen **behavior** under a second constraint (Holmgren
2024; Creedy 1990), not a strict Giffen good. Useful because the requirement is directly measurable
in time-use data.

### Class B — gross-ups (not Giffen)

Listed, explained, and *deliberately not* called Giffen goods.

- **B1. Borrowing under a deducted fee.** To net a fixed shortfall `G` past a rationed cheaper
  source, gross principal is `(G − L)/(1 − f)`. A fixed-obligation gross-up.
- **B2. Remittance under a deduction.** Sender targets a fixed net receipt `D`; gross `D/(1 − k)`.
  The useful empirical question is whether senders target a *net receipt* or a *fixed outlay* — that
  is what decides whether the gross-up appears at all.
- **B3. Spoilage/loss replacement.** `N/(1 − loss)`. The valuable corollary stands: better cold
  chain or metering *reduces measured gross purchases*, which is easily misread as falling demand.
- **B4. Collateral under a haircut.** To support a fixed net loan, post `D/(1 − h)`. A financing
  constraint, not a Giffen good.

### Class C — other constrained responses

- **C1. Target-income input demand** — fuel/connectivity for self-employed workers. *Conditional and
  contested*: requires a demonstrated income target (see F10 note).
- **C2. Distress sale** — supply rises as price falls when a fixed nominal payment is due. A
  *downward-sloping supply* result; the mirror of a Giffen good, not a Giffen good.
- **C3. Target saving** — required current saving rises as returns fall (`D/(1+r)^T`). Overlaps
  known target-saving results.

### Class D — measurement and quality artefacts

- **D1. Congestion** — a rationed service whose money price rises while the queue shortens. The
  effective price may fall. It changes a non-price characteristic alongside the listed price, and a
  shorter queue does not by itself prove throughput rises.
- **D2. Unit contraction** — package contents shrink. Package *counts* rise while quantity of
  contents may be unchanged. A measurement signature, not a demand anomaly.

### Candidates that failed the filter (do not re-propose)

Bread/wheat UK (Stigler 1947); Irish potatoes (Rosen 1999; Read 2013); Mexican tortillas (McKenzie
2002, inferior but not Giffen); trucked water (rival-price substitution); the cheapest housing unit
(quantity is occupancy); the cheapest metered data bundle (requirement fixes megabytes, so no
quantity channel without a coefficient change).

---

## 7. Ranking and the strongest bets

Scored on novelty **N** and likelihood **L** (1–5), now with prior art deducted where it exists.

| Rank | Candidate | Class | N | L | Note |
|---|---|---|---|---|---|
| 1 | **Giffen Rung** (inside the fuel stack) | A | 3 | 4 | Novelty reduced: kerosene claims already exist |
| 2 | **Giffen Nutrient** | A | 4 | 3 | Direct test of the generator; needs nutrient-level elasticities |
| 3 | **Giffen Meat** (inferior meat, non-poor) | A | 4 | 3 | Backed by the Cork bacon-pig evidence and Kohli's conjecture |
| 4 | **Giffen Time** | A (behavior) | 4 | 3 | Requirement directly measurable in time-use data |
| 5 | **Giffen Vice** | A | 2 | 3 | Theoretically pre-empted (shochu); empirical sign flip untested |
| 6 | Target-income input | C | 3 | 2 | Contested income-targeting premise |
| 7 | Giffen Ceremony | A | 3 | 2 | Needs an explicit quantity channel |
| 8 | Distress sale | C | 4 | 3 | Real phenomenon; not a Giffen good |
| 9 | Gross-ups B1–B4 | B | 1 | 5 | Near-arithmetic, but explicitly *not* Giffen |

**My shortlist, in agreement with the review that prompted V2:** household **fuel stacking** (A1) and
**cheap nutrient sources** (A2) are the cleanest consumer-demand candidates, with **inferior meat**
(A3) added on the strength of the Cork evidence. Target-income fuel (C1) is an interesting but
*conceptually different* research question and should not be filed as a Giffen good. Class B and
Class D are worth studying as gross-ups and as measurement issues — and should stop being called
Giffen goods.

---

## 8. Falsification protocol

For any Class A claim:

1. **Own price only** (F1, F6). Reject rival-price movements immediately.
2. **Characteristics and coefficients fixed.** Unit size, quality, delivery rate, and all other
   prices held constant. If a coefficient moved, you are in Class B — say so and stop.
3. **State the constraint count** (F3). One constraint for a Giffen good; two is Giffen behavior.
4. **Identify the constrained subgroup before looking at results** (F4). Do not assume the poorest;
   Doi et al. allow high wealth, and Read's evidence points at the middle class.
5. **Confirm the region** (F7). Report the interval and the outside option that closes it.
6. **Measure delivered service** (F8), and report both goods — including the sacrifice of the
   amenity good, which is the mechanism.
7. **Report the null.** Potatoes and tortillas failed, and those failures are results.

## 9. What would actually crack it

The literature's only strong result came from an **exogenous own-price shock applied to an
identified constrained subgroup, with both goods measured**. That is the template, and it is
replicable: randomized staple or fuel or nutrient price variation, stratified by the model's
requirement region, with the amenity good measured too.

The three concrete openings this study identifies:

1. **Inside-stack fuel rung elasticities** (A1) — the kerosene literature exists but is not
   rung-stratified, and fuel stacking is usually treated as a measurement nuisance rather than as
   the reason the Giffen region is observable.
2. **Second-requirement replication** (A2, A3) — testing the generator on nutrients and meat quality
   in the *same* population that produced the rice result. This is a far stronger test than another
   staple in another country, and nobody has run it.
3. **Wealth-stratified testing beyond subsistence** (F4) — the Doi et al. result and the Cork
   evidence both say the search should not stop at the very poor.

Nothing here upgrades the project's standing verdict. There is still no second *verified* Giffen
good. What V2 adds is a taxonomy that stops false positives, an evidence base that shows which
plausible candidates already failed, and a shortlist of three tests that would be genuinely new.
