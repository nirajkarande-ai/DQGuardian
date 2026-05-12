
import numpy as np
import pandas as pd
from dqguardian.utils.logger import log

def inject_missing(df, cols, percent=0.05):
    df = df.copy()
    n = int(len(df) * percent)
    for col in cols:
        idx = np.random.choice(df.index, n, replace=False)
        df.loc[idx, col] = np.nan
    log(f"Injected {percent*100}% missing values")
    return df

def inject_duplicates(df, percent=0.02):
    df = df.copy()
    n = int(len(df) * percent)
    dup_rows = df.sample(n, random_state=42)
    return pd.concat([df, dup_rows], ignore_index=True)
