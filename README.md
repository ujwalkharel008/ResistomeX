# ResistomeX
### A pilot genomic analysis of antimicrobial resistance determinants in *Klebsiella pneumoniae*

## Project overview

ResistomeX is a reproducible bioinformatics pilot investigating antimicrobial resistance (AMR)-associated genomic determinants in publicly available *Klebsiella pneumoniae* genomes.

**Research question:** What AMR-associated genomic determinants are detected in a selected collection of *K. pneumoniae* genomes, and how do detection patterns vary across the selected genomes?

## Pilot dataset

| Feature | Description |
|---|---|
| Organism | *Klebsiella pneumoniae* |
| NCBI Taxonomy ID | 573 |
| Selected genomes | 30 |
| Geographic locations | 10 |
| Genomes per location | 3 |
| AMR detection | AMRFinderPlus 4.2.7 |

## Workflow

1. Retrieve genome metadata from NCBI.
2. Screen candidate assemblies using genome-quality criteria.
3. Select genomes with eligible host and collection metadata.
4. Select 30 genomes across ten geographic locations.
5. Download genome, protein, and GFF files.
6. Detect AMR-associated determinants using AMRFinderPlus.
7. Integrate genomic results with metadata.
8. Generate descriptive analyses and figures using Python and R.

## Genome-quality criteria

- Genome length: 4.8–6.5 Mb
- Contig count: no more than 10
- Contig N50: at least 4 Mb
- Unique BioSample for selected genomes

These are project-defined screening thresholds, not universal standards.

## Key results

Across 30 genomes, AMRFinderPlus generated:

- 1,382 total detection records
- 640 AMR-classified records
- 663 stress-classified records
- 79 virulence-classified records
- 120 unique AMR determinant symbols

Unique AMR determinant counts ranged from 5 to 37 per genome.

These findings describe genomic annotations, not phenotypic antimicrobial susceptibility.

## Figures

**Most frequently detected AMR determinants**

![Top AMR determinants](results/figures/top15_amr_determinants.png)

**Country-level descriptive comparison**

![Country-level comparison](results/figures/country_amr_comparison.png)

## Repository structure

```text
resistomex/
├── data/
│   ├── metadata/
│   ├── processed/
│   └── raw/
├── docs/
├── logs/
├── reports/
├── results/
│   ├── amrfinder/
│   ├── figures/
│   └── tables/
├── scripts/
│   ├── python/
│   └── R/
└── README.md
```

## Software

- NCBI Datasets CLI 18.42.0
- AMRFinderPlus 4.2.7
- AMRFinderPlus database 2026-10-29.1
- BLAST+ 2.17.0+
- Python 3.11.18
- R 4.6.1

## Reproducibility

The pilot selection used random seed `20261203`.

Python processing scripts are in `scripts/python/`; R analysis scripts are in `scripts/R/`. Processed tables and AMRFinderPlus outputs are retained in `results/`.

See `reports/ResistomeX_Pilot_Report.md` for the detailed methodology, results, interpretation, and limitations.

## Limitations

- Small exploratory sample of 30 genomes.
- Equal geographic sampling does not represent the underlying distribution of available genomes.
- Public database submissions have geographic and temporal biases.
- Metadata completeness and consistency vary.
- No phenotypic susceptibility data were analyzed.
- Detection of a gene or mutation does not independently establish clinical resistance.
- Intrinsic and chromosomal determinants require careful interpretation.

Country-level results are descriptive observations, not national AMR prevalence estimates.

## Future directions

- Expand the number and geographic diversity of genomes.
- Incorporate phenotypic antimicrobial susceptibility data.
- Explore sequence types and clinically relevant resistance determinants.
- Extend the workflow to additional bacterial pathogens.

## Author

Bioinformatics pilot project demonstrating bacterial genomics, microbiology, genome-quality assessment, AMR detection, data processing, and reproducible analysis.