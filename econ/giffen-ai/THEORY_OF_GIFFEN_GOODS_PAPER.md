# A Unified Theory of Giffen Goods: Functional Floors, Upgrade Displacement, and the Architecture of Upward-Sloping Demand

> **Epistemic Status & Scope:** This paper presents a unified **theoretical framework** and mathematical taxonomy for generating, screening, and understanding Giffen candidates from first principles. Every worked numerical example below is an **exact mathematical optimization under fixed, concave preferences** (verified programmatically in this repository), not an empirical parameter estimate or a claim of observed real-world confirmation.

---

## Abstract

For over a century, the search for Giffen goods has been treated as an empirical hunt for anomalous commodities—almost always dietary staples consumed in extreme poverty. Despite decades of searching, randomized field evidence has largely remained confined to subsistence calories (Jensen & Miller, 2008), while famous historical candidates such as Irish famine potatoes (Rosen, 1999; Read, 2013) and British wheat (Stigler, 1947) failed empirical scrutiny. 

This paper argues that the search has stalled because economists have hunted *commodities* rather than modeling the *structural architecture* that forces upward-sloping demand. Synthesizing insights developed across our multi-sector investigations—spanning artificial intelligence procurement ([REPORT.md](REPORT.md)), educational tutoring ([CANDIDATE_EVIDENCE.md](CANDIDATE_EVIDENCE.md)), urban commuting ([GIFFEN_COMMUTE_REPORT.md](GIFFEN_COMMUTE_REPORT.md)), medical self-monitoring ([NEW_CANDIDATE_MONITORING.md](NEW_CANDIDATE_MONITORING.md)), and short-term liquidity ([UNDER_RESEARCHED_CANDIDATE.md](UNDER_RESEARCHED_CANDIDATE.md))—we propose a general theory of Giffen goods built on **functional requirement floors** and **discretionary upgrade displacement**.

From this framework, we derive seven fundamental insights into the nature of Giffen goods:
1. **Giffenness is a relational property of a delivery regime, not an intrinsic property of a commodity.**
2. **Dual constraints do not require ad hoc external mandates:** a hard requirement floor emerges endogenously as a global optimum of a single-budget, fixed-preference consumer problem whenever the marginal utility of completing the floor exceeds the cost-weighted amenity premium.
3. **Mixing and requirement completion are necessary but not sufficient:** in a three-good world with outside consumption, a positive own-price slope requires sufficiently sharp curvature in the marginal utility of remaining discretionary consumption ($r \cdot d \cdot x > z$). Consequently, the Giffen region is strictly narrower than the mixed-consumption region.
4. **Indivisible upgrades create discrete "adoption-cliff" Giffen reversals:** when the superior substitute is lumpy (a fixed-duration medical sensor, a pass, a durable contract), a price increase in the divisible fallback can trigger the abandonment of an entire upgrade block, causing a discontinuous upward jump in fallback demand.
5. **Giffen behavior is inherently local and non-poverty-exclusive:** it occurs only within a bounded resource interval $(M_{\min}, M_{\max})$—making pooled market regressions systematically blind to it—and can arise at any wealth level where an agent optimizes against a binding functional floor or ring-fenced envelope.
6. **Genuine Giffen demand must be rigorously separated from mechanical gross-ups:** proportional transaction fees, spoilage, and shrinkage produce upward-sloping gross volume ($Q = D/(1-k)$) via conversion-coefficient shifts rather than preference-driven own-price effects.
7. **The Substitution Trap eliminates most intuitive candidates:** true Giffen behavior requires the fallback's *own* price to rise while rival prices, quality, and delivery coefficients remain strictly constant.

We illustrate the power of the framework with five fully worked mathematical examples across three structural generators—Basic vs. Premium AI Inference, AI vs. Human Tutoring, Household Energy-Stack Rungs, Paid Commuter Bus Trips, and Blood-Glucose Test Strips at the CGM Sensor Cliff—alongside an explicit boundary comparison with Nominal-Floor Credit Gross-Ups.

---

## 1. Introduction: Why the Commodity Search Stalled

Marshall's (1895) famous conjecture—that a rise in the price of bread could drain the purchasing power of working-class families so severely that they curtail meat consumption and buy *more* bread to stave off hunger—established the Giffen good as the canonical paradox of microeconomic demand theory. Yet for more than a century after Marshall, empirical economics struggled to verify a single unambiguous case in market data. Stigler (1947) dismantled the British wheat claim; Rosen (1999) and Read (2013) showed that Irish potatoes exhibited normal downward-sloping demand during the Great Famine; McKenzie (2002) demonstrated that Mexican tortillas are strongly inferior yet strictly normal in price. Only when Jensen and Miller (2008) randomized price subsidies for dietary staples among poor households in Hunan, China, did the profession obtain clean causal evidence of a positive Marshallian own-price elasticity ($+0.451$ for households in the interior subsistence band).

Why did forty years of econometric searching yield almost nothing beyond Hunan rice? The conventional answer is that Giffen goods are pathological curiosities that rarely exist in nature. 

The thesis of this paper is different: **researchers have been looking in the wrong way and in the wrong places.** Specifically, the literature has treated the Giffen search as an inductive hunt by *commodity association* ("Rice worked in Hunan; let us try wheat, cassava, or tortillas in another low-income country"). That approach obscures the underlying mathematical engine. Households in Hunan did not develop an affinity for expensive rice; rather, they faced a **conserved functional requirement** (a daily caloric floor), a **cost-efficient baseline instrument** (rice), and a **costlier amenity-bearing substitute** (meat/fats) under a binding resource constraint.

Once the mechanism is abstracted from kilocalories, two realizations follow immediately:
1. Any conserved functional requirement—whether measured in computational task throughput, completed work commutes, clinical blood-glucose checks, cooking thermal energy, or instructional practice sessions—can serve as the floor.
2. Many intuitive "poverty trap" or "distress demand" phenomena that appear similar on the surface are actually **counterfeits** (such as rival-price substitution or mechanical fee gross-ups) that must be filtered out before empirical testing begins.

This paper synthesizes the formal apparatus developed across our research program into a unified theory. Section 2 establishes what Giffen goods fundamentally are through seven core theoretical propositions. Section 3 presents the Master Diagnostic Filter that separates true Giffen demand from three adjacent structural classes. Section 4 develops the three formal mathematical generators of true Giffen demand (Generator I: Linear Floor-and-Amenity; Generator II: Three-Good Smooth-Outside-Consumption; Generator III: Indivisible-Upgrade Adoption Cliff). Section 5 works through five detailed candidate applications and one non-Giffen boundary case, complete with closed-form equations and exact numerical solutions. Section 6 synthesizes how the framework guides empirical identification without conflating theoretical existence with practical proof.

---

## 2. The Fundamental Nature of Giffen Goods: Seven Theoretical Realizations

Thinking about Giffen goods from first principles—and correcting the missteps documented in earlier iterations of this research ([MASTER_STUDY_V2.md](MASTER_STUDY_V2.md), [COMMUTE_OFFLINE_FRAMEWORK.md](COMMUTE_OFFLINE_FRAMEWORK.md))—reveals seven foundational propositions about their nature.

### Realization 1: Giffenness is a Relational Property of a Delivery Regime, Not a Commodity
There is no such thing as an intrinsically "Giffen commodity." Rice is not Giffen for wealthy households in Hunan, nor is it Giffen for destitute households consuming *only* rice (Jensen & Miller, 2008). Likewise, basic AI inference ([REPORT.md](REPORT.md)) or local bus transit ([GIFFEN_COMMUTE_REPORT.md](GIFFEN_COMMUTE_REPORT.md)) is not Giffen in the aggregate market. 

Giffen behavior is a property of a **structural triad**:
1. A high-priority **functional requirement floor** $F$ (measured in delivered service units).
2. A **cost-efficient baseline good** $x$ at price $p$ (which clears $F$ at the lowest monetary cost per unit of core function, $p/a < P/b$).
3. A **discretionary superior substitute** $y$ at price $P$ (which clears $F$ while providing an extra quality, speed, comfort, or convenience amenity $\gamma > 0$).

Upward-sloping demand for $x$ is simply the shadow cast by the sacrifice of $y$ when a rise in $p$ erodes the buyer's real purchasing power. Without an active buffer of $y$ currently being purchased and available to sacrifice, the mechanism cannot operate.

### Realization 2: The Endogeneity of Dual Constraints (Reconciling "Giffen Goods" and "Giffen Behavior")
A long-standing debate in microeconomic theory distinguishes between a **strict Giffen good** (where consumers maximize utility subject *only* to a single monetary budget constraint $px + Py \le M$) and **Giffen behavior** under dual constraints (where an external physical, temporal, or institutional requirement $ax + by = F$ is imposed alongside the budget constraint; see Creedy, 1990; Haagsma, 2012; Holmgren, 2024; Hamilton, 2025).

