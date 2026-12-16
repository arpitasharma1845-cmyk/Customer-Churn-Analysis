"""Check split sensitivity at fixed capacity. Repeated samples overlap."""
import pandas as pd
from retention import ROOT, SOURCE, evaluate, validate


def main():
    df = pd.read_csv(SOURCE).sort_values("customerID").reset_index(drop=True)
    validate(df)
    rows = []
    for seed in range(42, 62):
        metrics, comparison = evaluate(df, seed)
        model, rule = comparison[comparison.capacity == 20].to_dict("records")
        rows.append(dict(seed=seed, auc=metrics["auc"], reviewed=model["reviewed"],
                         model_exits=model["exits"], rule_exits=rule["exits"],
                         extra_exits=model["exits"]-rule["exits"]))
    results = pd.DataFrame(rows)
    (ROOT / "reports").mkdir(exist_ok=True)
    results.to_csv(ROOT / "reports/sensitivity.csv", index=False, float_format="%.6f")
    print(results.agg(["min", "median", "max"]))


if __name__ == "__main__":
    main()
