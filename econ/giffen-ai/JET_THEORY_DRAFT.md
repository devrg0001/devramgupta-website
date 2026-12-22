# Functional Floors, Upgrade Displacement, and the Characterization of Giffen Demand

*Theory draft for submission to a theory journal (Economic Theory / Journal of Economic Theory). Status: working draft. No empirical evidence is claimed.*

---

## Abstract

We study a consumer who must reach a functional requirement $F$ using a cheap instrument $x$ and a costlier, amenity-bearing instrument $y$, while spending the rest of a budget $M$ on outside consumption $z$. We show that completing the requirement is endogenous under a single budget constraint. Inside the interior regime, the own-price slope of the cheap instrument has a sign that we characterize exactly: it is positive if and only if $r(z)\,(P-p)\,x > z$, where $r(z) = -zW''(z)/W'(z)$ is the elasticity of marginal outside utility. Under log utility this reduces to $M < PF$. We show that the amenity premium is necessary for any strictly positive slope in this model, and that an indivisible upgrade produces a discrete adoption-cliff reversal whose sign is again characterized exactly, by the sign of $sM - FC$. All results are proved under fixed, strictly concave preferences. Numerical checks against brute-force optimization are reported in `src/test_theory_propositions.py`. The paper makes no claim of observed Giffen behavior.

---

## 1. Introduction and Positioning

Giffen demand, an upward-sloping Marshallian demand curve, is classically derived from strong income effects in a single budget constraint (Marshall, 1895; see Stigler, 1947, for the canonical skeptical test). The modern literature identifies two routes: preferences with a subsistence or survival floor (Jensen and Miller, 2008, with randomized staple subsidies in Hunan), and dual or constrained-choice settings in which an imposed requirement binds alongside the budget (Creedy, 1990; Holmgren, 2024; Hamilton, 2025).

This paper makes three narrower claims:

1. **Endogenous floor completion.** A requirement that binds with a kink can arise as the optimum of a single-budget problem with fixed concave preferences, without an external mandate (Proposition 1).
2. **An exact sign characterization.** In the interior regime with a general concave outside utility, the own-price slope of the cheap instrument has the sign of $r(z)(P-p)x - z$ (Proposition 2). This is a necessary and sufficient condition within the model, not only a sufficient one.
3. **Lumpy upgrades.** When the premium instrument comes in indivisible blocks, the upgrade is abandoned at a finite price threshold, producing a discrete upward jump in the cheap instrument, and the sign of the relative utility slope is characterized exactly (Proposition 4).

**Novelty status (open).** The characterization in Proposition 2 and the adoption-cliff result in Proposition 4 are the candidate contributions. They have **not yet been checked** against Doi, Iwasa and Shimomura (2009), Garratt (1997), Creedy (1990), Holmgren (2024) and Hamilton (2025). Before any submission, each of these must be read and the relation stated formally. Until then, the novelty claim is provisional.

---

## 2. Model

Consumer preferences over $(x, y, z) \in \mathbb{R}^3_+$:

$$U(x,y,z) = A\min(x+y,\,F) + \gamma\min(y,\,F) + W(z), \qquad A > 0,\ \gamma \ge 0,\ F > 0.$$

Budget: $px + Py + z \le M$, with normalized price 1 on $z$. Assume $0 < p < P$, set $d \equiv P - p > 0$, and let $W$ be $C^2$, strictly increasing and strictly concave on $(0,\infty)$ with $W'(z) \to \infty$ as $z \to 0$. Unit delivery coefficients are normalized to 1 throughout; Section 6 discusses relaxing this.

The requirement term $A\min(x+y, F)$ is the functional floor. The amenity term $\gamma\min(y,F)$ is the premium instrument's extra value. Both are kinked, so the problem is concave but not smooth at $x+y=F$.

---

## 3. Results

### Proposition 1 (Endogenous floor completion)

Suppose $A d > \gamma p$. Then every optimum satisfies $x^* + y^* = F$, whenever the budget allows completion.

*Proof.* Let $(x,y,z)$ be feasible with $x+y > F$. Lower $x$ until $x+y=F$ (or $x = 0$). Utility from the requirement and the amenity is unchanged, since $\min(x+y,F)=F$ and $\min(y,F)$ does not depend on $x$. The freed money raises $z$, and $W$ is strictly increasing, so the new bundle is strictly better. Hence optima have $x+y \le F$.

