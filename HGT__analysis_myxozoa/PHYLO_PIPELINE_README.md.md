# Phylogenetic Analysis Pipeline for HGT Study

## Overview

This pipeline generates **16 phylogenetic files** for the study:
- **8 BEAST2 XML files** (Bayesian inference with molecular clock)
- **8 IQ-TREE command files** (Maximum Likelihood with ModelFinder)

**Study:** Horizontal Gene Transfer from Fungi to Myxozoa  
**DOI:** 10.1007/s00239-026-10363-y

## Protein Families Analyzed

| # | Family | BEAST2 File | IQ-TREE Script |
|---|--------|-------------|----------------|
| 1 | FLYWCH | `FLYWCH.xml` | `FLYWCH_run_iqtree.sh` |
| 2 | Aquaporin | `Aquaporin.xml` | `Aquaporin_run_iqtree.sh` |
| 3 | Hexokinase | `Hexokinase.xml` | `Hexokinase_run_iqtree.sh` |
| 4 | Phosphofructokinase | `Phosphofructokinase.xml` | `Phosphofructokinase_run_iqtree.sh` |
| 5 | CAZyme_GH | `CAZyme_GH.xml` | `CAZyme_GH_run_iqtree.sh` |
| 6 | Peroxiredoxin | `Peroxiredoxin.xml` | `Peroxiredoxin_run_iqtree.sh` |
| 7 | Serpin | `Serpin.xml` | `Serpin_run_iqtree.sh` |
| 8 | ABC_E1 | `ABC_E1.xml` | `ABC_E1_run_iqtree.sh` |

## Prerequisites

### Software
- Python 3.8+ with Biopython
- BEAST2 v2.7+
- IQ-TREE v2.0+

### Installation
```bash
# Install Python dependencies
pip install biopython

# Install BEAST2 (Ubuntu/Debian)
sudo apt-get install beast2-mcmc

# Install IQ-TREE
conda install -c bioconda iqtree