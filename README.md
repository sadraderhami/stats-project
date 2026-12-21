# Statistics Project — Fall 1405

Individual course project for Track C, using linked clinical (UDS) and MRI records from the National Alzheimer's Coordinating Center (NACC). The project examines how semantic fluency relates to cortical thickness in left and right language regions across diagnostic groups.

The [project card](PROJECT_CARD.md) describes the research question, variables and hypotheses. The [data guide](data/README.md) lists the required files and explains how we construct the analysis cohort. The course follows Wonnacott & Wonnacott, *Introductory Statistics*, 5th ed.

## Phases

| Phase | Analysis | Figures | Required PDF report |
|---|---|---|---|
| 1 — Descriptive statistics | [Notebook](notebooks/phase1.ipynb) | [Figures](figures/phase1/) | [Phase 1 report](reports/phase1/phase1_report.pdf) |
| 2 — Probability | [Notebook](notebooks/phase2.ipynb) | [Figures](figures/phase2/) | [Phase 2 report](reports/phase2/phase2_report.pdf) |
| 3 — Sampling, estimation and inference | [Notebook](notebooks/phase3.ipynb) | [Figures](figures/phase3/) | Submit as `reports/phase3.pdf` |

Task 9 of the Phase 3 notebook contains the table of comparisons, effect sizes, confidence intervals and p-values. Section 10 discusses what changed since Phases 1 and 2 and what remains open for Phase 4.

Each submission uses a Git tag from `phase-1` through `phase-5-final`. The course also requires a ZIP submission on CW. Exclude the raw data from both GitHub and the ZIP.

## Reproduce the analysis

Place the two required CSV files in [data/](data/README.md). Run the following commands from the project root using Python 3.12 or newer. The notebooks were tested with Python 3.15.2 on macOS.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

On Windows PowerShell, use `py -m venv .venv` and `.\.venv\Scripts\Activate.ps1` for the first two commands.

Run all three notebooks in order with the environment active.

```sh
python -m nbconvert --to notebook --execute --ExecutePreprocessor.timeout=180 --output-dir=executed notebooks/phase1.ipynb notebooks/phase2.ipynb notebooks/phase3.ipynb
```

This writes executed copies to `executed/` and regenerates figures under `figures/phase1/`, `figures/phase2/` and `figures/phase3/`. The source notebooks stay unchanged.

To reproduce Phase 3 alone, run the same command with only `notebooks/phase3.ipynb` as input. It reads the original CSVs through [src/prep.py](src/prep.py) and uses the region definitions, cutoffs and random seed in [src/config.py](src/config.py). It does not depend on saved output from earlier notebooks.
