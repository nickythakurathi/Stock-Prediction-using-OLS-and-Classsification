import os
from pathlib import Path
import matplotlib.pyplot as plt
import pandas as pd

from build_quarterly_dv import build_market_with_dv
from prep_accounting import prep_accounting
from merge_master import build_master
from run_model import run_linear_model
from config import (
    ACCT_VARS, MKT_VARS, DV, TRAIN_END,
    OUT_MKT_WITH_DV, OUT_ACC_PREP, OUT_MASTER
)

def main():
    # Ensure output folder exists
    os.makedirs("results/figures", exist_ok=True)

    # 1) Build market file with next-quarter return DV (only if missing)
    if not Path(OUT_MKT_WITH_DV).exists():
        build_market_with_dv()
    else:
        print("=== Market DV file already exists (skipping) ===")
        print("Found:", OUT_MKT_WITH_DV)

    # 2) Prep accounting file (only if missing)
    if not Path(OUT_ACC_PREP).exists():
        prep_accounting()
    else:
        print("=== Accounting prep file already exists (skipping) ===")
        print("Found:", OUT_ACC_PREP)

    # 3) Build or load master dataset (only build if missing)
    if not Path(OUT_MASTER).exists():
        master = build_master()
    else:
        print("=== Master file already exists (loading) ===")
        print("Found:", OUT_MASTER)
        master = pd.read_csv(OUT_MASTER, parse_dates=["qdate"])

    # 4) Run Accounting Model
    resA = run_linear_model(master, ACCT_VARS, DV, TRAIN_END)
    print("\n=== Accounting Model ===")
    print("Winsor:", resA["winsor"])
    print("MSE:", resA["mse"])
    print("R2 :", resA["r2"])
    print("Deciles:\n", resA["decile_perf"])

    plt.figure()
    plt.plot(resA["ls_q"].index, resA["ls_q"]["cum_ls"])
    plt.axhline(0)
    plt.title("Accounting Model: Cumulative Long–Short (Top − Bottom Decile)")
    plt.xlabel("Quarter")
    plt.ylabel("Cumulative Return")
    plt.tight_layout()
    plt.savefig("results/figures/accounting_cum_ls.png", dpi=200)

    # 5) Run Market Model
    resM = run_linear_model(master, MKT_VARS, DV, TRAIN_END)
    print("\n=== Market Model ===")
    print("Winsor:", resM["winsor"])
    print("MSE:", resM["mse"])
    print("R2 :", resM["r2"])
    print("Deciles:\n", resM["decile_perf"])

    plt.figure()
    plt.plot(resM["ls_q"].index, resM["ls_q"]["cum_ls"])
    plt.axhline(0)
    plt.title("Market Model: Cumulative Long–Short (Top − Bottom Decile)")
    plt.xlabel("Quarter")
    plt.ylabel("Cumulative Return")
    plt.tight_layout()
    plt.savefig("results/figures/market_cum_ls.png", dpi=200)

    print("\nSaved plots in results/figures/")

if __name__ == "__main__":
    main()

