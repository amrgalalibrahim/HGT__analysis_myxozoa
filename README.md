# HGT Analysis Pipeline: Myxozoa and Fungi

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.23375744.svg)](https://doi.org/10.5281/zenodo.23375744)
[![Publication](https://img.shields.io/badge/DOI-10.1007/s00239--026--10363--y-blue)](https://doi.org/10.1007/s00239-026-10363-y)

## 📖 Overview

This repository contains the corrected automated pipeline and supplementary data for the study:

**"Horizontal Gene Transfer from Fungi to Myxozoa: Genomic Evidence and Evolutionary Implications"**

Computational Infrastructure and Reproducibility: We performed all computational analyses on high-performance computing clusters with appropriate resource allocation for memory-intensive phylogenetic calculations. The analysis pipeline was implemented using a combination of custom scripts (Python 3.8, R 4.5.0, MAFFT v7.471, trimAl v1.4rev15, IQ-TREE v2.1.3, MrBayes v3.2.7, BEAST2 v2.6.3, Trimmomatic v0.39, Salmon v1.4.0, Trinity v2.11.0, HMMER v3.3.2, BlobTools v1.1.1, and Kraken2 v2.1.2. We maintained version control in GitHub and provided detailed documentation for all analytical steps. Specifically, the complete sequence of IQ-TREE v2.1.3, MrBayes v3.2.7, BEAST2 v2.6.3, and Salmon v1.4.0 commands—with all parameter settings—is documented (HGT_analysis_commands.sh). The computational reproducibility was ensured using containerized environments (Docker) and comprehensive logging of all parameter settings and software versions. Data management followed FAIR (Findable, Accessible, Interoperable, Reusable) principles, with all input data, intermediate results, and final outputs organized in a structured directory hierarchy with appropriate metadata. We implemented quality control checkpoints at each major analytical step, with automated validation of file formats, data integrity, and expected output characteristics. We provide all custom scripts and analysis pipelines to facilitate independent validation and reproduction of the analyses.

Use the Sequences: The fungal dataset comprised ten species: Aspergillus fumigatus (GCA_000002655.1), Candida albicans (GCA_000182965.3), Cryptococcus neoformans (GCA_000149245.3), Fusarium graminearum (GCA_000240135.3), Neurospora crassa (GCA_000182925.2), Rhizopus oryzae (GCA_000149305.2), Saccharomyces cerevisiae (GCA_000146045.2), Schizosaccharomyces pombe (GCA_000002945.2), Trichoderma reesei (GCA_000167675.2), and Ustilago maydis (GCA_000328475.2). The myxozoan dataset comprised seven species: Ceratomyxa sp. (GCA_040939075.1), Ceratonova shasta (GCA_918559645.1), Ellipsomyxa sp. (GCA_040938985.1), Henneguya salminicola (GCA_009887335.1), Myxobolus cerebralis (PRJNA182728), Myxobolus squamalis (GCA_010108815.2), and Sphaeromyxa zaharoni (GCA_001455285.1).

*Authors:* Amr G. A. Ibrahim, Edson A. Adriano  
*Published in:* Journal of Molecular Evolution (2026)  
*DOI:* [10.1007/s00239-026-10363-y](https://doi.org/10.1007/s00239-026-10363-y)

## ⚠️ Important Notice on Reproducibility

The core findings of this study were established through rigorous, step-by-step **manual curation and analysis over two years**. This automated pipeline was developed subsequently to facilitate community replication.

**As of December 2026**, this repository has been fully updated and corrected based on reader feedback:

✅ All BEAST2 XML files corrected (clock model + calibration priors added)  
✅ Reciprocal BLAST script rewritten with proper RBH logic  
✅ Supplementary tables S1, S3, S4 corrected  
✅ Computational environment fully documented  
✅ Random seed fixed at `1234` for reproducibility  

####

Support
For issues or questions:
GitHub Issues: https://github.com/amrgalalibrahim/HGT__analysis_myxozoa/issues


