"""Audit cached OpenRouter aggregates; no causal demand estimation.

Leaderboard views are rolling aggregates, not daily observations.
Weekly top-model chart entries are selected observations; absent is not zero.
Current catalogue prices are not backfilled into historical usage.
"""
import csv
import json
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data/raw/openrouter"
MODELS = ["deepseek/deepseek-v4-flash-20260423", "deepseek/deepseek-v4-flash-20260731"]


def write_csv(path, rows):
    with path.open("w", newline="") as f:
        w = csv.DictWriter(f,fieldnames=list(rows[0]))
        w.writeheader()
        w.writerows(rows)


def main():
    out = ROOT / "output"
    proc = ROOT / "data/processed"
    (out / "tables").mkdir(parents=True,exist_ok=True)
    (out / "figures").mkdir(parents=True,exist_ok=True)
    proc.mkdir(parents=True,exist_ok=True)
    chart = json.loads((RAW / "model_rankings_chart.json").read_text())["data"]["data"]
    weekly = [dict(week=r["x"],model=m,tokens=q) for r in chart for m,q in r["ys"].items()]
    write_csv(proc / "weekly_top_models.csv",weekly)
    audit = []
    target = "deepseek/deepseek-v4.1-flash-20260910"
    for view in ["day","week","month"]:
        data=json.loads((RAW / f"models_{view}_tokens.json").read_text())["data"]
        r=next(x for x in data if x["model_permaslug"]==target and x["variant"]=="standard")
        audit.append(dict(view=view,model=target,label_date=r["date"],
                          tokens=r["total_prompt_tokens"]+r["total_completion_tokens"],
                          interpretation="rolling_view_total_not_daily_observation"))
    write_csv(out / "tables/rolling_view_audit.csv",audit)
    month=json.loads((RAW / "models_month_tokens.json").read_text())["data"]
    snapshot=[dict(aggregate_label_date=r["date"],model=r["model_permaslug"],variant=r["variant"],
                   prompt_tokens=r["total_prompt_tokens"],completion_tokens=r["total_completion_tokens"],
                   requests=r["count"],reported_usage_usd=r["total_usage"],
                   window="rolling_month") for r in month]
    write_csv(proc / "rolling_month_snapshot.csv",snapshot)
    selected=[]
    for r in chart:
        if "2026-08-03" <= r["x"] <= "2026-09-07":
            # Only use weeks where BOTH variants are explicitly observed.
            if not all(m in r["ys"] for m in MODELS):
                raise ValueError("Missing treated variant: cannot substitute zero")
            selected.append(dict(week=r["x"],old_variant_tokens=r["ys"][MODELS[0]],
                                 july_variant_tokens=r["ys"][MODELS[1]],
                                 combined_tokens=sum(r["ys"][m] for m in MODELS)))
    write_csv(out / "tables/deepseek_descriptive_weeks.csv",selected)
    pre=[r for r in selected if r["week"] in ["2026-08-03","2026-08-10"]]
    post=[r for r in selected if "2026-08-17" <= r["week"] <= "2026-08-31"]
    # Stop before week containing September 10 retirement/redirect.
    pre_mean=sum(r["combined_tokens"] for r in pre)/len(pre)
    post_mean=sum(r["combined_tokens"] for r in post)/len(post)
    result=dict(verdict="AI Giffen behavior not verified",
                weekly_chart_rows=len(weekly),weekly_chart_buckets=len(chart),
                rolling_month_rows=len(snapshot),
                rolling_month_distinct_models=len({r["model"] for r in snapshot}),
                deepseek_descriptive=dict(pre_weeks=[r["week"] for r in pre],
                    post_weeks=[r["week"] for r in post],pre_mean_tokens=pre_mean,
                    post_mean_tokens=post_mean,pct_change=100*(post_mean/pre_mean-1),
                    evidence_status="uncontrolled_aggregate_association_not_price_effect"),
                limitations=["No organization-level budgets or quantities",
                    "Concurrent model upgrades and launches",
                    "Provider list-price change is not verified OpenRouter transaction-price change",
                    "Weekly top-model selection; absence is not zero",
                    "Rolling leaderboard dates are not daily observations",
                    "Input/output mix, cache, peak pricing and routing confound scalar prices"],
                withdrawn=["Earlier daily-panel regressions", "Earlier TWFE/DiD causal interpretations",
                           "Earlier nonregular AIDS simulation", "Cross-sectional slopes labeled elasticities"])
    (out / "results.json").write_text(json.dumps(result,indent=2,allow_nan=False))
    fig,ax=plt.subplots(figsize=(7,4))
    for key,label in [("old_variant_tokens","April variant"),("july_variant_tokens","July variant"),("combined_tokens","Combined")]:
        ax.plot([r["week"][5:] for r in selected],[r[key]/1e12 for r in selected],marker="o",label=label)
    ax.axvline(1.5,color="gray",linestyle="--",label="Provider pricing update Aug 16")
    ax.set(xlabel="Week label (2026)",ylabel="Reported tokens (trillions)",
           title="Descriptive usage only: no identified causal price effect")
    ax.legend(fontsize=8)
    fig.tight_layout()
    fig.savefig(out / "figures/deepseek_descriptive.png",dpi=150)
    plt.close(fig)
    print(json.dumps(result,indent=2))


if __name__ == "__main__":
    main()
