import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_squared_error, r2_score

def assign_deciles(x: pd.Series) -> pd.Series:
    return pd.qcut(x, 10, labels=False, duplicates="drop")

def run_linear_model(df: pd.DataFrame, xcols: list[str], ycol: str, train_end: pd.Timestamp) -> dict:
    d = df[["permno", "qdate"] + xcols + [ycol]].dropna().copy()

    lo, hi = d[ycol].quantile([0.01, 0.99])
    d["y_w"] = d[ycol].clip(lo, hi)

    train = d[d["qdate"] <= train_end].copy()
    test  = d[d["qdate"] > train_end].copy()

    reg = LinearRegression()
    reg.fit(train[xcols], train["y_w"])

    test["pred_ret"] = reg.predict(test[xcols])

    mse = mean_squared_error(test["y_w"], test["pred_ret"])
    r2  = r2_score(test["y_w"], test["pred_ret"])

    test["decile"] = test.groupby("qdate")["pred_ret"].transform(assign_deciles)
    decile_perf = test.groupby("decile")[ycol].mean().sort_index()

    ls_q = (
        test[test["decile"].isin([0, 9])]
        .groupby(["qdate", "decile"])[ycol]
        .mean()
        .unstack()
    )
    ls_q["long_short"] = ls_q[9] - ls_q[0]
    ls_q["cum_ls"] = (1 + ls_q["long_short"]).cumprod() - 1

    return {
        "mse": mse,
        "r2": r2,
        "winsor": (float(lo), float(hi)),
        "decile_perf": decile_perf,
        "ls_q": ls_q,
    }
