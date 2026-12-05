import csv
from collections import Counter
from pathlib import Path
from statistics import median

file = Path("data/processed/klebsiella_candidates.csv")

with file.open(newline="") as f:
    rows = list(csv.DictReader(f))

def top_counts(values, n=15):
    counts = Counter(v for v in values if v)
    for value, count in counts.most_common(n):
        print(f"  {value[:55]:55} {count:>6,}")

def numeric_stats(field):
    values = [
        int(r[field]) for r in rows
        if r.get(field, "").isdigit()
    ]
    if not values:
        print(f"{field}: no numeric values")
        return

    values.sort()
    print(
        f"{field}: n={len(values):,}, "
        f"min={values[0]:,}, "
        f"median={median(values):,.0f}, "
        f"max={values[-1]:,}"
    )

print("\n===== CANDIDATE POPULATION =====")
print(f"Total assemblies: {len(rows):,}")

print("\n===== ASSEMBLY LEVEL =====")
top_counts(r["assembly_level"] for r in rows)

print("\n===== GEOGRAPHIC DISTRIBUTION =====")
countries = []
for r in rows:
    location = r["geographic_location"]
    if location:
        countries.append(location.split(":")[0].strip())
top_counts(countries, 20)

print("\n===== COLLECTION YEAR =====")
years = []
for r in rows:
    date = r["collection_date"]
    if date and date[:4].isdigit():
        years.append(date[:4])
top_counts(years, 20)

print("\n===== ISOLATION SOURCE =====")
top_counts(r["isolation_source"] for r in rows)

print("\n===== HOST =====")
top_counts(r["host"] for r in rows)

print("\n===== GENOME METRICS =====")
for field in [
    "total_sequence_length",
    "number_of_contigs",
    "contig_n50",
    "number_of_scaffolds",
    "scaffold_n50",
]:
    numeric_stats(field)

print("\n===== REPEATED BIOSAMPLES =====")
biosamples = Counter(
    r["biosample_accession"]
    for r in rows
    if r["biosample_accession"]
)
duplicates = [(k, v) for k, v in biosamples.items() if v > 1]
print(f"Repeated BioSamples: {len(duplicates)}")
for accession, count in duplicates:
    print(f"  {accession}: {count} assemblies")

print("\n===== MISSING COLLECTION METADATA =====")
for field in [
    "collection_date",
    "geographic_location",
    "isolation_source",
    "host",
]:
    missing = sum(not r[field] for r in rows)
    print(f"{field}: {missing:,} missing ({missing/len(rows):.1%})")
