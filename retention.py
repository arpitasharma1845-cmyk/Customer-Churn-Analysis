"""Rebuild the offline decision report from the committed CSV."""
from pathlib import Path
import json
import sqlite3
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "Excel/Customer-Churn_Cleaned.csv"
CATEGORIES = ["Contract", "InternetService", "TechSupport", "OnlineSecurity",
              "PaymentMethod", "PaperlessBilling", "MultipleLines", "OnlineBackup",
              "DeviceProtection", "StreamingTV", "StreamingMovies"]
FEATURES = CATEGORIES + ["tenure", "MonthlyCharges"]


def validate(df):
    required = FEATURES + ["customerID", "Churn", "TenureGroup"]
    if df[required].isna().any().any() or df.customerID.duplicated().any():
        raise ValueError("Missing input or duplicate customer ID")
    if set(df.Churn) != {"Yes", "No"}:
        raise ValueError("Unexpected churn labels")
    if not np.isfinite(df.MonthlyCharges).all() or (df.MonthlyCharges <= 0).any():
        raise ValueError("Invalid monthly charges")
    bands = pd.cut(df.tenure, [-1, 12, 24, 48, 72],
                   labels=["0-12 Months", "13-24 Months", "25-48 Months", "49-72 Months"])
    if not (bands == df.TenureGroup).all() or (df.tenure < 0).any():
        raise ValueError("Inconsistent tenure groups")
    if set(df.Contract) != {"Month-to-month", "One year", "Two year"}:
        raise ValueError("Unexpected contract taxonomy")


def segments(df):
    with sqlite3.connect(":memory:") as db:
        df.to_sql("customers", db, index=False)
        result = pd.read_sql_query((ROOT / "SQL/retention_segments.sql").read_text(), db)
    if (result.accounts.sum() != len(df) or result.exits.sum() != df.Churn.eq("Yes").sum()
            or not np.isclose(result.exit_charges.sum(), df.loc[df.Churn.eq("Yes"), "MonthlyCharges"].sum(), rtol=0)):
        raise ValueError("SQL reconciliation failed")
    return result


def split(y, seed=42):
    rng = np.random.default_rng(seed)
    groups = [rng.permutation(np.flatnonzero(y == label)) for label in (0, 1)]
    test = np.concatenate([g[:round(len(g)*.2)] for g in groups])
    train = np.concatenate([g[round(len(g)*.2):] for g in groups])
    return rng.permutation(train), rng.permutation(test)


def design(df, train):
    # Learn categories and scaling from training rows only.
    columns = [np.ones(len(df))]
    for name in CATEGORIES:
        for level in sorted(df.iloc[train][name].unique()):
            columns.append(df[name].eq(level).to_numpy(dtype=float))
    for values in (df.tenure, np.log1p(df.tenure), df.MonthlyCharges):
        x = values.to_numpy(float)
        columns.append((x - x[train].mean()) / max(x[train].std(), 1e-8))
    return np.column_stack(columns)


def sigmoid(x):
    return 1 / (1 + np.exp(-np.clip(x, -35, 35)))


def fit(x, y):
    """Newton updates for logistic loss with unit L2 penalty except intercept."""
    beta = np.zeros(x.shape[1])
    penalty = np.eye(len(beta))
    penalty[0, 0] = 0
    for _ in range(50):
        p = sigmoid(x @ beta)
        h = x.T @ ((p * (1-p))[:, None] * x) + penalty
        step = np.linalg.solve(h, x.T @ (p-y) + penalty @ beta)
        beta -= step
        if np.max(np.abs(step)) < 1e-7:
            return beta
    raise RuntimeError("Model failed to converge")


def auc(y, score):
    ranks = pd.Series(score).rank().to_numpy()
    n = int(y.sum())
    return (ranks[y == 1].sum() - n*(n+1)/2) / (n*(len(y)-n))


def evaluate(df, seed=42):
    labels = df.Churn.eq("Yes").to_numpy(int)
    train, test = split(labels, seed)
    x = design(df[FEATURES], train)
    score = sigmoid(x[test] @ fit(x[train], labels[train]))
    y = labels[test]
    sample = df.iloc[test]
    # Month-to-month first, then shortest tenure. Randomized test order breaks ties.
    rule = sample.Contract.eq("Month-to-month").to_numpy(int)*100 - sample.tenure.to_numpy()
    rows = []
    for pct in [5, 10, 20, 30, 40, 50]:
        k = round(len(test)*pct/100)
        for method, values in [("Logistic regression", score), ("Contract + tenure", rule)]:
            top = np.argsort(-values, kind="stable")[:k]
            hits = int(y[top].sum())
            rows.append(dict(capacity=pct, method=method, reviewed=k, exits=hits,
                             precision=hits/k, recall=hits/int(y.sum()), lift=hits/k/y.mean()))
    return dict(train=len(train), test=len(test), exits=int(y.sum()), auc=auc(y, score),
                rule_auc=auc(y, rule), brier=np.mean((score-y)**2),
                baseline_brier=np.mean((labels[train].mean()-y)**2)), pd.DataFrame(rows)


def main():
    df = pd.read_csv(SOURCE).sort_values("customerID").reset_index(drop=True)
    validate(df)
    table = segments(df)
    metrics, comparison = evaluate(df)
    out = ROOT / "reports"
    out.mkdir(exist_ok=True)
    table.to_csv(out / "segments.csv", index=False)
    comparison.to_csv(out / "capacity.csv", index=False, float_format="%.6f")
    data = dict(segments=table.to_dict("records"), metrics=metrics, results=comparison.to_dict("records"))
    payload = json.dumps(data, indent=2, allow_nan=False)
    (out / "metrics.json").write_text(payload, encoding="utf-8")
    template = (ROOT / "dashboard.template.html").read_text(encoding="utf-8")
    (out / "dashboard.html").write_text(template.replace("__DATA__", payload.replace("<", r"\u003c")), encoding="utf-8")
    print(metrics)
    print(comparison.to_string(index=False))
    print(table.head(3).to_string(index=False))


if __name__ == "__main__":
    main()
