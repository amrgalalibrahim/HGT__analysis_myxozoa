# Genome-grounded re-analysis of putative fungal-to-Myxozoa HGT — traceable sequences and provenance

**Article:** Ibrahim, A. G. A. & Adriano, E. A. (2026) *Horizontal Gene Transfer from Fungi to Myxozoa: Genomic Evidence and Evolutionary Implications.* *Journal of Molecular Evolution*, doi:10.1007/s00239-026-10363-y.

**Prepared:** 7 December 2026. This document reports a **fresh, independent re-run** of the full homology-and-phylogeny pipeline, built from the genome assemblies and reference proteomes, with every sequence traceable to a public accession. It answers the reviewer's query: *the sequences in the alignments could not be matched in NCBI or traced to the source data, for both the myxozoan and the fungal sequences.*

---

## 1. What was done, and why it is traceable

The published Supplementary File S1 alignments could not be traced because their myxozoan and fungal records were synthetic nucleotide strings, not sequences drawn from the named genomes (established in the Nov 2026 audit). This re-run does not attempt to recover those strings. It **rebuilds the analysis from the source genomes**, so that every sequence used has a documented origin.

**Inputs (all public, all on file):**

- **7 myxozoan genome assemblies** (GenBank): *Ceratomyxa* sp. 58-BR2022 (GCA_040939075.1), *Ceratonova shasta* (GCA_918559645.1), *Ellipsomyxa* sp. 70-BR2022 (GCA_040938985.1), *Henneguya salminicola* (GCA_009887335.1), *Myxobolus squamalis* (GCA_010108815.2), *Myxobolus* sp. r MT-2024 (GCA_041296195.1), *Sphaeromyxa zaharoni* (GCA_001455285.1).
- **10 fungal + 8 metazoan reference proteomes** (RefSeq/GenBank), each identified by its GCF/GCA accession.

**Pipeline (identical methodology to the September 2026 package; fresh toolchain):**

1. `makeblastdb` protein DBs (18 proteomes) and nucleotide DBs (7 genomes).
2. Family query sets built from annotated members across the fungal proteomes (CAZyme 612, ABC 98, HEX 34, PRX 29, PFK 13, AQP 7); serpin (SRP, 156) and FLYWCH (FLY, 33) have **no annotated fungal member**, so their queries are metazoan-sourced — itself a result.
3. **tBLASTn** family queries vs each myxozoan genome (e-value ≤ 1e-5).
4. **Candidate loci**: HSPs clustered by contig and strand (≤ 50 kb span), highest-scoring cluster retained, subject segments concatenated in query order → conceptual translation with INSDC contig + coordinates + strand.
5. **Donor test (Alien Index)**: each candidate blastp'd against all 18 proteomes; AI = (ln E_bestFungal − ln E_bestMetazoan)/ln E_bestFungal.
6. **MAFFT** L-INS-i (`--localpair --maxiterate 1000`) + **trimAl** `automated1` (pytrimal 0.8.5).
7. **IQ-TREE** ML, ModelFinder (`-m MFP`), 1000 ultrafast bootstrap + 1000 SH-aLRT.
8. **Constrained searches** (vertical vs fungal-HGT) + **AU/KH/SH/WKH/WSH/ELW** topology tests, 10 000 RELL resamples.

**Toolchain (this run):** BLAST+ 2.17, MAFFT 7.526, trimAl 1.5.1 (pytrimal 0.8.5), IQ-TREE 3.1.4, Biopython 1.88, seqkit 2.14 — installed fresh in a Linux (WSL2 Ubuntu) environment. September used BLAST+ 2.12, MAFFT 7.505, IQ-TREE 2.0.7; the result is unchanged across tool versions.

---

## 2. Every sequence is now traceable

