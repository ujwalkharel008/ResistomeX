
import csv
from pathlib import Path
from collections import Counter

SOURCE = Path("data/processed/klebsiella_qc_candidates.csv")

with SOURCE.open(newline="") as f:
    rows = list(csv.DictReader(f))


def known(value):
    if not value:
        return False

    return value.strip().lower() not in {
        "missing",
        "not collected",
        "not applicable",
        "na",
        "n/a",
        "unknown",
    }


def valid_year(value):
    if not known(value):
        return False

    return len(value.strip()) >= 4 and value.strip()[:4].isdigit()


def country(value):
    return value.split(":")[0].strip()


human = [
    r for r in rows
    if r["host"].strip().lower() == "homo sapiens"
]

known_location = [
    r for r in human
    if known(r["geographic_location"])
]

known_year = [
    r for r in known_location
    if valid_year(r["collection_date"])
]

known_source = [
    r for r in known_year
    if known(r["isolation_source"])
]

print("===== ELIGIBILITY FUNNEL =====")
print(f"QC-passing genomes: {len(rows):,}")
print(f"Human host: {len(human):,}")
print(f"Human + known location: {len(known_location):,}")
print(f"Human + location + year: {len(known_year):,}")
print(f"All four criteria: {len(known_source):,}")

print("\n===== ELIGIBLE GEOGRAPHIC COVERAGE =====")
countries = Counter(
    country(r["geographic_location"])
    for r in known_source
)

print(f"Distinct countries/locations: {len(countries)}")
for name, count in countries.most_common(20):
    print(f"{name}: {count:,}")

print("\n===== ELIGIBLE COLLECTION YEARS =====")
years = Counter(
    r["collection_date"].strip()[:4]
    for r in known_source
)

for year, count in sorted(years.items()):
    print(f"{year}: {count:,}")

print("\n===== ELIGIBLE ISOLATION SOURCES =====")
sources = Counter(
    r["isolation_source"].strip()
    for r in known_source
)

for name, count in sources.most_common(15):
    print(f"{name}: {count:,}")
