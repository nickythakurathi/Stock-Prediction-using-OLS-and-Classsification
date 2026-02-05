import pandas as pd
from config import ACC_Q_FILE, START, END, ACCT_VARS, OUT_ACC_PREP

def prep_accounting() -> pd.DataFrame:
    acc_q = pd.read_csv(ACC_Q_FILE, parse_dates=["qdate"])
    acc_q = acc_q[(acc_q["qdate"] >= START) & (acc_q["qdate"] <= END)].copy()

    acc_q = acc_q[["permno", "qdate"] + ACCT_VARS].copy()

    for c in ACCT_VARS:
        acc_q[c] = pd.to_numeric(acc_q[c], errors="coerce")

    before = len(acc_q)
    acc_q = acc_q.dropna(subset=ACCT_VARS).copy()

    acc_q.to_csv(OUT_ACC_PREP, index=False)

    print("=== Accounting prepped ===")
    print("Saved:", OUT_ACC_PREP)
    print("Dropped rows:", before - len(acc_q))
    print("Shape:", acc_q.shape)

    return acc_q