Suppose $x+y < F$ at an optimum with $z>0$. Adding $\varepsilon$ to $x$ costs $p\varepsilon$ of money, which lowers $z$ by $p\varepsilon$, and gains $A\varepsilon - p\varepsilon W'(z) + o(\varepsilon)$. This is positive if $A > pW'(z)$. On the frontier $x+y=F$ the first-order condition for $y$ (Proposition 2) gives $W'(z^*) = \gamma/d$, so $A > p\gamma/d$ is equivalent to $Ad > \gamma p$. Hence completion is optimal. $\square$

*Remark.* The condition $Ad > \gamma p$ is the one that makes completion optimal at the interior solution. Without it, the consumer may stop short of $F$ with $y$ or $x$ at a boundary.

### Interior regime

On the frontier $x = F - y$, budget-binding gives $z = M - pF - dy$, so the problem reduces to maximizing over $y$:

$$\Phi(y) = AF + \gamma y + W(M - pF - dy).$$

$\Phi$ is strictly concave. Its first-order condition is

$$\gamma = d\,W'(z^*), \qquad z^* = W'^{-1}(\gamma/d),$$

and the interior solution is $y^* = (M - pF - z^*)/d$, $x^* = F - y^*$. It is interior ($0 < y^* < F$, $x^* > 0$) when $pF + z^* < M < PF + z^*$.

### Proposition 2 (Exact slope characterization)

In the interior regime, the own-price slope of the cheap instrument is

