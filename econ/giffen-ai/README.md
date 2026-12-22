# AI-as-Giffen investigation

## Theory draft for a theory-journal submission

Start with [JET_THEORY_DRAFT.md](JET_THEORY_DRAFT.md): *Functional Floors, Upgrade Displacement, and the Characterization of Giffen Demand*. It is a narrower, sharper rewrite of the paper below. It proves four model-internal propositions: endogenous floor completion, an exact sign characterization of the interior own-price slope for general concave outside utility, necessity of the amenity term, and an exact adoption-cliff sign. Its checks are in [src/test_theory_propositions.py](src/test_theory_propositions.py). It claims no empirical evidence. Its novelty relative to Doi–Iwasa–Shimomura, Garratt, Creedy, Holmgren and Hamilton is **not yet verified**, and that check is listed as open in the draft.

## Unified Theoretical Research Paper

Start with [THEORY_OF_GIFFEN_GOODS_PAPER.md](THEORY_OF_GIFFEN_GOODS_PAPER.md): *A Unified Theory of Giffen Goods: Functional Floors, Upgrade Displacement, and the Architecture of Upward-Sloping Demand*. It synthesizes all frameworks and candidates developed across this project into a formal theoretical paper—establishing seven propositions on the fundamental nature of Giffen goods, three mathematical generators (Linear Floor-and-Amenity, Three-Good Smooth-Outside-Consumption, and Indivisible-Upgrade Adoption Cliff), a four-class diagnostic filter separating true Giffen goods from mechanical gross-ups, and worked numerical examples across five candidate goods ([REPORT.md](REPORT.md), [CANDIDATE_EVIDENCE.md](CANDIDATE_EVIDENCE.md), [GIFFEN_COMMUTE_REPORT.md](GIFFEN_COMMUTE_REPORT.md), [NEW_CANDIDATE_MONITORING.md](NEW_CANDIDATE_MONITORING.md), [MASTER_STUDY_V2.md](MASTER_STUDY_V2.md)) plus the nominal-floor credit contrast ([UNDER_RESEARCHED_CANDIDATE.md](UNDER_RESEARCHED_CANDIDATE.md)).

## Latest investigation: the Giffen commute

Start with the [commute evidence report](GIFFEN_COMMUTE_REPORT.md) and [offline framework](COMMUTE_OFFLINE_FRAMEWORK.md). A narrow discretionary-upgrade commuter segment can be Giffen in a fixed-preference, budget-only model; **no practical subgroup confirmation was found**. Transport theory has direct prior art. The report audits the exact London elasticity source, a randomized transit subsidy study, South African survey fields, and downloaded Hong Kong data without treating aggregate associations as causal effects.

Reproduce the new artifacts with `python3 src/commute.py` and `python3 src/audit_commute_data.py`, then run the test command below. See [theory results](output/results_commute.json), [data audit](output/results_commute_data_audit.json), and [source provenance](data/raw/commute/manifest.json). There are now 23 tests, including nine commute/model/data checks. These additional files use the existing NumPy dependency and Python standard library; optional PDF extraction used the existing research environment's pypdf.

**Historical-document caution:** the older V2/atlas are not fully audited authorities. The commute report corrects the constraint-count taxonomy and qualifies novelty; remaining unrelated claims in historical documents have not been comprehensively repaired.

Start with [REPORT.md](REPORT.md), then the deeper [four-candidate evidence assessment](CANDIDATE_EVIDENCE.md). Conclusion: theoretically possible for constrained mixed procurement; empirically unverified in the examined public data.

For a wider search aimed at where the field is *not* looking, see [UNDER_RESEARCHED_CANDIDATE.md](UNDER_RESEARCHED_CANDIDATE.md): the "Giffen liability" (nominal-floor) framing, its preference-free prediction, and the verification attempt. Verdict there is also *proposed, not verified*.

[GIFFEN_CANDIDATE_ATLAS.md](GIFFEN_CANDIDATE_ATLAS.md) generates further candidates from the same structure (three generators, a substitution-trap filter, and nine named candidates). It is pure derivation: hypotheses with falsification protocols, not empirical findings.

