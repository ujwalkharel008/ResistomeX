import csv
from collections import defaultdict
from pathlib import Path

metadata_file = "data/processed/resistomex_pilot_30.csv"
amr_file = "results/tables/resistomex_amrfinder_all.tsv"
output_dir = Path("results/tables")
output_dir.mkdir(exist_ok=True)

# Load genome metadata
metadata = {}

with open(metadata_file, newline="") as f:
    for row in csv.DictReader(f):
        country = row["geographic_location"].split(":")[0].strip()
        metadata[row["accession"]] = {
            "country": country,
            "collection_date": row["collection_date"],
            "isolation_source": row["isolation_source"]
        }

# Collect AMR findings, counting each determinant once per genome
genome_determinants = defaultdict(set)
genome_classes = defaultdict(set)
genome_records = defaultdict(int)
genome_mutations = defaultdict(set)
country_determinants = defaultdict(set)
country_classes = defaultdict(set)

with open(amr_file, newline="") as f:
    for row in csv.DictReader(f, delimiter="\t"):
        if row["Type"] != "AMR":
            continue

        accession = row["Genome accession"]
        symbol = row["Element symbol"]
        drug_class = row["Class"]

        genome_determinants[accession].add(symbol)
        genome_records[accession] += 1

        if drug_class and drug_class != "NA":
            genome_classes[accession].add(drug_class)

        if row["Subtype"] in ("POINT", "POINT_DISRUPT"):
            genome_mutations[accession].add(symbol)

        country = metadata[accession]["country"]
        country_determinants[(country, symbol)].add(accession)

        if drug_class and drug_class != "NA":
            country_classes[(country, drug_class)].add(accession)

# Genome-level summary
with open(output_dir / "genome_amr_summary.tsv", "w", newline="") as f:
    writer = csv.writer(f, delimiter="\t")
    writer.writerow([
        "Accession", "Country", "Collection date",
        "Isolation source", "Unique AMR determinants",
        "AMR detection records", "Unique point mutations"
    ])

    for accession in sorted(metadata):
        m = metadata[accession]
        writer.writerow([
            accession, m["country"], m["collection_date"],
            m["isolation_source"],
            len(genome_determinants[accession]),
            genome_records[accession],
            len(genome_mutations[accession])
        ])

# Country-level class summary
country_sizes = defaultdict(int)
for accession, m in metadata.items():
    country_sizes[m["country"]] += 1

with open(output_dir / "country_amr_class_summary.tsv", "w", newline="") as f:
    writer = csv.writer(f, delimiter="\t")
    writer.writerow([
        "Country", "AMR class", "Genomes detected",
        "Genomes sampled", "Percentage"
    ])

    for (country, drug_class), accessions in sorted(country_classes.items()):
        n = len(accessions)
        total = country_sizes[country]
        writer.writerow([
            country, drug_class, n, total, round(n / total * 100, 1)
        ])

# Country-level determinant summary
with open(output_dir / "country_amr_determinant_summary.tsv", "w", newline="") as f:
    writer = csv.writer(f, delimiter="\t")
    writer.writerow([
        "Country", "Determinant", "Genomes detected",
        "Genomes sampled", "Percentage"
    ])

    for (country, symbol), accessions in sorted(country_determinants.items()):
        n = len(accessions)
        total = country_sizes[country]
        writer.writerow([
            country, symbol, n, total, round(n / total * 100, 1)
        ])

print("Analysis complete.")
print("Countries:", len(country_sizes))
print("Genomes:", len(metadata))
print("Output files:")
print("  genome_amr_summary.tsv")
print("  country_amr_class_summary.tsv")
print("  country_amr_determinant_summary.tsv")
