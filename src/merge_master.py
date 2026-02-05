import pandas as pd
from config import OUT_ACC_PREP, OUT_MKT_WITH_DV, ACCT_VARS, MKT_VARS, DV, OUT_MASTER

def build_master() -> pd.DataFrame:
    acc_q = pd.read_csv(OUT_ACC_PREP, parse_dates=["qdate"])
    mkt_q = pd.read_csv(OUT_MKT_WITH_DV, parse_dates=["qdate"], low_memory=False)

    mkt_keep = ["permno", "qdate"] + MKT_VARS + [DV]
    mkt_sub = mkt_q[mkt_keep].copy()
    for c in MKT_VARS + [DV]:
        mkt_sub[c] = pd.to_numeric(mkt_sub[c], errors="coerce")
    mkt_sub = mkt_sub.dropna(subset=MKT_VARS + [DV]).copy()

    acc_sub = acc_q[["permno", "qdate"] + ACCT_VARS].copy()
    for c in ACCT_VARS:
        acc_sub[c] = pd.to_numeric(acc_sub[c], errors="coerce")
    acc_sub = acc_sub.dropna(subset=ACCT_VARS).copy()

    master = acc_sub.merge(mkt_sub, on=["permno", "qdate"], how="inner").dropna().copy()
    master.to_csv(OUT_MASTER, index=False)

    print("=== Master built ===")
    print("Saved:", OUT_MASTER)
    print("Shape:", master.shape)

    return master
