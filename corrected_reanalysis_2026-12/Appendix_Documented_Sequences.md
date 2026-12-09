# Appendix — Documented candidate sequences with genomic provenance

**Article:** Ibrahim, A. G. A. & Adriano, E. A. (2026) *Horizontal Gene Transfer from Fungi to Myxozoa.* *Journal of Molecular Evolution*, doi:10.1007/s00239-026-10363-y.
**Prepared:** 7 December 2026 (genome-grounded re-analysis).

This appendix documents, for every candidate locus used in the re-analysis, the **original genomic source**: the GenBank assembly accession, the INSDC contig accession within it, the nucleotide start and end coordinates, and the strand. These coordinates are not labels; they resolve directly to public sequence, and the DNA they define is supplied here.

## How to read the table

- **Taxon / Assembly** — the myxozoan species and its GenBank genome assembly accession.
- **INSDC contig** — the specific deposited nucleotide record within that assembly.
- **Start / End** — inclusive 1-based coordinates on the contig (plus-strand numbering).
- **Strand** — `+` or `−`; minus-strand loci are reverse-complemented in the DNA FASTA.
- **DNA length** — length of the extracted locus in base pairs.
- **AA length** — length of the conceptual translation (the tBLASTn-defined homology region).
- **% identity / E-value** — best HSP identity and e-value to the family query set.

Because none of the seven myxozoan assemblies carries a gene annotation, each "protein" is a **conceptual translation** of a tBLASTn homology region, not a curated CDS. The genomic coordinates are therefore the authoritative record: the exact nucleotides can always be re-pulled from the named contig.

## Companion machine-readable files (in the same folder)

- `candidate_loci.gff3` — a GFF3 (43 `match_region` features) giving contig, source, type, start, end, strand and attributes (assembly, organism, identity, e-value) for every locus. Load it against the matching assembly in any genome browser.
- `candidate_loci_DNA.fasta` — the extracted DNA for all 43 loci, oriented to the coding strand, header `Family_Taxon assembly:contig:start-end(strand)`.
- `Appendix_Documented_Sequences.tsv` — the table below, tab-separated.

## The 43 documented candidate loci

