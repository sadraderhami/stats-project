# Statistics Project — Fall 1405

Individual course project (Wonnacott & Wonnacott, *Introductory Statistics*, 5th ed.), Track C: NACC Alzheimer's
UDS + MRI data.

- Project scope, question, variables, hypothesis: see [`PROJECT_CARD.md`](PROJECT_CARD.md).
- Data description (not the raw files — those are not on GitHub): [`data/README.md`](data/README.md).
- Analysis notebooks: [`notebooks/`](notebooks/).
- Shared helper code: [`src/`](src/).
- Generated figures: [`figures/`](figures/).
- Per-phase reports (optional PDFs) and the final report: [`reports/`](reports/).

Tags `phase-1` … `phase-5-final` mark each phase's submission commit.

## Phases

| Phase | Notebook | Report |
|---|---|---|
| 1 — descriptive statistics | [`notebooks/phase1.ipynb`](notebooks/phase1.ipynb) | [`reports/phase1/`](reports/phase1/) |
| 2 — probability | [`notebooks/phase2.ipynb`](notebooks/phase2.ipynb) | [`reports/phase2/`](reports/phase2/) |

## How to reproduce

1. Put the data files in `data/` (see [`data/README.md`](data/README.md)).
2. Install the requirements: `pip install -r requirements.txt`.
3. Run a notebook top to bottom, for example:
   `jupyter nbconvert --to notebook --execute --inplace notebooks/phase2.ipynb`

Shared code: `src/prep.py` (loading and cleaning, `load_clean()`) and `src/config.py` (constants such as the fluency cutoff and the random seed).
