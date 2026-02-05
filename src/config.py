from pathlib import Path
import pandas as pd

# Folder where your CSVs live (licensed data stays OUT of GitHub)
DATA_DIR = Path("/Users/nickythakurathi/Desktop/Dr. Ishita/Independent Study Dataset")

# Locked sample dates
START = pd.Timestamp("2000-01-01")
END   = pd.Timestamp("2024-12-31")

# Input files you already use
ACC_Q_FILE = DATA_DIR / "quarterly_Financial_Ratios_2000_2024.csv"
MKT_Q_FILE = DATA_DIR / "quarterly_CRSP_All_Ratios_2000_2024.csv"

# Output files your pipeline produces
OUT_MKT_WITH_DV = DATA_DIR / "mkt_quarterly_2000_2024_with_DV.csv"
OUT_ACC_PREP    = DATA_DIR / "acc_quarterly_2000_2024_prepped.csv"
OUT_MASTER      = DATA_DIR / "master_firm_quarter_2000_2024.csv"

# Variables (Week 2)
ACCT_VARS = ["roe", "de_ratio"]
MKT_VARS  = ["VOL", "SHROUT"]
DV        = "ret_q_next"

# Train/test split
TRAIN_END = pd.Timestamp("2016-12-31")