[MASTER_STUDY_V2.md](MASTER_STUDY_V2.md) is an earlier capstone (see the caution above), replacing [MASTER_RESEARCH_PAPER.md](MASTER_RESEARCH_PAPER.md) (kept for transparency; it contains four errors flagged in place and listed in V2 §0). V2 fixes the Slutsky sign, corrects the false `b = 0` special case, adds the missing preference restriction `0 < gamma < (P*a - p*b)/p`, splits the catalogue into four classes so gross-up mechanisms are no longer mislabelled as Giffen, surveys the empirical record (including the candidates that failed), and gives a corrected ranked shortlist. Theory plus a literature-reviewed evidence base; no candidate is empirically verified.

## Reproduce final artifacts

Python 3.9+; packages: NumPy and Matplotlib. Prefer a project-local environment:

```bash
cd giffen-ai
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python src/estimate.py
.venv/bin/python src/model_threshold.py
.venv/bin/python src/floor_credit.py
.venv/bin/python -m unittest discover -s src -p 'test_*.py' -v
.venv/bin/python -m compileall -q src
```

The audited pipeline uses cached public JSON, not paid inference calls. `estimate.py` produces aggregate snapshots, a rolling-window audit, and a descriptive usage comparison—no causal regression. `model_threshold.py` produces a fixed-preference illustrative procurement solution, not fitted estimates. `floor_credit.py` produces the nominal-floor "Giffen liability" schedule and a contrast table of published market elasticities; it too is illustrative, not fitted. `build_panels.py` delegates to the audited extraction.

## Outputs

- [Audited empirical results](output/results.json)
- [Illustrative model results](output/results_model.json)
- [Rolling-view audit](output/tables/rolling_view_audit.csv)
- [Descriptive DeepSeek usage](output/tables/deepseek_descriptive_weeks.csv)
- [Illustrative demand table](output/tables/model_demand_example.csv)
- [Exact tutoring example](output/tables/tutoring_example.csv)
- [Descriptive usage figure](output/figures/deepseek_descriptive.png)
- [Illustrative demand figure](output/figures/model_demand.png)
- [Giffen-liability result](output/results_floor_credit.json)
- [Giffen-liability demand schedule](output/tables/floor_credit_demand.csv)
- [Giffen-liability demand figure](output/figures/floor_credit_demand.png)
- [Tests](src/test_analysis.py)
- [Giffen-liability tests](src/test_floor_credit.py)

## Raw-source provenance

Cached responses live under `data/raw/`. OpenRouter endpoints: `/api/v1/models`, `/api/frontend/v1/rankings/model-rankings-chart`, and `/api/frontend/v1/rankings/models?view={day,week,month}&metric=tokens`. Frontend endpoints are undocumented and can change. The snapshot date labels center on October 6, 2026; these labels are not necessarily observation dates for every row. Raw sources lack an original retrieval manifest; do not invent precise acquisition timestamps.

Other saved sources: `aicostbudget/ai-api-pricing-data` snapshots/events (CC BY 4.0 data) and a local clone of `pydantic/genai-prices` (retain its license). These are exploratory price-discovery sources, not validated historical customer-price panels.

`data/raw/literature/` holds public PDFs and extracted text used for the V2 literature review (Jensen & Miller CID WP 148; Read on the Irish famine; Holmgren 2024 history of Giffen behaviour) plus the earlier LLM-demand paper. Cite them via their original publishers; the local copies are for verification of quoted passages only.

## Withdrawn exploration

`exploratory_unvalidated/` contains superseded outputs retained for transparency. Do not cite its regression coefficients, daily panels, or AIDS simulation. The original price-history extractor, `src/build_price_history.py`, is exploratory only: source-edit dates, constraint handling, and snapshot lag prevent interpreting every extracted change as an actual price shock. It is deliberately excluded from the final pipeline.

Fetch scripts can refresh cached sources but have no stable frontend API guarantee. The final reproduction commands above do not require a refresh, cloning, or network access.

## Verification

Fourteen unit tests cover exact illustrative bundles, budget exhaustion, nonnegativity, corner demand, price/budget homogeneity, utility maximization against independent feasible vertices, local Slutsky compensation, rolling-view semantics, the exact user tutoring example against a feasible-allocation grid, final noncausal result labels, and the Giffen-liability form (exact principal, upward-sloping demand, elasticity against an independent finite difference, and the rationed-region boundary). No typechecker was configured in this previously empty workspace; Python compilation is a syntax/import compilation check, not static typing.
