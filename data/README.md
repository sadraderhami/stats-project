# Data

## Source
NACC (National Alzheimer's Coordinating Center) subset, provided by the
course TA team. Not publicly downloadable; raw files are not in this repo.

## Files
| File | Contents | Rows × columns |
|---|---|---|
| udslong_imputed.csv | UDS clinical/demographic/cognitive variables | 1237 × 180 |
| mriscanclean.csv | MRI regional gray-matter volume & thickness | 1237 × 126 |
| combined_adjacency_matrix.csv | 62×62 region connectivity map (unused) | 62 × 62 |

## Date received
- October 10th
## Documentation
- UDS dictionary: https://files.alz.washington.edu/documentation/uds3-rdd.pdf
- MRI dictionary: https://files.alz.washington.edu/documentation/SCAN-MRI-Imaging-RDD.pdf

## How to reproduce
1. Get the files from the TA team.
2. Place them in this `data/` folder.
3. Run `notebooks/phase1.ipynb`, then `notebooks/phase2.ipynb`, top to bottom.
