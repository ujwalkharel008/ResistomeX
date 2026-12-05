
import csv
from collections import Counter
from pathlib import Path

SOURCE = Path("data/processed/klebsiella_qc_candidates.csv")

with SOURCE.open(newline="") as f:
    rows = list(csv.DictReader(f))

def country(value):
    if not value or value.lower() in {"missing", "not collected", "not applicable"}:
        return "Missing/unspecified"
    return value.split(":")[0].strip()

def collection_year(value):
    if not value or len(value) < 4 or not value[:4].isdigit():
        return "Unknown"
    return value[:4]

def category(value):
    if not value or value.lower() in {"missing", "not collected", "not applicable"}:
        return "Missing/unspecified"
    return value.strip()

def show_distribution(title, values, limit=15):
    print(f"\n===== {title} =====")
    counts = Counter(values)
    for label, count in counts.most_common(limit):
        print(f"{label}: {count:,}")

print(f"Total QC-passing assemblies: {len(rows):,}")
print(
    "Unique BioSamples:",
    len({r["biosample_accession"] for r in rows})
)

show_distribution(
    "GEOGRAPHIC DISTRIBUTION",
    [country(r["geographic_location"]) for r in rows]
)

show_distribution(
    "COLLECTION YEAR",
    [collection_year(r["collection_date"]) for r in rows]
)

show_distribution(
    "ISOLATION SOURCE",
    [category(r["isolation_source"]) for r in rows]
)

show_distribution(
    "HOST",
    [category(r["host"]) for r in rows]
)

show_distribution(
    "ASSEMBLY LEVEL",
    [r["assembly_level"] for r in rows]
)
