# Computational Tools for Bioengineering Final Project 

Analysis code and report for Computational Tools for Bioengineering Final Project: evaluation of the Benoit lab autograph single cell RNA-seq dataset

Author: Emma Holloway

This repository contains everything needed to reproduce the summary tables, figures, and rendered report, starting from the data in 'data/'.

## Overview

The dataset is one sample of 10x Genomics-format RNA-seq counts (GEO sample GSM9784567, S2). This analysis:

- calculates quality control metrics and filters cells and genes
- normalizes the counts and selects 2,000 highly variable genes
- runs PCA, Leiden clustering and UMAP
- ranks marker genes for each cluster and plots the top three

## Data Availability

| Data | Source |
|------|--------|
| Barcodes (`GSM9784567_S2_barcodes.tsv.gz`) | GEO, GSM9784567 |
| Features (`GSM9784567_S2_features.tsv.gz`) | GEO, GSM9784567 |
| Count matrix (`GSM9784567_S2_matrix.mtx.gz`) | GEO, GSM9784567 |

The barcodes and features files are versioned in `data/`. 

## Repository Structure
```
Final Project/
├── README.md
├── .gitignore
├── data/
│   ├── GSM9784567_S2_barcodes.tsv.gz
│   ├── GSM9784567_S2_features.tsv.gz
│   └── GSM9784567_S2_matrix.mtx.gz  
├── scripts/
│   └── FinalProject_Analysis.py
└── results/
    ├── qc_violin.png
    ├── pca_clusters.png
    ├── umap_clusters.png
    ├── top_markers_all_clusters.png
    ├── markers.csv
```

## Requirements

- Python 3.12 recommended, with `pandas`, `seaborn`, `matplotlib`, `scipy`, `scanpy`, `python-igraph` and `leidenalg`

```bash
pip install pandas seaborn matplotlib scipy scanpy python-igraph leidenalg jinja2
```

## Reproducing the analysis

Run from the `Final Project/` folder:

```bash
# regenerate tables and figures into results/
python scripts/FinalProject_Analysis.py
```

If plot windows open, close each one to let the script continue.

## Results

| File | Description |
|------|-------------|
| `qc_violin.png` | Genes per cell, total counts per cell and mitochondrial percentage before filtering |
| `pca_clusters.png` | Cells on the first two principal components, colored by cluster |
| `umap_clusters.png` | UMAP of cells, colored by Leiden cluster |
| `top_markers_all_clusters.png` | Top three marker genes for each cluster |
| `markers.csv` | Ranked marker gene statistics for every cluster |

## Contact

Emma Holloway, eholl-uo
