import pandas as pd
from config import MKT_Q_FILE, START, END, OUT_MKT_WITH_DV

def build_market_with_dv() -> pd.DataFrame:
    mkt_q = pd.read_csv(MKT_Q_FILE, parse_dates=["qdate"], low_memory=False)
    mkt_q = mkt_q[(mkt_q["qdate"] >= START) & (mkt_q["qdate"] <= END)].copy()

    if "RET" in mkt_q.columns:
        mkt_q = mkt_q.rename(columns={"RET": "ret_q"})
    elif "ret_q" not in mkt_q.columns:
        raise ValueError("Could not find return column. Expected 'RET' or 'ret_q'.")

    mkt_q["ret_q"] = pd.to_numeric(mkt_q["ret_q"], errors="coerce")

    mkt_q = mkt_q.sort_values(["permno", "qdate"]).reset_index(drop=True)
    mkt_q["ret_q_next"] = mkt_q.groupby("permno")["ret_q"].shift(-1)

    mkt_q.to_csv(OUT_MKT_WITH_DV, index=False)

    print("=== Market DV built ===")
    print("Saved:", OUT_MKT_WITH_DV)
    print("Shape:", mkt_q.shape)

    return mkt_q
