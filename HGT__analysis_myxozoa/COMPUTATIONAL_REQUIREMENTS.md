# Computational Requirements & Environment Setup

To ensure full reproducibility of the automated pipeline and address previous parameter-related issues, please adhere strictly to the following computational environment and settings.

## 1. Hardware Recommendations
- **RAM:** Minimum 16 GB (32 GB recommended for BEAST2 MCMC runs).
- **CPU:** Multi-core processor (4+ cores recommended for parallel BLAST searches).
- **Storage:** At least 10 GB of free space for databases and temporary XML/FASTA files.
- **OS:** Linux (Ubuntu 20.04/22.04) or macOS. (Windows users are advised to use WSL2).

## 2. Software Dependencies
The pipeline relies on the following core tools. We highly recommend using the provided `environment.yml` file with Conda to install them seamlessly:
- **Python:** 3.9.x
- **NCBI BLAST+:** v2.13.0 or higher (`makeblastdb`, `blastp`)
- **BEAST2:** v2.7.5 (with BEAUti for XML generation validation)
- **Salmon:** For genomic coverage estimation (as clarified in Table S4).

## 3. Critical Pipeline Parameters (MUST BE SET)
To replicate the exact results and tree topologies presented in the manuscript, the following parameters are **mandatory**:
- **Random Seed:** `1234` (Ensures identical bootstrap values and MCMC chain initialization).
- **BLAST E-value Threshold:** `1e-5` (Optimized for detecting distant fungal homologs).
- **BEAST2 Substitution Model:** `LG + Gamma` (4 categories) applied to **Protein** alignments (NOT nucleotide).
- **File Handling:** The updated Python scripts now use `append ('a')` mode to prevent data overwriting during iterative RBH checks.

## 4. How to Run
1. Install environment: `conda env create -f environment.yml`
2. Activate environment: `conda activate hgt_myxozoa_pipeline`
3. Prepare databases: `makeblastdb -in fungal_db.fasta -dbtype prot`
4. Execute pipeline: `python scripts/rbh_analysis.py`
5. Run BEAST2: `beast -threads 4 corrected_analysis.xml`

*Note: The XML files provided in the `/beast2_configs/` directory have been updated to include the strict clock model and calibration priors, resolving previous template inconsistencies.*