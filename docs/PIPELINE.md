# ResistomeX Pilot — Reproducibility Guide

Run all commands from the repository root.

## 1. Environment setup

```bash
git clone https://github.com/ujwalkharel008/resistomex.git
cd resistomex
conda env create -f environment.yml
conda activate resistomex
amrfinder -u
```

The pilot used AMRFinderPlus 4.2.7 and database version 2026-10-29.1. Database updates may change results.

## 2. Retrieve NCBI metadata

NCBI Taxonomy ID: 573 (*Klebsiella pneumoniae*).

```bash
mkdir -p data/metadata
datasets summary genome taxon 573 --as-json-lines > data/metadata/klebsiella_summary.jsonl
```

## 3. Build and screen candidate genomes

```bash
python scripts/python/build_candidates.py
python scripts/python/screen_genomes.py
```

Project-specific screening criteria:
- Genome length: 4.8–6.5 Mb
- Contig count: 10 or fewer
- Contig N50: at least 4 Mb
- Non-empty BioSample accession
- One assembly retained per BioSample, prioritizing higher N50, fewer contigs, then later release date.

These are pilot-specific criteria, not universal assembly-quality standards.

## 4. Select pilot genomes

```bash
python scripts/python/select_pilot_genomes.py
```

The script uses random seed `20261203` and selects 30 human-associated genomes: three from each of ten geographic locations. Selection is based on metadata and quality screening, not AMR results.

## 5. Download genome files

```bash
datasets download genome accession \
  --inputfile data/metadata/pilot_accessions.txt \
  --include genome,protein,gff3 \
  --filename data/raw/ncbi/resistomex_pilot_30_full.zip

mkdir -p data/raw/ncbi/pilot_30_full
unzip data/raw/ncbi/resistomex_pilot_30_full.zip -d data/raw/ncbi/pilot_30_full
```

Each assembly directory should contain genomic FASTA, protein FASTA, and GFF annotation files.

## 6. Run AMRFinderPlus

```bash
mkdir -p results/amrfinder

find data/raw/ncbi/pilot_30_full/ncbi_dataset/data \
  -mindepth 2 -maxdepth 2 -type f -name "*_genomic.fna" \
  | sort \
  | while read genome; do
      accession=$(basename "$(dirname "$genome")")
      folder=$(dirname "$genome")

      amrfinder \
        --nucleotide "$genome" \
        --protein "$folder/protein.faa" \
        --gff "$folder/genomic.gff" \
        --organism Klebsiella_pneumoniae \
        --plus \
        --output "results/amrfinder/${accession}_amrfinder.tsv"
    done
```

Verify that 30 per-genome result files were generated.

## 7. Consolidate and summarize

```bash
python scripts/python/consolidate_amrfinder.py
python scripts/python/amr_summary.py
python scripts/python/country_amr_analysis.py
python scripts/python/correct_amr_frequency.py
```

Outputs are saved under `results/tables/`.

AMRFinderPlus reports AMR, stress, and virulence-associated findings. The summary scripts use records with `Type = AMR` for AMR analyses.

## 8. Generate R figures

Run from the repository root in R or RStudio:

```r
source("scripts/R/01_top_amr_determinants.R")
source("scripts/R/02_country_amr_comparison.R")
source("scripts/R/03_country_summary.R")
```

Figures are saved under `results/figures/`.

**Reproducibility note:** The top-determinant plotting script reads `results/tables/amr_determinant_frequency.tsv`. This input is included in the repository, but its generation is not yet automated by a dedicated committed script. The current figures can be regenerated from the included table.

## Limitations

- This is a purposively selected pilot of 30 genomes, not a representative global sample.
- Country comparisons are descriptive, not national prevalence estimates.
- Public database sampling and incomplete metadata may introduce bias.
- Some detected determinants may be intrinsic features of *K. pneumoniae*.
- Gene detection does not establish phenotypic antimicrobial resistance; genomic findings do not replace antimicrobial susceptibility testing.