$$\frac{\partial x^*}{\partial p} = \frac{x^*}{d} + \frac{W'(z^*)}{d^2\,W''(z^*)}.$$

Hence $\partial x^*/\partial p > 0$ if and only if

$$r(z^*)\,(P-p)\,x^* > z^*, \qquad r(z) \equiv -\frac{zW''(z)}{W'(z)}.$$

*Proof.* Since $W'(z^*) = \gamma/d$ holds for all $p$ in the interior, differentiating with respect to $p$ and using $dd/dp = -1$ gives $W''(z^*)\,dz^*/dp = \gamma/d^2$, so $dz^*/dp = W'(z^*)/(dW''(z^*))$. Since $x^* = F - (M - pF - z^*)/d$,

$$\frac{\partial x^*}{\partial p} = \frac{1}{d}\left(x^* + \frac{dz^*}{dp}\right) = \frac{x^*}{d} + \frac{W'}{d^2 W''}.$$

Multiply by $d^2(-W'') > 0$. The sign is that of $x^* d(-W'') - W'$, which is positive iff $x^* d(-W''/W') > 1$, i.e., $r(z^*) d x^* > z^*$. $\square$

**Log case.** With $W = \ln z$, $r \equiv 1$ and $z^* = d/\gamma$. The condition becomes $(P-p)x^* > z^*$, which is equivalent to $x^* > 1/\gamma$. Substituting $x^* = (PF-M)/d + 1/\gamma$ gives

$$\frac{\partial x^*}{\partial p} = \frac{PF - M}{(P-p)^2}, $$

so the slope is positive iff $M < PF$. This recovers the Giffen band of the two-good model, but here it is sharp: inside the interior regime, Giffen behaviour occurs exactly on the subset $pF + d/\gamma < M < PF$.

**Role of strict concavity.** Proposition 2 requires $W'' < 0$. With linear $W$ the first-order condition $\gamma = dW'$ cannot hold along a varying $p$, so the interior is not a smooth solution and the formula does not apply. Positive slope in this model therefore needs genuine curvature in outside utility.

### Proposition 3 (Amenity is necessary)

If $\gamma = 0$, then $\partial x^*/\partial p \le 0$ wherever $x^*$ is differentiable. Hence no strictly positive own-price slope exists.

*Proof.* With $\gamma = 0$, the first-order condition $0 = dW'(z)$ has no solution for $z>0$. The premium instrument is never bought beyond the boundary, so $y^*=0$ and $x^* = \min(F, M/p)$. This is constant ($=F$) when $M \ge pF$ and equals $M/p$ otherwise, with slope $-M/p^2 < 0$. $\square$

*Remark.* The proposition says that a premium instrument with a strictly positive amenity is a necessary ingredient of the mechanism within this model. It does not say that amenity is necessary for Giffen behaviour in general.

### Proposition 4 (Adoption cliff under indivisible upgrades)

Let the premium instrument be purchasable only in discrete blocks: $n \in \{0,1\}$ at block price $C$, each block displacing $s$ units of $x$ and yielding a discrete value $v > 0$. Use utility $A\min(x+ sn, F) + vn + W(z)$ with $W = \ln$, and assume $A$ is large enough that $x_n^* = F - sn$ in each state. Set $z_0 = M - pF$ and $z_1 = M - C - p(F-s)$, both positive. Then

$$\Delta U(p) \equiv U_1(p) - U_0(p) = v + \ln\frac{z_1(p)}{z_0(p)}, \qquad \frac{\partial \Delta U}{\partial p} = \frac{sM - FC}{(M - pF)(M - C - p(F-s))}.$$

Consequently:

1. $\partial \Delta U / \partial p < 0$ **if and only if** $M < FC/s$.
2. When $M < FC/s$, $\Delta U$ crosses zero at the unique price
$$p^* = \frac{M(e^v - 1) - Ce^v}{F(e^v - 1) - s e^v}.$$
3. Across $p^*$, the optimal block choice switches $n: 1 \to 0$, and the cheap instrument jumps from $F - s$ to $F$, a discrete increase of $s$.

*Proof.* Differentiate $\ln z_1 - \ln z_0$ with respect to $p$: $\partial_p \ln z_1 = -(F-s)/z_1$ and $\partial_p \ln z_0 = -F/z_0$. Their difference, combined over the common denominator, gives $F z_1 - (F-s) z_0 = sM - FC$ in the numerator, which proves the formula. Both denominators are positive by feasibility, so the sign is that of $sM - FC$. For (2), $\Delta U = 0$ gives $z_1 = e^{-v} z_0$, which solves to the stated $p^*$. (3) follows from (1) and (2) because $\Delta U$ is strictly monotone on the feasible range. $\square$

*Remark.* Part (1) is a necessity result within the model: if $M \ge FC/s$, a rise in the cheap price never causes abandonment of the upgrade in the completion regime. The abandonment requires a sufficiently small budget relative to the block cost.

---

## 4. Illustrations (hypothetical parameters)

The examples below are closed-form evaluations of the propositions, not estimates. Each is checked against brute-force optimization in `src/test_theory_propositions.py`.

**Bus-versus-express mixing (Proposition 2, log case).** With $F = 40$, $P = 2$, $\gamma = 0.2$, $A = 1$, $M = 65$, the interior band is $pF + d/\gamma < M < PF + d/\gamma$. At $p = 1.0$ the optimum is $x^* = 20$, $y^* = 20$, $z^* = 5$. At $p = 1.2$ it is $x^* = 23.75$, $y^* = 16.25$, $z^* = 4$. The bus slope is positive because $M = 65 < PF = 80$. Raising $M$ to $82$ (with $p = 1.0$) places the consumer in the normal mixer band, where $\partial x^*/\partial p = (80-82)/1 < 0$. This is a sharp illustration of Proposition 2 and not evidence that buses are Giffen.

**Nonlog outside utility (Proposition 2, general $W$).** With $W = 2\sqrt z$, $P = 4$, $F = 40$, $\gamma = 2$, $A = 1$, $p = 1$: $z^* = (d/\gamma)^2 = 2.25$, and $r = 1/2$. At $M = 60$ the optimum has $x^* \approx 34.08$, $y^* \approx 5.92$, and $\frac12 d x^* = 51.0 > 2.25 = z^*$, so the slope is positive. At $M = 158$ the optimum has $x^* \approx 1.42$, and $\frac12 d x^* \approx 2.1 < 2.25$, so the slope is negative. The finite-difference test confirms the slope formula.

**Adoption cliff (Proposition 4).** With $F = 10$, $C = 3$, $s = 2$, $v = 0.5$, the threshold budget is $FC/s = 15$. At $M = 12 < 15$, $\Delta U$ falls in $p$; the cliff price is $p^* \approx 0.890$ (the closed form is verified to zero $\Delta U$). At $M = 20 > 15$, $\Delta U$ rises in $p$, so no cliff occurs.

---

## 5. What the Framework Does Not Claim

- **No empirical evidence.** None of the illustrations is an estimate. No observed price-quantity pair in the project's data identifies the mechanism. The project's own commute audit (`output/results_commute_data_audit.json`) states that no causal estimate or subgroup verdict can be obtained from the public aggregates. The OpenRouter analysis is uncontrolled and is labeled "not verified" in `output/results.json`.
- **No general necessity beyond the model.** Proposition 3 and Proposition 4(1) are necessity results within the specified preferences. They do not show that these features are necessary for Giffen behaviour in every model.
- **No novelty claim yet.** See Section 1.
- **No wealth-independence theorem.** The model is scale-free in $(M, F)$ only through the stated band conditions. Claims about poor or non-poor consumers require data.

---

## 6. Limitations and Required Extensions

1. **Unit delivery.** Coefficients $a$ and $b$ (different delivery efficiencies) enter Proposition 2 through $\Delta = Pa - pb$. The general formula should be stated and checked before submission.
2. **Non-log outside utility** is handled by Proposition 2, but Proposition 4 is stated only for $\ln$. Extending it to general $W$ is a natural next step.
3. **Multiple blocks.** Proposition 4 covers $n \in \{0,1\}$. The general $n$ case needs an argument that the upgrade-abandonment threshold is monotone across blocks.
4. **Heterogeneity.** Aggregating over a distribution of budgets $M$ and valuations $v$ gives market demand, but this aggregation has not been formalized.

---

## 7. Empirical Identification (Plan Only)

The theory generates testable predictions, but none has been tested here.

- **Proposition 2 test.** Within a ring-fenced budget, a rise in the fare of the cheap mode should raise cheap-mode trips, reduce premium trips, and reduce outside spending, only when the consumer is in the Giffen band. A sharp test needs individual-level records with both modes, a shock to the cheap price only, and a measure of the budget band.
- **Proposition 4 test.** A lumpy upgrade (a pass or block) should be abandoned at the cliff price, with a step increase in the cheap instrument of size $s$. A sharp test needs purchase timing for the block and the cheap price path.

The search for public micro-data that satisfies these requirements found no suitable source. The strongest public benchmark, Jensen and Miller's staple subsidy experiment, tests a known subsistence case and does not test the lumpy-upgrade mechanism. Any empirical submission therefore needs a new data partner, such as a transit agency with pass and fare variation or an insurer with coinsurance changes.

---

## 8. Referee Checklist (Current Status)

| Likely referee question | Current answer | Status |
|---|---|---|
| What is new relative to Jensen and Miller, Creedy, Doi et al., Garratt, Holmgren, Hamilton? | Proposition 2 (exact sign characterization with general concave outside utility) and Proposition 4 (exact adoption-cliff sign) | **Open:** literature not yet checked against these papers |
| Are the conditions necessary? | Necessary within the model (Propositions 3 and 4(1)); sufficiency for general models not shown | Partial |
| Is the result general? | Stated for one family with linear amenity and a single requirement kink | Needs extension (Section 6) |
| Is there evidence? | None. Illustrations are hypothetical | Not claimed |
| Are the numerical examples correct? | Checked against brute-force grids and finite differences in `src/test_theory_propositions.py` | Verified for the stated examples |

---

## References (as cited in this project)

- Creedy (1990); Doi, Iwasa and Shimomura (2009); Garratt (1997); Holmgren (2024); Hamilton (2025): cited by author and year only, as in the project's earlier paper. Titles and claims were not re-read in this draft and must be checked before submission. Project copies: `data/raw/literature/holmgren2024_history.txt`, `data/raw/commute/hamilton2025.txt`.
- Jensen, R. and Miller, N. (2008). Giffen behavior and subsistence consumption. *American Economic Review*. Project copy: `data/raw/literature/jensen_miller_cid148.txt`.
- Marshall, A. (1895). *Principles of Economics*.
- Stigler, G. (1947). Notes on the history of a Giffen paradox. *Journal of Political Economy*. Cited by author and year; verify the title before submission.