While distinguishing imposed constraints from preference-driven choices is important, our derivations ([COMMUTE_OFFLINE_FRAMEWORK.md](COMMUTE_OFFLINE_FRAMEWORK.md#L56-L78)) prove that **the dual-constraint intersection does not require an externally forced mandate**. Consider a single-constraint, budget-only consumer problem with fixed, globally concave preferences over all nonnegative bundles $(x, y, z)$:

$$U(x, y, z) = A \min(ax + by, F) + \gamma \min(y, F/b) + W(z) \quad \text{s.t.} \quad px + Py + z \le M$$

Here $A > 0$ represents the marginal utility of fulfilling the core functional target up to saturation $F$, $\gamma > 0$ is the amenity premium of the superior instrument $y$, and $W(z)$ is utility from outside consumption $z$. As long as $A$ is sufficiently large relative to the price-adjusted amenity premium—specifically, when $A(Pa - pb) > \gamma p$ in the unit-delivery case—completing the functional target $ax + by = F$ is **endogenously chosen as the global utility maximum** inside the intermediate budget band. At very low budgets ($M \le pF/a$), the consumer optimally falls short of $F$ rather than violating feasibility. Thus, the "requirement floor" is simply a sharp kink in standard concave preferences; dual-constraint Giffen behavior embeds seamlessly into classical single-budget consumer theory.

### Realization 3: Mixing and Floor Completion Are Necessary, Not Sufficient (The Outside-Consumption Curvature Theorem)
In textbook two-good models where the entire budget $M$ is spent exclusively on $x$ and $y$ ($px + Py = M$) and the floor $x + y = F$ binds, budget exhaustion mechanically determines the mixture: $x = (PF - M)/(P - p)$. Differentiating with respect to $p$ yields $\partial x / \partial p = (PF - M)/(P - p)^2 > 0$ across the *entire* mixed-consumption band $pF < M < PF$. In that simplified world, any agent who mixes $x$ and $y$ on the floor automatically exhibits Giffen demand, and the local Hicksian compensated substitution effect at the kink is zero ($\partial h_x / \partial p = 0$; see Hamilton, 2025; [src/model_threshold.py](src/model_threshold.py)).

However, real consumers do not allocate $100\%$ of their wealth to a single two-good envelope; they also purchase outside discretionary consumption $z$ at normalized price $1$, so that $px + Py + z = M$. When we embed the floor-and-amenity choice inside a three-good model with smooth utility $U = V(y) + W(z)$ along the completion frontier $x + y = F$ ([COMMUTE_OFFLINE_FRAMEWORK.md](COMMUTE_OFFLINE_FRAMEWORK.md#L121-L137)), two crucial properties change:
1. **The compensated substitution effect is strictly negative ($\partial h_x / \partial p < 0$).** Even when total trips or tasks $x + y = F$ are held fixed, a rise in $p$ narrows the price wedge $d \equiv P - p$, encouraging the consumer to trade outside consumption $z$ for more of the superior mode $y$ (and thus less $x$).
2. **Mixing no longer guarantees Giffenness.** Implicit differentiation of the interior first-order condition $V'(y) = (P - p) W'(z)$ yields:

$$\frac{\partial x}{\partial p} = \frac{W'(z) + d \cdot x \cdot W''(z)}{V''(y) + d^2 W''(z)}$$

Because the denominator is negative by strict concavity, $\partial x / \partial p > 0$ holds if and only if:

$$d \cdot x \cdot \left( -\frac{W''(z)}{W'(z)} \right) > 1$$

Letting $r(z) \equiv -z W''(z) / W'(z)$ denote the coefficient of relative risk aversion (or elasticity of marginal utility) of outside consumption $z$, the universal three-good Giffen condition is:

$$r(z) \cdot (P - p) \cdot x > z$$

Under logarithmic utility $W(z) = \ln z$ ($r = 1$), this simplifies to a transparent economic rule:

$$\underbrace{(P - p) x}_{\text{Cost to upgrade all remaining } x \text{ to } y} > \underbrace{z}_{\text{Remaining discretionary consumption}}$$

If $W(z)$ is linear ($W'' = 0 \implies r = 0$), $\partial x / \partial p$ is strictly **negative**: the consumer absorbs a rise in $p$ entirely by reducing outside spending $z$ while substituting toward $y$. **Giffen demand in the presence of other goods requires that the marginal utility of outside consumption rises sharply as residual resources $z$ shrink.** Consequently, the mixed-mode band splits into two distinct subregions: a **Giffen mixer band** at lower discretionary buffers where $(P-p)x > z$, and a **Normal mixer band** at slightly higher buffers where the consumer mixes $x$ and $y$ but exhibits ordinary downward-sloping demand ($\partial x / \partial p < 0$).

### Realization 4: Indivisible Upgrades Create Discrete "Adoption-Cliff" Giffen Reversals
Classical demand theory—and the commuting and AI models above—assumes that both the cheap fallback $x$ and the superior upgrade $y$ are continuously divisible. Yet in many modern markets, the superior substitute comes in **indivisible blocks** (a 14-day continuous glucose monitor sensor, a monthly transit pass, an annual software license, a minimum-hour human service retainer), while the fallback is bought in divisible marginal units (individual test strips, single bus tickets, pay-as-you-go API calls).

Drawing on the theoretical foundation of Garratt (1997) and our derivation in [NEW_CANDIDATE_MONITORING.md](NEW_CANDIDATE_MONITORING.md), indivisibility fundamentally alters the geometry of Giffen behavior:
- Within any fixed integer number of upgrade blocks $n \in \{0, 1, 2, \dots\}$, once the functional target $F$ is met ($x_n = F - s \cdot n$), marginal own-price demand is flat ($\partial x_n / \partial p = 0$).
- However, a rise in the unit price $p$ of the divisible fallback $x$ drains residual consumption $z_1 = M - C - p(F - s)$ in the upgraded state ($n=1$) and $z_0 = M - pF$ in the fallback-only state ($n=0$).
- Because $z_1 < z_0$ whenever the upgrade is net-costly ($C > p \cdot s$), and because concave utility $W(z) = \ln z$ penalizes equal absolute dollar losses much more severely when residual cash $z$ is already small, raising $p$ **reduces the relative utility of holding the indivisible upgrade** whenever $M < F \cdot C / s$:

$$\frac{\partial (U_1 - U_0)}{\partial p} = \frac{s M - F C}{(M - pF)(M - C - p(F - s))} < 0 \quad \iff \quad M < \frac{F C}{s}$$

When $p$ crosses the critical threshold where $U_1(p) = U_0(p)$, the consumer abandons the entire indivisible upgrade ($n: 1 \to 0$) and replaces its displaced capacity with a **large discontinuous upward jump** in fallback purchases ($\Delta x = +s$). Across a population with heterogeneous upgrade valuations $v$, these individual step-function jumps aggregate into a smooth upward-sloping market demand segment.

### Realization 5: Locality, Non-Monotonicity, and Wealth Independence
Every generator in our framework proves that Giffen behavior is **strictly local** in both budget space $M$ and price space $p$:
- **Below the lower boundary ($M \le M_{\min}$):** The consumer can no longer afford to clear the floor $F$ even using $100\%$ of the cheap instrument $x$ (or optimally chooses to drop below $F$). They sit at a budget corner $x = M/p$ (or $M/p - 1/A$), where demand slopes strictly downward ($\partial x / \partial p = -M/p^2 < 0$).
- **Inside the Giffen band ($M_{\min} < M < M_{\text{Giffen}}$):** The consumer clears $F$ via a mixture of $x$ and $y$, and own-price demand slopes upward ($\partial x / \partial p > 0$).
- **Above the Giffen band ($M \ge M_{\text{Giffen}}$):** The consumer either mixes with normal downward-sloping demand (in the three-good model) or purchases $100\%$ of the superior good ($x = 0$).

This bounded interval—the formal realization of "constrained, but not too constrained"—explains two persistent empirical puzzles:
1. **Why aggregate regressions fail:** A market-wide regression pools below-floor consumers ($\partial x/\partial p < 0$), Giffen-band mixers ($\partial x/\partial p > 0$), normal mixers ($\partial x/\partial p < 0$), and unrationed consumers. Because the extensive margin and unconstrained buyers dominate total volume, aggregate elasticities are reliably negative even when a sharp Giffen subregion exists ([UNDER_RESEARCHED_CANDIDATE.md](UNDER_RESEARCHED_CANDIDATE.md#L103-L133)).
2. **Why poverty is not required (Wealth Independence):** As proven theoretically by Doi, Iwasa, and Shimomura (2009) and supported historically by Read's (2013, 2017) finding on middle-class Cork bacon-pig buyers trading down from beef ([MASTER_STUDY_V2.md](MASTER_STUDY_V2.md#L156-L194)), the parameters $(M, p, P, F)$ need not represent biological subsistence. Any ring-fenced corporate procurement budget, departmental travel envelope, or middle-class household obligation where $M$ lies inside $(pF/a, PF/b)$ obeys the exact same mathematics.

### Realization 6: The Boundary Between Preference-Driven Giffen Goods and Mechanical Gross-Ups
One of the most important theoretical corrections developed during this project ([MASTER_STUDY_V2.md](MASTER_STUDY_V2.md#L18-L41)) is the strict separation between **own-price Giffen demand** (Class A) and **fixed-target mechanical gross-ups** (Class B).

Suppose an agent must deliver a fixed *net* quantity $D$ (e.g., $D$ dollars of net liquidity to pay rent, $D$ remittances received by family abroad, or $N$ kilograms of unspoiled retail produce), and faces a proportional deduction or loss rate $k \in [0, 1)$ per unit transacted. To net $D$, the gross quantity transacted must be:

$$Q(k) = \frac{D}{1 - k} \implies \frac{\partial Q}{\partial k} = \frac{D}{(1 - k)^2} > 0, \quad \varepsilon_{Q, k} = \frac{k}{1 - k} > 0$$

Although gross volume $Q$ rises monotonically with the fee/loss rate $k$ without any preference assumptions ([UNDER_RESEARCHED_CANDIDATE.md](UNDER_RESEARCHED_CANDIDATE.md)), **this is not a ceteris-paribus own-price Giffen good**. In the requirement-and-amenity model $U = \min(ax + by, F) + \gamma y$, a unit of $x$ has a money price $p$ and a physical delivery coefficient $a$. If only the cheap instrument is used ($b = 0$), demand on the floor is $x = F/a$, which is **completely invariant to the money price $p$** ($\partial x / \partial p = 0$). The upward slope in $Q = D/(1-k)$ comes from reducing the *delivery coefficient* $a \equiv 1 - k$ ($\partial x / \partial a = -F/a^2 < 0$), which alters the unit characteristics of the instrument. We classify net-delivery wedges as **Class B Mechanical Gross-Ups**: vital economic mechanisms that explain debt spirals, collateral haircuts, and spoilage inflation, but distinct from preference-driven Giffen demand.

### Realization 7: The Substitution Trap and Temporal Adaptation
Finally, first-principles screening requires two operational guardrails ([GIFFEN_CANDIDATE_ATLAS.md](GIFFEN_CANDIDATE_ATLAS.md)):
- **The Substitution Trap:** When the price of the *expensive* good $P$ rises (e.g., human freelancers get more expensive, tanker water prices spike, or Uber surge pricing increases) and consumers buy more of the cheap good $x$ (AI tools, standpipe water, buses), that is **ordinary positive cross-price substitution** ($\partial x / \partial P > 0$). It says nothing about whether $\partial x / \partial p > 0$.
- **The Short-Run Adaptation Hypothesis:** Functional floors $F$ and ring-fenced budgets $M$ are rigid over short horizons (days, weeks, or a current billing cycle) but adapt over longer horizons (workers move closer to work, firms re-architect software pipelines, households renegotiate obligations). Therefore, Giffen elasticities are structurally **short-run phenomena** that attenuate or invert in annual panel data.

---

## 3. The Master Diagnostic Taxonomy and Screening Protocol

Before constructing a mathematical model for any proposed candidate, our framework subjects it to a four-class diagnostic filter ([MASTER_STUDY_V2.md](MASTER_STUDY_V2.md#L118-L152), updated with the endogenous-constraint synthesis from [COMMUTE_OFFLINE_FRAMEWORK.md](COMMUTE_OFFLINE_FRAMEWORK.md)):

| Class | Category Name | Defining Comparative Static | Status in Theory | Examples from Project |
| :--- | :--- | :--- | :--- | :--- |
| **Class A** | **True Giffen Demand** | **Own price $p \uparrow \implies x \uparrow$**, holding delivery coefficients $(a,b)$, quality, rival prices $P$, and nominal resources $M$ strictly constant. | **Genuine Giffen Good / Behavior** (Generators I, II, III) | Basic AI inference; AI vs. human tutoring; commuter bus trips; blood-glucose test strips; biomass fuel-stack rungs; cheap nutrient sources. |
| **Class B** | **Fixed-Target Gross-Up** | **Delivery coefficient $a = (1-k) \downarrow \implies \text{Gross } Q = D/(1-k) \uparrow$** to clear a net target $D$. | **Mechanical Gross-Up** *(Not ceteris-paribus Giffen)* | Short-term credit principal under deducted fee ([UNDER_RESEARCHED_CANDIDATE.md](UNDER_RESEARCHED_CANDIDATE.md)); cross-border remittance gross-up; cold-chain spoilage replacement; collateral haircuts. |
| **Class C** | **Supply / Production Analogs** | Target-income production inputs or fixed-liability asset sales ($p \downarrow \implies \text{Sales } Q \uparrow$). | **Constrained Supply / Input Analog** | Distress asset / crop fire sales (downward-sloping supply); target-income informal driver fuel; target-return saving. |
| **Class D** | **Quality, Queue, or Unit Artefacts** | Money price $p \uparrow$ while queue waiting time falls or package grammage shrinks. | **Measurement / Effective-Price Artefact** | Subsidized clinic/transit congestion offset (money price up, effective time+money price down); shrinkflation package counts. |

### The 6-Step Candidate Screening Protocol
To qualify as a **Class A Giffen candidate**, a proposed market must pass six sequential gates:
1. **Gate 1 (Own-Price Shock):** Does the shock raise the *own price* $p$ of the cheap fallback while holding the superior alternative's price $P$ fixed? *(Eliminates the Substitution Trap.)*
2. **Gate 2 (Fixed Unit Characteristics):** Are the physical/service delivery coefficient $a$, product quality, and package size held strictly constant across the price change? *(Separates Class A from Class B gross-ups and Class D shrinkflation/congestion.)*
3. **Gate 3 (Conserved Functional Floor $F$):** Does the buyer face a high-priority functional requirement $F$ (tasks, trips, checks, calories, thermal energy) where falling short carries a steep utility penalty $A$?
4. **Gate 4 (Active Discretionary Upgrade Buffer $y > 0$):** Is the buyer *already* fulfilling part of $F$ using a costlier, amenity-bearing substitute $y$ that can be sacrificed without violating safety, timetable, or technical feasibility?
5. **Gate 5 (Resource Band & Outside-Consumption Curvature):** Does the buyer's available budget $M$ lie inside the interior Giffen band where upgrading remaining $x$ costs more than the curvature-adjusted residual consumption buffer ($r \cdot d \cdot x > z$)?
6. **Gate 6 (Closed Escape Valves):** Is there no cheaper third instrument, free outside option (e.g., walking, skipping monitoring without penalty, unrationed prime credit), or automatic reimbursement that absorbs the shock?

---

## 4. Formal Mathematical Generators of Class A Giffen Demand

Every Class A Giffen good in our framework is generated by one of three rigorous utility-maximization structures. All three use **fixed, globally concave preferences** under a **single monetary budget constraint**, meaning none relies on ad hoc preference shifts or forced equality constraints.

### 4.1 Generator I: The Two-Good Linear Requirement-and-Amenity Model (Ring-Fenced Envelope)
This generator models an organization or household allocating a dedicated nominal budget $M$ between two instruments: a basic instrument $x$ (price $p$, functional delivery $a > 0$ per unit) and a premium instrument $y$ (price $P$, functional delivery $b > 0$ per unit, plus marginal amenity value $\gamma > 0$).

$$\max_{x \ge 0, y \ge 0} U(x, y) = \min(a x + b y, F) + \gamma y \quad \text{s.t.} \quad p x + P y \le M$$

#### Theorem 1 (Generator I Global Optimum & Giffen Region)
Assume $x$ is the more cost-effective instrument for delivering the core function ($\Delta \equiv P a - p b > 0$, i.e., $p/a < P/b$) and that reaching the functional floor $F$ takes priority over upgrading below the floor ($0 < \gamma < \Delta / p$). Then the unique global optimum splits into three regimes across $M$:

1. **Below-Target Regime ($M \le \frac{p F}{a}$):** The buyer cannot afford to reach $F$ even using only $x$.
   $$x^*(p, M) = \frac{M}{p}, \quad y^*(p, M) = 0, \quad \frac{\partial x^*}{\partial p} = -\frac{M}{p^2} < 0 \quad (\text{Normal corner})$$

2. **Interior Giffen Mixture ($\frac{p F}{a} < M < \frac{P F}{b}$):** Both the functional floor $ax + by = F$ and the budget constraint $px + Py = M$ bind endogenously. Solving the $2 \times 2$ linear system yields:
   $$x^*(p, M) = \frac{P F - b M}{P a - p b}, \quad y^*(p, M) = \frac{a M - p F}{P a - p b}$$
   Inside this open interval, basic demand is strictly inferior and strictly **Giffen**:
   $$\frac{\partial x^*}{\partial M} = -\frac{b}{\Delta} < 0, \quad \frac{\partial x^*}{\partial p} = \frac{b(P F - b M)}{\Delta^2} = \frac{b x^*}{\Delta} > 0$$
   The local Marshallian own-price elasticity, budget elasticity, budget share, and Hicksian compensated elasticity are:
   $$\varepsilon_{x, p} = \frac{p b}{P a - p b} > 0, \quad \eta_{x, M} = -\frac{b M}{P F - b M} < 0, \quad s_x = \frac{p(P F - b M)}{M \Delta}, \quad \varepsilon_{x, p}^h = 0$$
   Checking the Slutsky identity confirms exact consistency:
   $$\varepsilon_{x, p} = \varepsilon_{x, p}^h - s_x \eta_{x, M} = 0 - \left(\frac{p(PF - bM)}{M\Delta}\right)\left(-\frac{bM}{PF - bM}\right) = \frac{pb}{\Delta} > 0$$

3. **All-Premium Regime ($M \ge \frac{P F}{b}$):** The buyer clears $F$ entirely with the superior instrument and spends any surplus on $y$:
   $$x^*(p, M) = 0, \quad y^*(p, M) = \frac{M}{P}$$

*Key Structural Insight:* Notice that $\varepsilon_{x,p} = \frac{pb}{Pa - pb}$ depends *only* on relative prices and delivery coefficients, and increases as $a$ falls. A less efficient cheap instrument (smaller $a$) requires a larger volume adjustment to replace each sacrificed unit of $y$, amplifying the Giffen elasticity ([MASTER_STUDY_V2.md](MASTER_STUDY_V2.md#L96-L108)).

---

### 4.2 Generator II: The Three-Good Smooth-Outside-Consumption Model (Endogenous Floor + General Curvature)
Generator I applies when a buyer optimizes within a strictly ring-fenced two-good budget $M$. When the buyer can freely reallocate funds between the functional domain $(x, y)$ and general outside consumption $z > 0$ (at normalized price $1$), we use Generator II ([COMMUTE_OFFLINE_FRAMEWORK.md](COMMUTE_OFFLINE_FRAMEWORK.md), [src/commute.py](src/commute.py)). Setting unit delivery $a = b = 1$ with $0 < p < P$ and $d \equiv P - p$:

$$\max_{x \ge 0, y \ge 0, z > 0} U(x, y, z) = A \min(x + y, F) + \gamma \min(y, F) + \ln(z) \quad \text{s.t.} \quad p x + P y + z \le M$$

#### Theorem 2 (Generator II Global Optimum, Non-Zero Substitution, and Narrowed Giffen Band)
Assume $A d > \gamma p$ (so $x$ is preferred to $y$ for reaching the core floor $F$) and $\gamma F > 1$.
1. **Endogenous Floor Completion:** Any bundle with $x + y > F$ is strictly dominated. When $M > p F + \frac{1}{A}$ and $A d > \gamma p$, the consumer optimally completes the full functional target $x + y = F$.
2. **Interior Mixed-Mode Solution:** On the completion frontier $x + y = F$, substituting $x = F - y$ and $z = M - pF - d y$ into $U = AF + \gamma y + \ln(M - pF - dy)$ gives the strict concave first-order condition $\gamma = \frac{d}{z}$, i.e., $z^* = \frac{P - p}{\gamma}$. The interior mixed regime holds for:
   $$p F + \frac{P - p}{\gamma} < M < P F + \frac{P - p}{\gamma}$$
   with optimal demands:
   $$x^*(p, M) = \frac{P F - M}{P - p} + \frac{1}{\gamma}, \quad y^*(p, M) = \frac{M - p F}{P - p} - \frac{1}{\gamma}, \quad z^*(p, M) = \frac{P - p}{\gamma}$$
3. **Splitting of the Mixed Band into Giffen and Normal Subregions:** Differentiating $x^*(p, M)$ with respect to $M$ and $p$ inside the mixed regime yields:
   $$\frac{\partial x^*}{\partial M} = -\frac{1}{P - p} < 0, \quad \frac{\partial x^*}{\partial p} = \frac{P F - M}{(P - p)^2} = \frac{x^* - 1/\gamma}{P - p}$$
   Therefore, **mixing alone does not imply Giffen demand**:
   - **Giffen Mixer Subregion ($p F + \frac{P - p}{\gamma} < M < P F$):** Here $x^* > 1/\gamma$ (equivalently, $(P - p)x^* > z^*$), so $\frac{\partial x^*}{\partial p} > 0$.
   - **Normal Mixer Subregion ($P F < M < P F + \frac{P - p}{\gamma}$):** Here $0 < x^* < 1/\gamma$ (equivalently, $(P - p)x^* < z^*$), so the consumer actively mixes $x$ and $y$, yet $\frac{\partial x^*}{\partial p} < 0$!
4. **Negative Hicksian Substitution:** Unlike Generator I, the local Hicksian compensated derivative inside the mixed regime is strictly negative:
   $$\frac{\partial h_x}{\partial p} = -\frac{1}{\gamma(P - p)} < 0, \quad \frac{\partial x^*}{\partial p} = \underbrace{-\frac{1}{\gamma(P - p)}}_{\text{Substitution } (<0)} - \underbrace{x^* \left(-\frac{1}{P - p}\right)}_{\text{Income Effect } (<0)} = \frac{x^* - 1/\gamma}{P - p}$$
5. **Exact Finite-Shock Formula:** For a discrete own-price increase $\delta = p_{\text{new}} - p > 0$ that keeps the consumer inside the mixed regime, the exact percentage change in $x$ is:
   $$\frac{x_{\text{new}} - x}{x} = \left(1 - \frac{1}{\gamma x}\right) \frac{\delta}{P - p - \delta}$$

---

### 4.3 Generator III: The Indivisible-Upgrade Adoption-Cliff Model
Generator III models a consumer who faces a continuous functional target $F$ (e.g., required monitoring checks or travel units), a continuously divisible cheap fallback $x \ge 0$ at unit price $p$, and a **discrete, lumpy upgrade** $n \in \{0, 1, 2, \dots, N_{\max}\}$ at block price $C$, where each upgrade block displaces $s$ units of $x$ and yields a discrete convenience/clinical/quality amenity $v > 0$ ([NEW_CANDIDATE_MONITORING.md](NEW_CANDIDATE_MONITORING.md), [src/test_monitoring.py](src/test_monitoring.py)):

$$\max_{x \ge 0, \, n \in \{0,1,2,\dots\}, \, z > 0} U(x, n, z) = A \min(x + s n, F) + v n + \ln(z) \quad \text{s.t.} \quad p x + C n + z \le M$$

#### Theorem 3 (Generator III Discrete Adoption-Cliff Reversal)
For each affordable integer choice $n$ ($C n < M$), the consumer chooses the globally optimal divisible fallback quantity:
$$x_n^*(p, M) = \min\left(\max(F - s n, 0), \, \max\left(\frac{M - C n}{p} - \frac{1}{A}, 0\right)\right), \quad z_n^*(p, M) = M - C n - p x_n^*(p, M)$$
and selects $n^*(p, M) = \arg\max_n U(x_n^*, n, z_n^*)$.

Suppose that for $n \in \{0, 1\}$, full target completion is optimal ($x_0^* = F$ and $x_1^* = F - s > 0$), leaving residual outside consumption $z_0(p) = M - p F$ and $z_1(p) = M - C - p(F - s)$. The relative utility advantage of adopting one lumpy upgrade block over zero is:
$$\Delta U_{1, 0}(p) \equiv U_1(p) - U_0(p) = v + \ln\left(\frac{M - C - p(F - s)}{M - p F}\right)$$
Differentiating $\Delta U_{1,0}(p)$ with respect to the fallback price $p$ yields:
$$\frac{\partial \Delta U_{1, 0}(p)}{\partial p} = \frac{s M - F C}{(M - p F)(M - C - p(F - s))}$$
Therefore:
1. **Necessary Resource Ceiling:** A rise in the fallback price $p$ erodes the net utility advantage of the lumpy upgrade ($\partial \Delta U_{1,0} / \partial p < 0$) if and only if:
   $$M < \frac{F \cdot C}{s}$$
2. **Exact Adoption-Cliff Price $p^*$:** When $M < FC/s$, $\Delta U_{1,0}(p)$ strictly decreases in $p$ and crosses zero at the unique threshold price:
   $$p^* = \frac{M(e^v - 1) - C e^v}{F(e^v - 1) - s e^v}$$
3. **Discrete Giffen Jump:** For any price increase from $p_{\text{low}} < p^*$ to $p_{\text{high}} > p^*$ (while target completion remains optimal at $n=0$), the global optimum switches from $(n^*=1, x^* = F - s)$ to $(n^*=0, x^* = F)$, generating a **discrete upward jump in fallback demand**:
   $$\Delta x^* = x^*(p_{\text{high}}) - x^*(p_{\text{low}}) = +s > 0$$

---

## 5. Worked Theoretical Examples Across Candidate Goods

We now apply Generators I, II, and III to five concrete Class A candidates developed across this project, followed by the Class B nominal-floor credit contrast. Every numerical table below is exact and verified by automated unit tests (`src/test_analysis.py`, `src/test_commute.py`, `src/test_monitoring.py`, `src/test_floor_credit.py`).

---

### 5.1 Worked Example 1: Basic vs. Premium AI Model Inference (Generator I)

#### Why Basic AI Inference Is a Prime Candidate in the Framework
Organizations deploying Large Language Models (LLMs) in production pipelines (customer triage, document extraction, code linting, automated grading) typically operate under a **ring-fenced monthly API procurement budget $M$** set by finance or engineering leadership ([REPORT.md](REPORT.md)). They face a conserved daily or monthly **task throughput target $F = K$** (e.g., $100{,}000$ customer tickets or document workflows that *must* be processed to prevent pipeline failure). 

To process these tasks, the engineering team routes requests across two model tiers:
- **Basic AI ($x$):** A fast, low-cost model (e.g., a "Flash" or "Mini" tier) at price $p$ per task-equivalent unit.
- **Premium AI ($y$):** A frontier reasoning model (e.g., a "Pro" or "Opus" tier) at price $P > p$ per task-equivalent unit, which clears the same workflow slot while providing an incremental quality/nuance margin $c > 0$.

When the basic model's own price $p$ rises (for instance, when a provider reduces promotional subsidies or raises per-token rates on its lightweight tier), the organization's existing routing mix exceeds its fixed procurement budget $M$. Because the organization cannot leave core production tickets unprocessed ($x + y = K$), its automated budget-aware router must **downgrade tasks from the premium model $y$ to the basic model $x$**. Consequently, the organization buys *more* basic AI inference despite its higher price.

#### Mathematical Specification & Worked Calculation
From [src/model_threshold.py](src/model_threshold.py), set $a = b = 1$, throughput target $K = 100$ task-equivalent units, nominal procurement budget $M = 200$, premium model price $P = 5.00$, and quality preference parameter $c = 0.05$:

$$U(x, y) = \min(x + y, 100) + 0.05 y \quad \text{s.t.} \quad p x + 5 y \le 200$$

Since $0 < c = 0.05 < (5 - p)/p$ holds for all $p < 4.76$, Theorem 1 applies. The Giffen budget interval at baseline $p = 1.00$ is $pK < M < PK \implies 100 < 200 < 500$. Inside the interior mixture ($p < 2.00$), closed-form demands are:

$$x^*(p) = \frac{500 - 200}{5 - p} = \frac{300}{5 - p}, \quad y^*(p) = \frac{200 - 100 p}{5 - p}$$

| Basic AI Price ($p$) | Premium AI Price ($P$) | Budget ($M$) | Basic AI Units ($x^*$) | Premium AI Units ($y^*$) | Total Tasks ($x^*+y^*$) | Basic Budget Share ($s_x$) | Local Elasticity ($\varepsilon_{x,p}$) | Regime |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **$1.00** | $5.00 | $200 | **75.000** | 25.000 | 100.0 | 37.50% | **+0.250** | Giffen Mixture |
| **$1.10** | $5.00 | $200 | **76.923** | 23.077 | 100.0 | 42.31% | **+0.282** | Giffen Mixture |
| **$1.25** | $5.00 | $200 | **80.000** | 20.000 | 100.0 | 50.00% | **+0.333** | Giffen Mixture |
| **$1.50** | $5.00 | $200 | **85.714** | 14.286 | 100.0 | 64.29% | **+0.429** | Giffen Mixture |
| **$2.00** | $5.00 | $200 | **100.000** | 0.000 | 100.0 | 100.00% | *Corner kink* | All-Basic Boundary |
| **$2.50** | $5.00 | $200 | **80.000** | 0.000 | 80.0 | 100.00% | **−1.000** | Below-Target Normal |

**Verification of the Mechanism:**
- When $p$ rises by **+25%** (from $\$1.00$ to $\$1.25$), optimal basic AI quantity rises by **+6.67%** (from $75$ to $80$ units), funded by cutting premium AI execution from $25$ to $20$ units.
- At $p = 1.00$, the local budget elasticity is $\eta_{x,M} = -200 / (4 \times 75) = -2/3$, the budget share is $s_x = 75/200 = 0.375$, and the Hicksian compensated elasticity is $\varepsilon_{x,p}^h = 0$. The Slutsky equation holds exactly: $\varepsilon_{x,p} = 0 - 0.375 \times (-2/3) = +0.25$.
- Once $p$ reaches $\$2.00$, all premium AI buffer has been exhausted ($y^* = 0, x^* = 100$). Any further increase in $p$ (e.g., to $\$2.50$) forces the organization off the throughput floor into the below-target regime ($x^* = 200/p = 80$), where demand immediately reverts to a normal downward slope ($\varepsilon_{x,p} = -1$).

---

### 5.2 Worked Example 2: Metered AI Tutoring vs. Human Tutoring (Generator I)

#### Why Instructional Practice Sessions Fit the Framework
Families and adult learners preparing for standardized examinations (such as language proficiency, coding bootcamps, or university entrance exams) frequently maintain a fixed monthly educational budget $M$ and aim for a structured **practice-session target $K$** (e.g., $50$ practice sessions per month to complete a syllabus on schedule; see [CANDIDATE_EVIDENCE.md](CANDIDATE_EVIDENCE.md#L76-L128)). 

When both **metered AI tutoring sessions ($x$)** at unit price $p$ and **live 1-on-1 human tutoring sessions ($y$)** at unit price $P$ contribute to core syllabus completion, human sessions provide an additional pedagogical personalization amenity $c > 0$. If the per-session price $p$ of AI practice increases while the family's tutoring budget $M$ and human tutor rates $P$ remain constant, the family cannot afford its previous number of expensive human sessions without falling behind the $50$-session practice target. It therefore drops human tutoring hours and substitutes additional AI practice sessions.

#### Mathematical Specification & Worked Calculation
From [src/model_threshold.py](src/model_threshold.py) and [CANDIDATE_EVIDENCE.md](CANDIDATE_EVIDENCE.md), set practice target $K = 50$ sessions, monthly budget $M = \$100$, human session price $P = \$6.00$, and personalization preference $c = 0.05$:

$$U(x, y) = \min(x + y, 50) + 0.05 y \quad \text{s.t.} \quad p x + 6 y \le 100$$

For $1.00 \le p \le 2.00$, the unique global utility maximum lies on the $50$-session frontier:

$$x^*(p) = \frac{6 \times 50 - 100}{6 - p} = \frac{200}{6 - p}, \quad y^*(p) = \frac{100 - 50 p}{6 - p}$$

| AI Session Price ($p$) | Human Session Price ($P$) | Budget ($M$) | AI Sessions ($x^*$) | Human Sessions ($y^*$) | AI Spending ($p x^*$) | Human Spending ($P y^*$) | Total Sessions | Regime |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **$1.00** | $6.00 | $100 | **40.000** | 10.000 | $40.00 | $60.00 | 50.0 | Giffen Mixture |
| **$1.25** | $6.00 | $100 | **42.105** | 7.895 | $52.63 | $47.37 | 50.0 | Giffen Mixture |
| **$1.50** | $6.00 | $100 | **44.444** | 5.556 | $66.67 | $33.33 | 50.0 | Giffen Mixture |
| **$1.75** | $6.00 | $100 | **47.059** | 2.941 | $82.35 | $17.65 | 50.0 | Giffen Mixture |
| **$2.00** | $6.00 | $100 | **50.000** | 0.000 | $100.00 | $0.00 | 50.0 | All-AI Boundary |
| **$2.50** | $6.00 | $100 | **40.000** | 0.000 | $100.00 | $0.00 | 40.0 | Below-Target Normal |

**Verification of the Mechanism:**
- Doubling the AI session price from $\$1.00$ to $\$2.00$ (+100%) causes optimal AI tutoring sessions to rise from **$40$ to $50$ sessions (+25.0%)**, while human tutoring sessions fall from $10$ to $0$.
- In [src/test_analysis.py](src/test_analysis.py#L56-L69), this exact closed-form trajectory is verified against an exhaustive 1,667-point grid search over all budget-feasible allocations, confirming that $(40, 10)$ at $p=1$ and $(50, 0)$ at $p=2$ are strict global maxima of the same unchanging concave utility function.

---

### 5.3 Worked Example 3: The Household Energy Stack—"The Giffen Rung" (Generator I with Asymmetric Delivery Efficiency $a < b$)

#### Why Inside-Stack Traditional Fuels Fit the Framework
A major insight of our candidate atlas ([GIFFEN_CANDIDATE_ATLAS.md](GIFFEN_CANDIDATE_ATLAS.md#L166-L189), [MASTER_STUDY_V2.md](MASTER_STUDY_V2.md#L219-L225)) is why energy economics has largely missed Giffen behavior. Most development studies examine the transition from "traditional biomass" to "modern clean fuel" (LPG or grid electricity). However, for low-income households, modern LPG sits behind an **indivisible lump-sum barrier** (a cylinder deposit and stove purchase) and is outside the active short-run choice set.

Instead, the household operates *inside* a multi-rung traditional fuel stack to meet its daily **thermal cooking/heating requirement $F$** (measured in delivered megajoules or cooked meals):
- **Lower Rung ($x$):** Gathered/marketed crop residue or low-grade firewood at unit price $p$, which burns with lower thermal efficiency ($a < 1$ delivered units per kilogram purchased) and produces heavy indoor smoke.
- **Upper Accessible Rung ($y$):** Charcoal or kerosene at unit price $P > p$, which burns cleaner (amenity $\gamma > 0$ from reduced indoor smoke and faster cooking) and delivers $b = 1$ thermal units per kilogram.

Because the lower rung has a lower delivery coefficient ($a = 0.8 < b = 1$), Theorem 1 predicts that **physical inefficiency amplifies the Giffen elasticity**: every unit of charcoal $y$ sacrificed when firewood price $p$ rises must be replaced by $b/a = 1.25$ units of firewood $x$ to keep delivered cooking energy constant at $F$.

#### Mathematical Specification & Worked Calculation
From [MASTER_STUDY_V2.md](MASTER_STUDY_V2.md#L103-L108), let thermal requirement $F = 100$ delivered energy units, low-grade firewood efficiency $a = 0.8$, charcoal efficiency $b = 1.0$, charcoal price $P = 5.00$, household fuel budget $M = 200$, and clean-burning amenity $\gamma = 0.2 < \Delta/p$:

$$U(x, y) = \min(0.8 x + 1.0 y, 100) + 0.2 y \quad \text{s.t.} \quad p x + 5 y \le 200$$

Here the efficiency-adjusted price determinant is $\Delta = P a - p b = 5(0.8) - 1.0 p = 4 - p > 0$ (for $p < 4.00$). The Giffen budget region at $p = 1.00$ is $(F p / a, F P / b) = (125, 500)$. Since $M = 200 \in (125, 500)$, the optimal fuel stack is:

$$x^*(p) = \frac{500 - 200}{4 - p} = \frac{300}{4 - p}, \quad y^*(p) = \frac{0.8(200) - 100 p}{4 - p} = \frac{160 - 100 p}{4 - p}$$

| Firewood Price ($p$) | Charcoal Price ($P$) | Fuel Budget ($M$) | Firewood Purchased ($x^*$) | Charcoal Purchased ($y^*$) | Delivered Energy ($0.8x^*+y^*$) | Own-Price Elasticity ($\varepsilon_{x,p} = \frac{p}{4-p}$) | Comparison Unit-Efficiency Elasticity ($a=1$) |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| **$1.00** | $5.00 | $200 | **100.000 kg** | 20.000 kg | 100.0 units | **+0.333** | +0.250 |
| **$1.25** | $5.00 | $200 | **109.091 kg** | 12.727 kg | 100.0 units | **+0.455** | +0.333 |
| **$1.50** | $5.00 | $200 | **120.000 kg** | 4.000 kg | 100.0 units | **+0.600** | +0.429 |
| **$1.60** | $5.00 | $200 | **125.000 kg** | 0.000 kg | 100.0 units | *Stack boundary* | +0.471 |

**Verification of the Mechanism:**
- A **+25%** increase in the price of low-grade firewood ($p: 1.00 \to 1.25$) forces the household to cut charcoal purchases from $20\text{ kg}$ to $12.73\text{ kg}$ and **increase firewood purchases by +9.09%** (from $100\text{ kg}$ to $109.09\text{ kg}$), compared to $+6.67\%$ under unit efficiency ($a=1$).
- Notice clearly why this is a **Class A Giffen good** rather than a Class B gross-up: the thermal efficiency coefficient $a = 0.8$ remained *strictly constant* across the price shock.

---

### 5.4 Worked Example 4: Paid Urban Commuter Bus Journeys (Generator II: Three-Good Smooth Outside Consumption)

#### Why Fixed-Shift Corridor Mixers Fit the Framework
Consider a salaried, on-site worker who must complete $F = 40$ one-way commuting journeys per month (20 workdays $\times$ 2 trips/day) along a corridor too long to walk or cycle, with no car or employer reimbursement ([COMMUTE_OFFLINE_FRAMEWORK.md](COMMUTE_OFFLINE_FRAMEWORK.md), [GIFFEN_COMMUTE_REPORT.md](GIFFEN_COMMUTE_REPORT.md)). Two public transport modes operate on the same corridor:
- **Cheap Local Bus ($x$):** Fare $p$ per trip. Safely meets the work shift timetable on all days, but is slower and more crowded.
- **Discretionary Express Van / Minibus / Shared Ride ($y$):** Fare $P > p$ per trip. Provides a discretionary speed, seating, and comfort upgrade $\gamma > 0$.

Unlike Generator I, the worker does not have a rigid "commuting-only envelope" detached from the rest of life; they allocate resources $M$ (cash remaining after fixed rent and utilities) across bus trips $x$, express trips $y$, and **other discretionary consumption $z$** (food quality, personal goods) at price $1$.

#### Mathematical Specification & Worked Calculation
From [src/commute.py](src/commute.py) and [src/test_commute.py](src/test_commute.py), set monthly commute target $F = 40$ trips, express fare $P = \$2.00$, post-essential resources $M = \$65.00$, express comfort valuation $\gamma = 0.20$, and job-attendance valuation $A = 1.0$:

$$U(x, y, z) = 1.0 \min(x + y, 40) + 0.20 \min(y, 40) + \ln(z) \quad \text{s.t.} \quad p x + 2 y + z \le 65$$

Let us check Theorem 2 at baseline $p = \$1.00$ ($d = P - p = 1.00$):
- **Efficiency condition:** $A(P - p) = 1.0(1.0) = 1.0 > \gamma p = 0.20(1.0) = 0.20$. Thus bus is the cost-efficient instrument for attendance, and completing $x + y = 40$ is globally optimal.
- **Resource bands at $p = \$1.00$:**
  - Lower mixing threshold: $pF + \frac{P-p}{\gamma} = 40 + \frac{1}{0.2} = \$45.00$.
  - Upper Giffen threshold: $PF = 2 \times 40 = \$80.00$.
  - Upper mixing threshold: $PF + \frac{P-p}{\gamma} = 80 + 5 = \$85.00$.
- Since the worker's resources are $M = \$65.00 \in (45, 80)$, the worker sits squarely inside the **Giffen Mixer Subregion**. By contrast, an otherwise identical commuter with $M = \$82.00 \in (80, 85)$ also mixes bus and express trips ($x^* = 3, y^* = 37, z^* = 5$), but sits in the **Normal Mixer Subregion** where $\partial x^*/\partial p = (80 - 82)/1^2 = -2 < 0$!

Across bus fares $p \in [0.80, 1.60]$ at $M = \$65.00$, the globally optimal demands (verified against an unrestricted 2D grid in `src/test_commute.py`) are:

| Bus Fare ($p$) | Express Fare ($P$) | Resources ($M$) | Bus Trips ($x^*$) | Express Trips ($y^*$) | Total Trips ($x^*+y^*$) | Outside Consumption ($z^*$) | Upgrade Cost vs. Buffer ($(P-p)x^*$ vs. $z^*$) | Regime |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **$0.80** | $2.00 | $65.00 | **17.500** | 22.500 | 40.0 | $6.00 | $\$21.00 > \$6.00$ | Giffen Mixture |
| **$1.00** | $2.00 | $65.00 | **20.000** | 20.000 | 40.0 | $5.00 | $\$20.00 > \$5.00$ | Giffen Mixture (Baseline) |
| **$1.10** | $2.00 | $65.00 | **21.667** | 18.333 | 40.0 | $4.50 | $\$19.50 > \$4.50$ | Giffen Mixture |
| **$1.20** | $2.00 | $65.00 | **23.750** | 16.250 | 40.0 | $4.00 | $\$19.00 > \$4.00$ | Giffen Mixture (+20% Fare) |
| **$1.40** | $2.00 | $65.00 | **30.000** | 10.000 | 40.0 | $3.00 | $\$18.00 > \$3.00$ | Giffen Mixture |
| **$1.50** | $2.00 | $65.00 | **35.000** | 5.000 | 40.0 | $2.50 | $\$17.50 > \$2.50$ | Giffen Mixture |
| **$1.60** | $2.00 | $65.00 | **40.000** | 0.000 | 40.0 | $1.00 | *Corner ($y^*=0$)* | All-Bus Boundary |

**Verification of the Mechanism:**
- When the bus fare rises by **+20%** (from $\$1.00$ to $\$1.20$), the worker's optimal bus trips rise from **$20.00$ to $23.75$ (+18.75%)**, express trips fall from $20.00$ to $16.25$, and outside discretionary spending $z^*$ contracts from $\$5.00$ to $\$4.00$.
- **Exact Slutsky Decomposition at $p = \$1.00$:**
  - Uncompensated slope: $\frac{\partial x^*}{\partial p} = \frac{80 - 65}{(2 - 1)^2} = +15.0$.
  - Income derivative: $\frac{\partial x^*}{\partial M} = -\frac{1}{2 - 1} = -1.0$.
  - Hicksian compensated slope: $\frac{\partial h_x}{\partial p} = -\frac{1}{0.2 \times 1} = -5.0 < 0$.
  - Slutsky check: $\frac{\partial x^*}{\partial p} = \frac{\partial h_x}{\partial p} - x^* \frac{\partial x^*}{\partial M} = -5.0 - 20.0(-1.0) = +15.0$.
  Here we see Generator II's richest insight in action: the pure substitution effect of a bus-fare hike actually pushes the commuter *away* from the bus ($-5.0$), because the narrowing fare gap ($P - p$) makes express upgrades cheaper relative to outside consumption $z$. However, the negative income effect on $20$ baseline bus trips ($+20.0$) overwhelms the substitution effect by $4$-to-$1$, driving net bus ridership upward.

---

### 5.5 Worked Example 5: Finger-Prick Glucose Test Strips at the CGM Sensor Cliff (Generator III: Indivisible Upgrade)

#### Why Intermittent Self-Pay CGM Users Fit the Framework
Consider a cash-paying adult with diabetes in a middle-income setting or high-deductible health plan who requires $F = 120$ effective blood-glucose monitoring units per month (e.g., 4 checks per day $\times$ 30 days) and has $M = \$100$ in monthly resources after essential living expenses ([NEW_CANDIDATE_MONITORING.md](NEW_CANDIDATE_MONITORING.md), [src/test_monitoring.py](src/test_monitoring.py)). Clinically and practically, self-paying patients often alternate between two monitoring modalities (Ziegler et al., 2020; Ewen et al., 2025):
- **Divisible Fallback ($x$):** Finger-prick capillary blood-glucose test strips bought at unit price $p$.
- **Indivisible Upgrade ($n \in \{0, 1, 2\}$):** A 14-day Continuous Glucose Monitoring (CGM) sensor bought at a lumpy upfront price $C = \$60$ per sensor. Each sensor covers half the month—displacing $s = 60$ finger-prick strip units—and delivers a substantial convenience, pain-reduction, and trend-visibility amenity $v = 1.1$.

Because a 14-day CGM sensor is an **indivisible hardware unit**, the patient cannot buy "0.72 of a sensor" when strip prices rise. During a month where the patient buys $n = 1$ sensor ($C = \$60$), they still must purchase $x_1 = F - s = 60$ test strips to cover the remaining 15 days of the month. When the unit price $p$ of test strips rises, those 60 required strips drain the patient's small residual cash buffer $z_1 = M - C - 60p$. Once $z_1$ becomes too compressed, the marginal utility of general consumption $\ln(z_1)$ drops below the utility of abandoning the sensor altogether ($n = 0$), freeing the $\$60$ sensor outlay and doubling strip purchases to $x_0 = 120$. *(Note: This is strictly an economic model of a hypothetical self-pay budget cliff, not a clinical recommendation.)*

#### Mathematical Specification & Worked Calculation
From [NEW_CANDIDATE_MONITORING.md](NEW_CANDIDATE_MONITORING.md) and [src/test_monitoring.py](src/test_monitoring.py), set $F = 120$, $s = 60$, $C = \$60.00$, $M = \$100.00$, $A = 1.0$, and $v = 1.1$:

$$U(x, n, z) = 1.0 \min(x + 60 n, 120) + 1.1 n + \ln(z) \quad \text{s.t.} \quad p x + 60 n + z \le 100, \quad n \in \{0, 1, 2\}$$

Let us apply Theorem 3:
1. **Check the Resource Ceiling Condition:**
   $$M = 100 < \frac{F \cdot C}{s} = \frac{120 \times 60}{60} = 120$$
   Because $100 < 120$, a rise in the strip price $p$ strictly reduces the relative utility advantage $\Delta U_{1,0}(p)$ of buying a CGM sensor:
   $$\frac{\partial \Delta U_{1,0}(p)}{\partial p} = \frac{60(100) - 120(60)}{(100 - 120p)(40 - 60p)} = \frac{-1200}{(100 - 120p)(40 - 60p)} < 0$$
2. **Compute the Exact Adoption-Cliff Threshold Price $p^*$:**
   Setting $\Delta U_{1,0}(p^*) = 1.1 + \ln\left(\frac{40 - 60p^*}{100 - 120p^*}\right) = 0$ with $e^{1.1} \approx 3.004166$:
   $$p^* = \frac{100(e^{1.1} - 1) - 60 e^{1.1}}{120(e^{1.1} - 1) - 60 e^{1.1}} = \frac{200.4166 - 180.2500}{240.4999 - 180.2500} = \frac{20.1666}{60.2500} \approx \$0.3347$$

Evaluating all feasible sensor states ($n=0, 1, 2$) and optimizing $x_n$ across strip prices $p$ yields:

| Strip Price ($p$) | Sensor Price ($C$) | State $n=1$ Utility ($x_1=60, z_1=40-60p$) | State $n=0$ Utility ($x_0=120, z_0=100-120p$) | Relative Advantage $\Delta U_{1,0}(p)$ | Optimal Sensors ($n^*$) | Optimal Strips ($x^*$) | Residual Cash ($z^*$) | Regime |
| :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **$0.20** | $60.00 | $124.432$ ($z_1=\$28$) | $124.331$ ($z_0=\$76$) | **+0.101** | **1** | **60** | $28.00 | Sensor + 60 Strips |
| **$0.25** | $60.00 | $124.319$ ($z_1=\$25$) | $124.248$ ($z_0=\$70$) | **+0.070** | **1** | **60** | $25.00 | Sensor + 60 Strips (Baseline) |
| **$0.30** | $60.00 | $124.191$ ($z_1=\$22$) | $124.159$ ($z_0=\$64$) | **+0.032** | **1** | **60** | $22.00 | Sensor + 60 Strips |
| **$0.3347** | $60.00 | $124.093$ ($z_1=\$19.92$) | $124.093$ ($z_0=\$59.83$) | **0.000** | *Indifferent* | **60 $\to$ 120** | — | **Exact Adoption Cliff ($p^*$)** |
| **$0.35** | $60.00 | $124.045$ ($z_1=\$19$) | $124.060$ ($z_0=\$58$) | **−0.016** | **0** | **120** | $58.00 | **All-Strip Reversal (+100% Strips)** |
| **$0.40** | $60.00 | $123.871$ ($z_1=\$16$) | $123.951$ ($z_0=\$52$) | **−0.080** | **0** | **120** | $52.00 | All-Strip Regime |

**Verification of the Mechanism:**
- When the strip price increases by **+40%** from $p = \$0.25$ to $p = \$0.35$ (crossing the cliff $p^* \approx \$0.3347$), the patient abandons the $\$60$ sensor ($n^*: 1 \to 0$) and **doubles test-strip purchases from $60$ to $120$ units (+100%)**.
- Crucially, in [src/test_monitoring.py](src/test_monitoring.py), this optimization is checked against a 20,000-point grid that explicitly permits *under-monitoring* ($x + 60n < 120$, i.e., rationing checks). Because $A = 1.0$ makes maintaining the monitoring floor valuable relative to $\ln(z)$, the consumer strictly prefers abandoning the sensor and buying 120 strips over rationing checks.

---

### 5.6 Worked Boundary Contrast: Nominal-Floor Short-Term Credit ("The Giffen Liability" — Class B Gross-Up)

To make the boundary of our framework completely transparent, we conclude the worked examples with the **Class B Net-Delivery Wedge** analyzed in [UNDER_RESEARCHED_CANDIDATE.md](UNDER_RESEARCHED_CANDIDATE.md) and [src/floor_credit.py](src/floor_credit.py).

#### Structural Setup
A cash-constrained household faces a rigid nominal bill $B = \$100$ (e.g., rent or utility shut-off prevention) and holds $Y = \$60$ in cash, leaving a nominal liquidity shortfall $G = B - Y = \$40$. Cheaper prime credit or informal borrowing is **rationed by eligibility** at a hard cap of $L = \$10$. The residual net shortfall $D \equiv G - L = \$30$ must be raised from a high-cost short-term credit instrument (e.g., a payday advance or mobile-money overdraft) that deducts or finances a proportional fee $f \in [0, 1)$ per dollar of gross principal borrowed.

To receive $\$30$ net after the fee $f$ is deducted, the household must borrow gross principal $Q(f)$:

$$Q(f) = \frac{G - L}{1 - f} = \frac{30}{1 - f}, \quad \frac{\partial Q}{\partial f} = \frac{30}{(1 - f)^2} > 0, \quad \varepsilon_{Q, f} = \frac{f}{1 - f} > 0$$

| Deducted Fee per Dollar ($f$) | Net Shortfall ($G - L$) | Gross Principal Borrowed ($Q^*(f)$) | Change vs. $f=0.15$ Baseline | Elasticity ($\varepsilon_{Q,f} = \frac{f}{1-f}$) | Taxonomy Class |
| :---: | :---: | :---: | :---: | :---: | :--- |
| **0.10** ($10/$100) | $30.00 | **$33.333** | −5.56% | **+0.111** | Class B Gross-Up |
| **0.15** ($15/$100) | $30.00 | **$35.294** | 0.00% | **+0.176** | Class B Gross-Up |
| **0.20** ($20/$100) | $30.00 | **$37.500** | +6.25% | **+0.250** | Class B Gross-Up |
| **0.23** ($23/$100) | $30.00 | **$38.961** | +10.39% | **+0.299** | Class B Gross-Up |
| **0.30** ($30/$100) | $30.00 | **$42.857** | +21.43% | **+0.429** | Class B Gross-Up |

#### Why the Framework Separates Class B from Class A
As shown in the table, raising the fee from $f = 0.15$ to $f = 0.20$ increases gross principal borrowed by **+6.25%** (from $\$35.29$ to $\$37.50$). Why does our unified theory classify this as a **Class B Mechanical Gross-Up** rather than a Class A Giffen good?
1. **Net vs. Gross Quantity:** The household's *delivered net liquidity* ($30.00$) did not increase; each gross dollar borrowed simply delivered fewer net cents ($a = 1 - f$ fell from $0.85$ to $0.80$).
2. **No Substitution Sacrifice Required:** Unlike Examples 1–5—where the buyer actively sacrificed premium AI, human tutoring, charcoal, express transit, or a CGM sensor—here the cheaper source $L = \$10$ was *already* exhausted at its hard ration cap before the fee changed.
3. **Diagnostic Value:** Keeping Class B distinct prevents researchers from conflating mechanical fee/spoilage multipliers with preference-driven Slutsky reversals, while still capturing a crucial policy insight: **in rationed net-target markets (credit, remittances, cold-chain logistics), lowering frictions reduces measured gross volume while improving net welfare.**

---

## 6. Comparative Synthesis and Implications for Future Empirical Design

Table 1 summarizes the five Class A candidates and the Class B contrast across our unified theoretical architecture.

### Table 1: Comparative Architecture of the Worked Candidates

| Candidate Good ($x$) | Generator & Class | Conserved Floor ($F$) | Sacrificed Upgrade ($y$ or $n$) | Giffen Region Condition | Worked Shock & Quantity Response |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1. Basic AI Inference** ([REPORT.md](REPORT.md)) | **Generator I** (Class A, Divisible, 2-Good Envelope) | $K = 100$ production task-equivalents | Premium reasoning model inference ($y$) | $pK < M < PK$ ($100 < M < 500$) | $p: \$1.00 \to \$1.25$ (+25%) $\implies x^*: 75 \to 80$ (**+6.67%**) |
| **2. Metered AI Tutoring** ([CANDIDATE_EVIDENCE.md](CANDIDATE_EVIDENCE.md)) | **Generator I** (Class A, Divisible, 2-Good Envelope) | $K = 50$ syllabus practice sessions | Live 1-on-1 human tutoring ($y$) | $pK < M < PK$ ($50 < M < 300$) | $p: \$1.00 \to \$2.00$ (+100%) $\implies x^*: 40 \to 50$ (**+25.00%**) |
| **3. Biomass Fuel Rung** ([MASTER_STUDY_V2.md](MASTER_STUDY_V2.md)) | **Generator I** (Class A, Efficiency Wedge $a=0.8 < b=1$) | $F = 100$ delivered thermal units | Cleaner-burning charcoal/kerosene ($y$) | $\frac{pF}{a} < M < \frac{PF}{b}$ ($125 < M < 500$) | $p: \$1.00 \to \$1.25$ (+25%) $\implies x^*: 100 \to 109.09$ (**+9.09%**) |
| **4. Commuter Bus Trips** ([GIFFEN_COMMUTE_REPORT.md](GIFFEN_COMMUTE_REPORT.md)) | **Generator II** (Class A, 3-Good Smooth Outside $z$) | $F = 40$ monthly corridor work trips | Faster express van / shared taxi ($y$) | $pF + \frac{P-p}{\gamma} < M < PF$ ($45 < M < 80$) | $p: \$1.00 \to \$1.20$ (+20%) $\implies x^*: 20 \to 23.75$ (**+18.75%**) |
| **5. Glucose Test Strips** ([NEW_CANDIDATE_MONITORING.md](NEW_CANDIDATE_MONITORING.md)) | **Generator III** (Class A, Indivisible Upgrade Cliff) | $F = 120$ monthly glucose checks | Lumpy 14-day CGM sensor ($n \in \{0,1,2\}$) | $M < \frac{FC}{s}$ ($100 < 120$) and $p$ crosses $p^* \approx \$0.335$ | $p: \$0.25 \to \$0.35$ (+40%) $\implies x^*: 60 \to 120$ (**+100.00%**) |
| **6. Short-Term Credit Principal** ([UNDER_RESEARCHED_CANDIDATE.md](UNDER_RESEARCHED_CANDIDATE.md)) | **Net-Delivery Wedge** (Class B Gross-Up, Not Class A) | $D = G - L = \$30$ net cash obligation | Cheaper credit $L=\$10$ (already rationed) | $G > L$ and fee $f \in [0, 1)$ deducted from principal | $f: 0.15 \to 0.20$ (+33%) $\implies Q^*: \$35.29 \to \$37.50$ (**+6.25%**) |

---

### How This Theory Transforms Empirical Identification
While this paper is strictly theoretical and claims no empirical confirmation for these candidates, the mathematics directly explains why past empirical studies have failed to detect Giffen behavior—and dictates how future experiments must be designed:

1. **Pre-Stratify by Baseline Mixing and the Resource Band $(M_{\min}, M_{\max})$:**
   Because the sign of $\partial x / \partial p$ flips from negative (below the floor) to positive (inside the Giffen band) and back to negative or zero (in the normal mixer and all-premium bands), **unstratified market-level regressions are structurally misspecified**. An investigator must use pre-treatment baseline data to isolate buyers who are *already mixing* $x$ and $y$ on a conserved functional corridor and whose discretionary buffer $z$ satisfies $(P - p)x > z$.
2. **Test via Modest Own-Price Rebates/Discounts Rather Than Harmful Price Hikes:**
   Inside the interior Giffen band of Generators I and II (and across the adoption cliff of Generator III), the comparative static is symmetric: a small exogenous **reduction** in the own price $p$ of the fallback (via a per-trip bus rebate, a discounted basic-AI rate, or a test-strip voucher) releases purchasing power, enabling the buyer to **upgrade to $y$ and purchase fewer units of $x$**. Thus, ethical field experiments can test Giffen demand using beneficial price subsidies, exactly as Jensen and Miller (2008) did for rice.
3. **Measure Both Instruments $(x, y)$ and Include a Cash Top-Up Arm:**
   Observing $x \uparrow$ when $p \uparrow$ (or $x \downarrow$ when $p \downarrow$) is necessary but not sufficient. A decisive test of the mechanism requires verifying that the superior substitute moves in the opposite direction ($\Delta y < 0$ when $\Delta x > 0$) while total functional output $ax + by \approx F$ remains conserved, and that an independent unrestricted resource grant ($\Delta M > 0$) reduces demand for $x$ ($\partial x / \partial M < 0$).

---

## 7. Reproducibility of All Theoretical Models and Worked Examples

All mathematical results, closed-form demand schedules, grid-search global optimality certificates, and Slutsky decompositions presented in Section 4 and Section 5 are implemented and unit-tested in this workspace:

- **Generator I (Basic AI & Tutoring):** [src/model_threshold.py](src/model_threshold.py) · [src/test_analysis.py](src/test_analysis.py) · [output/results_model.json](output/results_model.json)
- **Generator II (Commuter Bus & 3-Good Curvature):** [src/commute.py](src/commute.py) · [src/test_commute.py](src/test_commute.py) · [output/results_commute.json](output/results_commute.json)
- **Generator III (Glucose Test Strips & Indivisible Sensor Cliff):** [src/test_monitoring.py](src/test_monitoring.py) · [NEW_CANDIDATE_MONITORING.md](NEW_CANDIDATE_MONITORING.md)
- **Class B Contrast (Nominal-Floor Credit Gross-Up):** [src/floor_credit.py](src/floor_credit.py) · [src/test_floor_credit.py](src/test_floor_credit.py) · [output/results_floor_credit.json](output/results_floor_credit.json)

To run the full test suite (25 unit tests across all models):

```bash
cd giffen-ai
python3 -m unittest discover -s src -p 'test_*.py' -v
```

---

## References

- Battalio, R. C., Kagel, J. H., & Kogut, C. A. (1991). Experimental confirmation of the existence of a Giffen good. *American Economic Review*, 81(4), 961–970.
- Bopp, A. E. (1983). The demand for kerosene: a modern Giffen good. *Applied Economics*, 15(4), 459–467.
- Brough, R., Freedman, M., & Phillips, D. C. (2025). Experimental evidence on the effects of means-tested public transit subsidies on travel behavior. *American Economic Journal: Economic Policy*, 17(3), 1–34.
- Camerer, C., Babcock, L., Loewenstein, G., & Thaler, R. (1997). Labor supply of New York City cabdrivers: One day at a time. *Quarterly Journal of Economics*, 112(2), 407–441.
- Carvalho, L., Olafsson, A., & Silverman, D. (2024). Misfortune and mistake: The financial conditions and decision-making ability of high-cost loan borrowers. *Journal of Political Economy*, 132(9), 3173–3213.
- Creedy, J. (1990). Marshall and Edgeworth. *Scottish Journal of Political Economy*, 37(1), 18–39.
- Demirer, M., Fradkin, A., Tadelis, S., & Peng, S. (2025). *The Emerging Market for Intelligence: Pricing, Supply, and Demand for LLMs*. NBER Working Paper 34608.
- Doi, J., Iwasa, K., & Shimomura, K. (2009). Giffen behavior independent of the wealth level. *Economic Theory*, 41(2), 247–267.
- Ewen, M., et al. (2025). Availability, prices and affordability of self-monitoring blood glucose devices: surveys in six low-income and middle-income countries. *BMJ Public Health*, 3(1), e001128.
- Garratt, R. (1997). Indivisibilities, inferior goods, and Giffen goods. *Canadian Journal of Economics*, 30(1), 246–251.
- Gilley, O. W., & Karels, G. V. (1991). In search of Giffen behavior. *Economic Inquiry*, 29(1), 182–189.
- Haagsma, R. (2012). A convenient utility function with Giffen behaviour. *ISRN Economics*, 2012, 608645.
- Hamilton, J. H. (2025). Fantastic Giffen goods and where to find them. *Economics Bulletin*, 45(1), 55–62.
- Holmgren, M. (2024). A history of Giffen behavior. *History of Political Economy*.
- Jensen, R. T., & Miller, N. H. (2008). Giffen behavior and subsistence consumption. *American Economic Review*, 98(4), 1553–1577.
- Karlan, D., & Zinman, J. (2019). Long-run price elasticities of demand for credit: Evidence from a countrywide field experiment in Mexico. *Review of Economic Studies*, 86(4), 1704–1746.
- Karter, A. J., et al. (2007). Effect of cost-sharing changes on self-monitoring of blood glucose. *American Journal of Managed Care*, 13(7), 408–416.
- McKenzie, D. J. (2002). Are tortillas a Giffen good in Mexico? *Economics Bulletin*, 15(1), 1–7.
- Poulsen, R., & Rasmussen, K. M. (2008). Financial Giffen goods: Examples and counterexamples. *European Journal of Operational Research*, 191(2), 543–552.
- Read, C. (2013). Giffen behaviour in Irish famine markets: An empirical study. *University of Cambridge Working Paper in Economic and Social History*, No. 15.
- Read, C. (2017). The "repeal year" in Ireland: An economic reassessment. *The Historical Journal*, 60(1), 111–135.
- Rosen, S. (1999). Potato paradoxes. *Journal of Political Economy*, 107(S6), S294–S313.
- Stigler, G. J. (1947). Notes on the history of the Giffen paradox. *Journal of Political Economy*, 55(2), 152–156.
- Ziegler, R., Heinemann, L., Freckmann, G., Schnell, O., Hinzmann, R., & Kulzer, B. (2020). Intermittent use of continuous glucose monitoring: Expanding the clinical value of CGM. *Journal of Diabetes Science and Technology*, 15(3), 684–694.
- Zureiqat, H. M. (2008). *Fare policy analysis for public transport: A discrete-continuous modeling approach using panel data*. MIT Master's Thesis.