- **Myxozoan sequences (43 loci):** each is a conceptual translation of a tBLASTn locus with its assembly accession, **INSDC contig accession**, nucleotide start/end, strand, HSP count, best identity and best e-value — recorded in `Supplementary_Table_S6_Taxon_Homology_Metadata.tsv` (43 rows). Example: ABC *Henneguya salminicola* → `SGJC01001310.1`, 3796 bp, 1121 aa.
- **Fungal and metazoan sequences:** each is the best blastp ortholog in a named reference proteome (GCF/GCA accession in the proteome filename), so each resolves to a specific public protein record.
- **Alignments (`S1_Alignments/`):** raw homologs, MAFFT-aligned, trimAl-trimmed per family. QC confirms **0 nucleotide-only records** in any family (the published S1 had 17 of 25 per file). Every record is a 20-letter protein.

This directly resolves the reviewer's point: the sequences are now matchable and traceable because they are drawn from, and documented against, the deposited genomes and proteomes.

---

## 3. Result — the data do not support HGT (unchanged from September, now independently reproduced)

**Alien Index (`Supplementary_Table_S7`):**

- 43 candidate loci; **39 have a metazoan best hit**.
- **Maximum Alien Index = 0.08**; the HGT threshold is 0.45. **Zero loci reach it.**
- SRP (6 loci) and FLY (3 loci) have **no fungal homolog** (best fungal E > 1e-3).

**Topology tests (`Supplementary_Table_S5`), per family — Tree 2 = vertical, Tree 3 = fungal-HGT:**

| Family | Model | ΔlnL (fungal-HGT) | AU *p* (fungal-HGT) | fungal-HGT rejected? | AU *p* (vertical) | vertical rejected? |
|---|---|---:|---:|:--:|---:|:--:|
| CAZyme | LG+R3 | 402.9 | 1.2 × 10⁻⁵ | **YES** | 2.6 × 10⁻¹⁷⁰ | yes |
| PFK | LG+G4 | 128.5 | 3.4 × 10⁻⁶ | **YES** | 0.28 | no |
| HEX | LG+I+G4 | 80.8 | 6.8 × 10⁻⁴ | **YES** | 0.24 | no |
| ABC | LG+F+I+G4 | 88.4 | 3.9 × 10⁻⁴ | **YES** | 0.39 | no |
| AQP | LG+G4 | 182.0 | 1.5 × 10⁻⁴³ | **YES** | 0.0062 | yes |
| PRX | WAG+G4 | 36.6 | 4.2 × 10⁻³ | **YES** | 2.6 × 10⁻⁵⁰ | yes |

- **The fungal-donor topology is rejected by the AU test in all six testable families.**
- The **vertical-inheritance topology is not rejected** in PFK, HEX and ABC. In CAZyme, AQP and PRX both strict constraints are rejected: the unconstrained ML tree places the myxozoan copies with Metazoa, not Fungi, and the family is affected by long-branch/paralogy noise (consistent with the September LBA diagnostics).
- SRP and FLY are untestable (no fungal homologue to place).

**Conclusion:** across all eight families, no candidate locus reaches even a weak donor-affinity threshold, and wherever a topology test is possible the fungal-donor hypothesis is statistically rejected. The genome-grounded data do not support fungal-to-myxozoan horizontal gene transfer.

---

## 4. Files (in `RESULTS/`)

| File | Contents |
|---|---|
| `Supplementary_Table_S6_Taxon_Homology_Metadata.tsv` | 43 myxozoan loci: assembly, INSDC contig, coords, strand, identity, e-value |
| `Supplementary_Table_S7_Reciprocal_BLAST_AlienIndex.tsv` | donor test per locus: best fungal vs best metazoan, AI, verdict |
| `Supplementary_Table_S5_Topology_Tests.tsv` | AU/vertical vs fungal-HGT per family |
| `HEADLINE_SUMMARY.json` | machine-readable headline numbers |
| `candidate_provenance.json` | full HSP-level provenance for every locus |
| `S1_Alignments/` | raw + aligned (MAFFT) + trimmed (trimAl) per family, all real protein |
| `S2_Phylogenies/` | IQ-TREE `.iqtree`, `.treefile`, `.contree`, topology-test outputs |
| `MANIFEST.sha256` | SHA-256 of every file |

*Every number above is re-derivable from these files. The pipeline scripts are in `reanalysis_2026-12-07/` (`10_stage_and_discover.sh`, `20_build_homologs.py`, `30_phylogeny.sh`) and mirror the September command record.*
