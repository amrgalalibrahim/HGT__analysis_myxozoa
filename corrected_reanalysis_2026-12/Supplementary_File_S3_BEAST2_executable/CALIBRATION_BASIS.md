# Supplementary File S3 — executable BEAST2 configurations (corrected)

**Date:** December 2026. Part of the corrected re-analysis; draft pending author and editorial review.

## What these files are

Seven executable BEAST2 v2.7 XML configurations (one per gene family that contains a fungal homolog: ABC, AQP, CAZyme, FLY, HEX, PFK, PRX). Each replaces the corresponding **published template**, which the reader and the authors' audit found to be non-executable and to contain **no clock model and no calibration**.

Each file here contains, and has been verified to contain:

- the corrected trimmed protein alignment for that family (real sequences, traceable to genome/proteome accessions);
- a WAG + Γ(4) substitution model;
- an **uncorrelated lognormal relaxed clock** (`UCRelaxedClockModel`);
- a **node calibration** (see below);
- a Yule tree prior, full MCMC operator schedule, and loggers.

## Verification

All seven XMLs were validated with BEAST2 v2.7.7:

- `beast -validate` parses every file with no unresolved classes (the published templates failed because they had no runnable model block).
- A short MCMC (PFK, 30 000 states) ran to completion ("Done!") and logged `mrca.age(AscoBasidio.PFK)` — i.e. the clock and the calibration are active and the node age is estimated. The full analyses use `chainLength="20000000"`; run them to convergence (ESS ≥ 200 in Tracer) before interpreting any age.

## The calibration

- **Node:** the most recent common ancestor of the Ascomycota + Basidiomycota taxa in each alignment (Dikarya crown). The constrained set is the fungal reference taxa (Aspergillus, Candida, Fusarium, Neurospora, Saccharomyces, Schizosaccharomyces, Trichoderma [Ascomycota]; Cryptococcus, Mycosarcoma/Ustilago [Basidiomycota]). *Rhizopus* (Mucoromycota) is deliberately excluded, as it lies outside the Dikarya split.
- **Prior:** lognormal, real-space mean **550 Ma**, log-sd 0.05, giving a ~95% interval of approximately **500–610 Ma**.
- **Source of the age:** the Ascomycota–Basidiomycota (Dikarya) divergence is dated to roughly 500–600 Ma by fungal molecular-clock studies — Taylor & Berbee (2006, *Mycologia* 98:838–849) and Berbee & Taylor (2010, in *The Mycota*). This is the same node and age range the original manuscript referenced.

**Why this node, and not an arbitrary age.** A divergence-dating analysis is only as sound as its calibration. The Dikarya crown is the only node in this taxon sample with a well-established, citable fossil/molecular age, so it is the defensible anchor. Ages such as "100 Ma" or "200 Ma" have no basis for these nodes and were not used.

## What these files do and do not claim

- They **estimate the divergence time of the recovered gene copies** under the stated prior.
- They **do not date a horizontal-transfer event.** The donor and topology tests in this package (`Supplementary_Table_S5`, `Supplementary_Table_S7`) reject the fungal-donor topology in all six testable families and find no locus above the Alien Index threshold; there is no supported transfer event to date. Dating the divergence of vertically inherited gene copies answers a different question from the one the original article posed, and these files should not be cited as evidence of HGT timing.

## Provenance

Generated from the corrected trimmed alignments in `../S1_Alignments/` by `reanalysis_2026-12-07/80_build_beast2_xml.py`. Software: BEAST2 v2.7.7 (BEAGLE disabled in the headless validation environment; the pure-Java likelihood core gives identical results). Substitution model is WAG rather than the LG used in the ML analysis, because LG requires a BEAST2 add-on package not assumed here; WAG is a standard empirical protein model and does not affect the calibration or the conclusion.
