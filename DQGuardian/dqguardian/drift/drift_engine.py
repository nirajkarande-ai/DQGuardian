
import numpy as np
import pandas as pd

from scipy.stats import ks_2samp


def ks_drift(base, new, column):

    base_clean = base[column].dropna()
    new_clean = new[column].dropna()

    stat, p_value = ks_2samp(base_clean, new_clean)

    return {
        "column": column,
        "p_value": p_value,
        "drift": "YES" if p_value < 0.05 else "NO"
    }


def calculate_psi(base, new, column, bins=10):

    base_vals = base[column].dropna()
    new_vals = new[column].dropna()

    breakpoints = np.percentile(
        base_vals,
        np.linspace(0, 100, bins + 1)
    )

    breakpoints[0] = -np.inf
    breakpoints[-1] = np.inf

    base_counts = np.histogram(base_vals, bins=breakpoints)[0]
    new_counts = np.histogram(new_vals, bins=breakpoints)[0]

    base_perc = base_counts / len(base_vals)
    new_perc = new_counts / len(new_vals)

    psi = np.sum(
        (new_perc - base_perc)
        *
        np.log((new_perc + 1e-6)/(base_perc + 1e-6))
    )

    return psi