| # | Family | Taxon | Assembly | INSDC contig | Start | End | Strand | DNA (bp) | AA | % id | E-value |
|--:|---|---|---|---|--:|--:|:-:|--:|--:|--:|--:|
| 1 | ABC transporter | *Ceratomyxa* sp. | GCA_040939075.1 | JBDJAM010001138.1 | 3540 | 4314 | + | 775 | 134 | 66.7 | 1.6e-14 |
| 2 | ABC transporter | *Ceratonova shasta* | GCA_918559645.1 | CAKKLC010001626.1 | 55447 | 58205 | − | 2759 | 863 | 49.8 | 1.3e-126 |
| 3 | ABC transporter | *Ellipsomyxa* sp. | GCA_040938985.1 | JBDJAP010000056.1 | 603359 | 607408 | − | 4050 | 1350 | 34.3 | 0.0 |
| 4 | ABC transporter | *Henneguya salminicola* | GCA_009887335.1 | SGJC01001310.1 | 5074 | 8870 | + | 3797 | 1121 | 46.7 | 0.0 |
| 5 | ABC transporter | *Myxobolus* sp. MT-2024 | GCA_041296195.1 | JBFCCO010000319.1 | 30548 | 60441 | − | 29894 | 1179 | 64.2 | 2.3e-168 |
| 6 | ABC transporter | *Myxobolus squamalis* | GCA_010108815.2 | QWKW01000349.1 | 1909 | 5529 | + | 3621 | 1201 | 43.0 | 2.7e-155 |
| 7 | ABC transporter | *Sphaeromyxa zaharoni* | GCA_001455285.1 | LDMZ01067393.1 | 5160 | 8524 | + | 3365 | 901 | 52.2 | 0.0 |
| 8 | Aquaporin | *Ellipsomyxa* sp. | GCA_040938985.1 | JBDJAP010000016.1 | 1013518 | 1014202 | + | 685 | 69 | 56.5 | 1.0e-38 |
| 9 | Aquaporin | *Myxobolus* sp. MT-2024 | GCA_041296195.1 | JBFCCO010000485.1 | 264597 | 265376 | + | 780 | 185 | 49.0 | 2.4e-18 |
| 10 | Aquaporin | *Myxobolus squamalis* | GCA_010108815.2 | QWKW01009326.1 | 459 | 1216 | + | 758 | 185 | 38.6 | 8.1e-29 |
| 11 | Aquaporin | *Sphaeromyxa zaharoni* | GCA_001455285.1 | LDMZ01042366.1 | 3011 | 10969 | + | 7959 | 198 | 52.0 | 2.9e-18 |
| 12 | CAZyme (GH) | *Ceratonova shasta* | GCA_918559645.1 | CAKKLC010010706.1 | 30815 | 32949 | − | 2135 | 703 | 54.4 | 0.0 |
| 13 | CAZyme (GH) | *Ellipsomyxa* sp. | GCA_040938985.1 | JBDJAP010000033.1 | 71720 | 78571 | − | 6852 | 2272 | 48.8 | 0.0 |
| 14 | CAZyme (GH) | *Henneguya salminicola* | GCA_009887335.1 | SGJC01000517.1 | 1182 | 7744 | + | 6563 | 2150 | 51.7 | 0.0 |
| 15 | CAZyme (GH) | *Myxobolus* sp. MT-2024 | GCA_041296195.1 | JBFCCO010000748.1 | 372227 | 411489 | + | 39263 | 934 | 56.8 | 1.2e-48 |
| 16 | CAZyme (GH) | *Myxobolus squamalis* | GCA_010108815.2 | QWKW01000123.1 | 1738 | 8165 | + | 6428 | 736 | 52.0 | 2.5e-104 |
| 17 | CAZyme (GH) | *Sphaeromyxa zaharoni* | GCA_001455285.1 | LDMZ01058201.1 | 16 | 6231 | + | 6216 | 2072 | 43.8 | 0.0 |
| 18 | FLYWCH | *Myxobolus* sp. MT-2024 | GCA_041296195.1 | JBFCCO010000280.1 | 242345 | 257216 | + | 14872 | 445 | 32.1 | 1.4e-12 |
| 19 | FLYWCH | *Myxobolus squamalis* | GCA_010108815.2 | QWKW01000003.1 | 39152 | 39334 | − | 183 | 61 | 45.2 | 3.0e-12 |
| 20 | FLYWCH | *Sphaeromyxa zaharoni* | GCA_001455285.1 | LDMZ01004788.1 | 198 | 431 | − | 234 | 358 | 36.2 | 8.6e-11 |
| 21 | Hexokinase | *Ceratonova shasta* | GCA_918559645.1 | CAKKLC010006524.1 | 2559 | 3851 | − | 1293 | 431 | 34.1 | 1.6e-71 |
| 22 | Hexokinase | *Ellipsomyxa* sp. | GCA_040938985.1 | JBDJAP010000059.1 | 179167 | 180440 | − | 1274 | 400 | 35.8 | 7.8e-57 |
| 23 | Hexokinase | *Henneguya salminicola* | GCA_009887335.1 | SGJC01001455.1 | 4667 | 5962 | − | 1296 | 432 | 36.4 | 5.4e-74 |
| 24 | Hexokinase | *Myxobolus* sp. MT-2024 | GCA_041296195.1 | JBFCCO010000874.1 | 785768 | 807954 | − | 22187 | 436 | 32.7 | 1.3e-68 |
| 25 | Hexokinase | *Myxobolus squamalis* | GCA_010108815.2 | QWKW01002519.1 | 991 | 2145 | − | 1155 | 385 | 38.5 | 2.2e-74 |
| 26 | Hexokinase | *Sphaeromyxa zaharoni* | GCA_001455285.1 | LDMZ01015066.1 | 15928 | 17229 | − | 1302 | 434 | 33.1 | 1.4e-67 |
| 27 | 6-phosphofructokinase | *Ceratonova shasta* | GCA_918559645.1 | CAKKLC010006915.1 | 59621 | 61984 | − | 2364 | 331 | 57.1 | 5.0e-109 |
| 28 | 6-phosphofructokinase | *Ellipsomyxa* sp. | GCA_040938985.1 | JBDJAP010000072.1 | 143103 | 145376 | + | 2274 | 757 | 38.1 | 1.6e-157 |
| 29 | 6-phosphofructokinase | *Henneguya salminicola* | GCA_009887335.1 | SGJC01003633.1 | 798 | 3056 | − | 2259 | 315 | 40.1 | 1.1e-173 |
| 30 | 6-phosphofructokinase | *Myxobolus* sp. MT-2024 | GCA_041296195.1 | JBFCCO010000099.1 | 378246 | 380282 | − | 2037 | 602 | 39.8 | 2.1e-151 |
| 31 | 6-phosphofructokinase | *Myxobolus squamalis* | GCA_010108815.2 | QWKW01000653.1 | 2100 | 4189 | − | 2090 | 639 | 53.3 | 3.1e-115 |
| 32 | 6-phosphofructokinase | *Sphaeromyxa zaharoni* | GCA_001455285.1 | LDMZ01059256.1 | 1751 | 3694 | − | 1944 | 602 | 76.9 | 6.7e-51 |
| 33 | Peroxiredoxin | *Ellipsomyxa* sp. | GCA_040938985.1 | JBDJAP010000048.1 | 169090 | 169704 | − | 615 | 204 | 49.0 | 8.5e-63 |
| 34 | Peroxiredoxin | *Henneguya salminicola* | GCA_009887335.1 | SGJC01003823.1 | 4227 | 6434 | − | 2208 | 162 | 54.5 | 1.0e-20 |
| 35 | Peroxiredoxin | *Myxobolus* sp. MT-2024 | GCA_041296195.1 | JBFCCO010000970.1 | 82275 | 133928 | + | 51654 | 183 | 40.8 | 6.8e-40 |
| 36 | Peroxiredoxin | *Myxobolus squamalis* | GCA_010108815.2 | QWKW01000042.1 | 11428 | 11953 | − | 526 | 64 | 46.9 | 1.7e-34 |
| 37 | Peroxiredoxin | *Sphaeromyxa zaharoni* | GCA_001455285.1 | LDMZ01066006.1 | 1905 | 16500 | + | 14596 | 157 | 41.4 | 1.9e-40 |
| 38 | Serpin | *Ceratonova shasta* | GCA_918559645.1 | CAKKLC010002024.1 | 5993 | 13411 | + | 7419 | 373 | 29.6 | 2.6e-39 |
| 39 | Serpin | *Ellipsomyxa* sp. | GCA_040938985.1 | JBDJAP010000040.1 | 3088055 | 3089093 | − | 1039 | 320 | 31.1 | 2.5e-27 |
| 40 | Serpin | *Henneguya salminicola* | GCA_009887335.1 | SGJC01004365.1 | 420 | 1551 | − | 1132 | 325 | 34.5 | 4.0e-24 |
| 41 | Serpin | *Myxobolus* sp. MT-2024 | GCA_041296195.1 | JBFCCO010000345.1 | 186673 | 299124 | + | 112452 | 368 | 37.3 | 2.0e-29 |
| 42 | Serpin | *Myxobolus squamalis* | GCA_010108815.2 | QWKW01010901.1 | 4 | 1062 | + | 1059 | 296 | 40.0 | 1.5e-25 |
| 43 | Serpin | *Sphaeromyxa zaharoni* | GCA_001455285.1 | LDMZ01001022.1 | 4825 | 5787 | + | 963 | 321 | 26.5 | 6.3e-32 |

## Two honest caveats

- **Conceptual translations, not annotated genes.** The AA length is the homology region recovered by tBLASTn; a few loci span large genomic intervals (e.g. the *Myxobolus* sp. MT-2024 serpin spans 112 kb while translating to 368 aa) because HSPs for that family cluster across a wide region on the contig. The DNA extracted here is the full genomic interval start→end; it will contain introns and intervening sequence, not a spliced CDS. For a spliced coding sequence a gene-prediction/splice step would be needed, which these unannotated assemblies do not provide.
- **These are candidate homology loci, not transfer events.** Documenting them establishes that the sequences are real and traceable (which the published S1 strings were not). It does **not** make them horizontally transferred: the donor test gives a maximum Alien Index of 0.08 (threshold 0.45) and the fungal-donor topology is rejected by the AU test in all six testable families.

*All coordinates and DNA are re-derivable: the GFF3 and FASTA were produced on 7 December 2026 directly from the assemblies, and a minus-strand locus (PFK, Sphaeromyxa) was independently re-extracted and matched byte-for-byte.*
