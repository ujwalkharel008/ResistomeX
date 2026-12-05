# ResistomeX: Pilot Analysis of Antimicrobial Resistance Determinants in Klebsiella pneumoniae

## 1. Objective

To identify and describe antimicrobial resistance (AMR) determinants in a pilot collection of publicly available Klebsiella pneumoniae genome assemblies using AMRFinderPlus.

## 2. Methods

### Genome selection

Genome metadata were retrieved from NCBI Datasets for Klebsiella pneumoniae (NCBI Taxonomy ID: 573).

Candidate genomes were screened using project-defined quality criteria:
- Genome length: 4.8–6.5 Mb
- Contig count: no more than 10
- Contig N50: at least 4 Mb
- Unique BioSample per selected genome

Eligible genomes required human host information, geographic location, collection year, and isolation-source metadata.

Thirty genomes were selected from the quality-screened, metadata-eligible pool, comprising three genomes from each of ten geographic locations. Selection used a fixed random seed (20261203) and was independent of AMR detection results.

### AMR detection

AMRFinderPlus version 4.2.7 was used with the Klebsiella pneumoniae organism setting. Analysis included nucleotide sequences, protein sequences, and GFF annotations.

Only records classified by AMRFinderPlus as Type AMR were included in the AMR determinant summaries. Each determinant was counted once per genome.

### Analysis

R was used to generate descriptive summaries and figures. Python scripts were used for metadata processing, AMRFinderPlus output consolidation, and frequency calculations.

## 3. Results

Thirty genomes passed the selection workflow and were analyzed across ten locations.

AMRFinderPlus produced 1,382 total detection records:
- 640 records classified as AMR
- 663 classified as stress
- 79 classified as virulence

The 640 AMR records included both gene/allele detections and point mutations. A total of 120 unique AMR determinant symbols were identified across the pilot dataset.

AMRFinderPlus class annotations for beta-lactam, fosfomycin, and efflux-associated determinants were observed in all 30 genomes. Quinolone and aminoglycoside annotations were each observed in 27 genomes (90%). Class categories may overlap because individual genomes can contain multiple determinants.

The number of unique AMR determinants per genome varied from 5 to 37.

### Country-level descriptive summary

| Location | Genomes | Mean determinants | Minimum | Maximum |
|---|---:|---:|---:|---:|
| Australia | 3 | 17.3 | 5 | 33 |
| Canada | 3 | 27.0 | 22 | 37 |
| China | 3 | 10.7 | 5 | 18 |
| India | 3 | 15.0 | 5 | 22 |
| South Africa | 3 | 23.7 | 20 | 28 |
| South Korea | 3 | 19.7 | 16 | 22 |
| Taiwan | 3 | 25.0 | 23 | 26 |
| Thailand | 3 | 22.7 | 17 | 31 |
| United Kingdom | 3 | 17.7 | 15 | 19 |
| USA | 3 | 21.3 | 19 | 23 |

## 4. Interpretation

The pilot demonstrates variation in detected AMR determinant profiles among the selected genomes. Several AMR class annotations were widespread in this dataset.

These findings describe genomic annotations, not phenotypic antimicrobial susceptibility. Detection of a gene or mutation does not by itself establish clinical resistance. Some detected features, including intrinsic or chromosomal determinants, require careful biological interpretation.
Detection frequency should not be equated with acquired resistance. Some features, such as fosA and efflux-associated genes, may represent intrinsic or chromosomally encoded characteristics of K. pneumoniae. Their biological significance should be assessed in the context of gene function, genomic location, and established resistance mechanisms.

## 5. Limitations

- The dataset contains only 30 genomes and is not representative of national or global K. pneumoniae populations.
- Three genomes per location were selected deliberately; country-level comparisons are exploratory.
- Public genome submissions are subject to geographic, temporal, and institutional sampling biases.
- Metadata completeness and consistency varied.
- Isolation-source annotations may contain non-standard or ambiguous values.
- No phenotypic antimicrobial susceptibility results were included.
- AMRFinderPlus detections depend on database content, thresholds, and annotation quality.
- Equal sampling across locations was used to support descriptive comparisons, rather than to reflect the underlying geographic distribution of available NCBI assemblies.

## 6. Conclusion

This pilot established a reproducible workflow for retrieving, screening, selecting, and analyzing publicly available K. pneumoniae genomes. AMRFinderPlus identified a diverse set of AMR-associated genomic determinants across the 30 selected assemblies.

The project provides a foundation for a larger study incorporating more genomes, standardized metadata, and phenotypic susceptibility data.

## 7. Reproducibility

The analysis was conducted using:
- NCBI Datasets CLI 18.42.0
- AMRFinderPlus 4.2.7
- AMRFinderPlus database 2026-10-29.1
- Python 3.11.18
- R 4.6.1

Analysis scripts and generated tables and figures are organized within the ResistomeX project repository.
