"""Load and clean the NACC UDS + MRI subset.

Reproduces the Phase 1 cleaning (notebooks/phase1.ipynb) so every phase
starts from the same analysis dataset:

1. Merge UDS and MRI on NACCID (one row per participant; MRI's duplicate
   NACCUDSD column is dropped).
2. Recode special codes to NaN: ANIMALS >= 95 (not administered / unknown),
   EDUC == 99 (unknown).
3. Drop NACCUDSD == 2 ("impaired, not MCI", n = 7).
4. Add a readable diagnostic-group label.
"""

from pathlib import Path

import numpy as np
import pandas as pd

DATA_DIR = Path(__file__).resolve().parent.parent / "data"

GROUP_LABELS = {1: "Normal", 3: "MCI", 4: "Dementia"}
GROUP_ORDER = ["Normal", "MCI", "Dementia"]

LANGUAGE_REGIONS = ["PARSOPERCULARIS", "PARSTRIANGULARIS", "SUPERIORTEMPORAL"]
LH_COLS = [f"LH_{r}_AVGTH" for r in LANGUAGE_REGIONS]
RH_COLS = [f"RH_{r}_AVGTH" for r in LANGUAGE_REGIONS]


def load_raw(data_dir=DATA_DIR):
    """Return the raw UDS and MRI tables."""
    uds = pd.read_csv(Path(data_dir) / "udslong_imputed.csv")
    mri = pd.read_csv(Path(data_dir) / "mriscanclean.csv")
    return uds, mri


def load_clean(data_dir=DATA_DIR):
    """Return the merged, cleaned analysis dataset used from Phase 1 on."""
    uds, mri = load_raw(data_dir)
    df = uds.merge(mri.drop(columns="NACCUDSD"), on="NACCID")

    df.loc[df["ANIMALS"] >= 95, "ANIMALS"] = np.nan
    df.loc[df["EDUC"] == 99, "EDUC"] = np.nan

    df = df[df["NACCUDSD"] != 2].copy()
    df["group"] = df["NACCUDSD"].map(GROUP_LABELS)
    return df
