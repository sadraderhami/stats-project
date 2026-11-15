"""Project-wide constants: paths, column groups, labels and cutoffs."""

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / "data"
FIG_DIR = ROOT / "figures"

# Language regions (FreeSurfer DKT), cortical thickness per hemisphere
LANGUAGE_REGIONS = ["PARSOPERCULARIS", "PARSTRIANGULARIS", "SUPERIORTEMPORAL"]
LH_COLS = [f"LH_{r}_AVGTH" for r in LANGUAGE_REGIONS]
RH_COLS = [f"RH_{r}_AVGTH" for r in LANGUAGE_REGIONS]

# Diagnostic groups (NACCUDSD; code 2 "impaired, not MCI" is dropped)
GROUP_LABELS = {1: "Normal", 3: "MCI", 4: "Dementia"}
GROUP_ORDER = ["Normal", "MCI", "Dementia"]
DEMENTIA_CODE = 4

# Low semantic fluency: ANIMALS below this count
ANIMALS_CUTOFF = 15

# Reproducible random splits / simulations
RANDOM_SEED = 42
