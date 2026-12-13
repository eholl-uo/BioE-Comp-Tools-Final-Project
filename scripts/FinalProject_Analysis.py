import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

import scanpy as sc
from scipy.io import mmread

# %% Read in the data set from the data folder
path = "Final Project/data/GSM9784567_S2_"

barcodes = pd.read_table(path + "barcodes.tsv.gz", header=None)
features = pd.read_table(path + "features.tsv.gz", header=None)
matrix = mmread(path + "matrix.mtx.gz").T.tocsr()   # flip to cells x genes

# %% Combine into one object
adata = sc.AnnData(matrix.astype("float32"))
adata.obs_names = barcodes[0].astype(str).to_numpy()
adata.var_names = features[1].astype(str).to_numpy()   # column 1 = gene symbols
adata.var_names_make_unique()
print(adata)

# %% Quality control
adata.var["mt"] = adata.var_names.str.upper().str.startswith("MT-")
sc.pp.calculate_qc_metrics(adata, qc_vars=["mt"], inplace=True,
                           percent_top=None, log1p=False)

qc_cols = ["n_genes_by_counts", "total_counts", "pct_counts_mt"]
fig, axes = plt.subplots(1, 3, figsize=(12, 4))
for ax, col in zip(axes, qc_cols):
    sns.violinplot(y=adata.obs[col], ax=ax)
    ax.set_title(col)
plt.tight_layout()
plt.show()

# %% Filter (adjust these cutoffs after looking at the plots)
sc.pp.filter_cells(adata, min_genes=200)
sc.pp.filter_genes(adata, min_cells=3)
keep = (adata.obs["n_genes_by_counts"] < 6000) & (adata.obs["pct_counts_mt"] < 20)
adata = adata[keep].copy()
print(adata)