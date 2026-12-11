# Computational Tools for Bioengineering: Final Project

Analysis code and report for Final Project: evaluation of the Benoit Lab bone autograft healing RNA-seq dataset

Author: Emma Holloway

This repository contains everything needed to reproduce the summary tables, figures, and rendered report.

## Overview

The dataset contains RNA-seq read counts for []. This analysis:

- summarizes counts 
- computes the mean and variance 
- plots 
- plots 

## Data Availability

| Data | Source |
|------|--------|
|  | Open-sourced through GEO Accession Viewer with Accession GSE334281 |

The processed count table is versioned in 'data/'.

## Repository Structure
```
HW2/
├── README.md
├── .gitignore
├── report.qmd                  <- Quarto report
├── report.html                 <- HTML Quarto report
├── data/
│   └── 
├── scripts/
│   └── 
└── results/
    ├── 
    ├── 
    ├── 
    └── 
```
## Requirements

- Python >= 3.10 with `pandas`, `seaborn`, `matplotlib`, and
  `jupyter` (needed for Quarto's Python engine)
- [Quarto](https://quarto.org) >= 1.4 (for inline `{python}` expressions)

```bash
pip install pandas seaborn matplotlib jupyter
```
## Reproducing the analysis

Run from the :

```bash
# 1. regenerate tables and figures into results/
python analyze_stickleback.py

# 2. render the report
quarto render report.qmd
```
Expected runtime: under a minute on a laptop.

## Results

| File | Description |
|------|-------------|
| `` |  |
| `` |  |
| `` |  |
| `` |  |

## Contact

Emma Holloway, eholl-uo
