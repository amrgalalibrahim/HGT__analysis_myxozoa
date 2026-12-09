# Correction notice

**Article:** Ibrahim, A. G. A. & Adriano, E. A. (2026) *Horizontal Gene Transfer from Fungi to Myxozoa: Genomic Evidence and Evolutionary Implications.* *Journal of Molecular Evolution*, doi:[10.1007/s00239-026-10363-y](https://doi.org/10.1007/s00239-026-10363-y).

**Date:** December 2026. **Status:** draft pending author and editorial review — not yet a formal published correction.

## Why this notice exists

Following a reader's reproducibility query forwarded by the editor, the authors re-examined the deposited supplementary material. The published supplementary files in `HGT__analysis_myxozoa/supplementary/` and the mirrored top-level `beast2_xml/` do **not** support the analyses or the horizontal-gene-transfer (HGT) conclusion reported in the article, for the reasons below. They are retained here **unaltered** for the integrity of the record; they are superseded by the corrected materials in `corrected_reanalysis_2026-12/`.

## What is wrong with the published supplementary files

- **Supplementary File S1 (alignments).** The myxozoan and fungal records are short nucleotide strings (A/C/G/T, ~200–330 nt) presented as amino-acid alignments. They do not match the genome assemblies they are attributed to (BLAST returns no hit), and they cannot be traced to any NCBI record.
- **Supplementary File S3 (BEAST2 XML).** The files declare themselves non-executable templates and contain no clock model and no calibration; no divergence-time estimate can be produced from them. The "~300 Ma" dating claim is therefore unsupported.
- **Supplementary File S4 (reciprocal BLAST script).** `reciprocal_best_hits.py` writes a placeholder sequence for every query, hard-codes the reciprocal result to `True`, and overwrites its output each loop iteration; it cannot perform the analysis it describes.
- **Tables S1, S3, S4.** Table S1 uses project-internal scaffold labels that resolve to no INSDC record; Table S3 misattributes a DNA-only dataset as RNA-seq; Table S4 reports pairwise correlations that cannot be computed from single-library species.

The earlier top-level README claimed these items had been corrected ("BEAST2 XML files corrected", "reciprocal BLAST script rewritten", "tables S1/S3/S4 corrected"). Those claims were not accurate; this notice supersedes them.

## What the corrected re-analysis contains

`corrected_reanalysis_2026-12/` holds a genome-grounded re-analysis built from the real GenBank assemblies and reference proteomes, with every sequence traceable to a public accession:

- `Supplementary_Table_S6_Taxon_Homology_Metadata.tsv` — 43 candidate loci, each with assembly accession, INSDC contig, coordinates, strand, identity and e-value.
- `candidate_loci.gff3` and `candidate_loci_DNA.fasta` — the genomic locus of every candidate and its extracted DNA.
- `S1_Alignments/` — rebuilt alignments (real protein; no nucleotide-only records).
- `S2_Phylogenies/` — IQ-TREE maximum-likelihood trees and topology-test outputs.
- `Supplementary_Table_S5_Topology_Tests.tsv`, `Supplementary_Table_S7_Reciprocal_BLAST_AlienIndex.tsv` — donor test and constrained-topology (AU) tests.
- `Traceability_Report_Fresh_Rerun.{md,docx,pdf}`, `Appendix_Documented_Sequences.{md,docx,pdf,tsv}`, `September_vs_Rerun_Sequence_Comparison.tsv`, `HEADLINE_SUMMARY.json`, `MANIFEST.sha256`.

## What the corrected analysis finds

The re-analysis does **not** support fungal-to-myxozoan HGT in any of the eight gene families:

- 43 candidate loci recovered; 39 have a metazoan best hit.
- Alien Index maximum **0.08** (donor threshold 0.45); **no locus** reaches it.
- The fungal-donor topology is rejected by the AU test in **all six testable families** (serpin and FLYWCH have no fungal homolog). The vertical-inheritance topology is not rejected in three (PFK, hexokinase, ABC); in CAZyme, aquaporin and peroxiredoxin both constrained topologies are rejected because the unconstrained tree places the myxozoan copies with Metazoa under long-branch/paralogy noise.

## Provenance of this re-analysis

The candidate loci are byte-for-byte identical to an earlier internal re-analysis (September 2026) and were independently reproduced on 7 December 2026 with a freshly installed toolchain (BLAST+ 2.17, MAFFT 7.526, trimAl 1.5.1, IQ-TREE 3.1.4). See `September_vs_Rerun_Sequence_Comparison.tsv`.

---

*This notice and the corrected materials are provided for the editor's and reader's review. The appropriate formal remedy (corrigendum, expression of concern, or retraction) is for the journal to decide.*
