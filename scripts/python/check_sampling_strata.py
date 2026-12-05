
import csv
from collections import Counter
from pathlib import Path

SOURCE = Path("data/processed/klebsiella_qc_candidates.csv")

TARGET_COUNTRIES = [
    "China",
    "Taiwan",
    "USA",
    "Australia",
    "South Korea",
    "United Kingdom",
    "India",
    "Canada",
    "Thailand",
    "South Africa",
]

PERIODS = {
    "2013-2017": (2013, 2017),
    "2018-2021": (2018, 2021),
    "2022-2025": (2022, 2025),
}

def known(value):
    if not value:
        return False
    return value.strip().lower() not in {
        "missing", "not collected", "not applicable",
        "unknown", "na", "n/a"
    }

def get_country(value):
    return value.split(":")[0].strip()

def get_year(value):
    if not known(value):
        return None
    year = value.strip()[:4]
    return int(year) if year.isdigit() else None

with SOURCE.open(newline="") as f:
    rows = list(csv.DictReader(f))

counts = Counter()

for row in rows:
    if row["host"].strip().lower() != "homo sapiens":
        continue

    if not all(known(row[field]) for field in [
        "geographic_location",
        "collection_date",
        "isolation_source",
    ]):
        continue

    country = get_country(row["geographic_location"])
    year = get_year(row["collection_date"])

    if year is None:
        continue

    for period, (start, end) in PERIODS.items():
        if start <= year <= end:
            counts[(country, period)] += 1

print("===== COUNTRY × COLLECTION PERIOD =====")

for country in TARGET_COUNTRIES:
    print(f"\n{country}")
    for period in PERIODS:
        print(f"  {period}: {counts[(country, period)]}")

print("\n===== STRATA WITH INSUFFICIENT CANDIDATES =====")

for country in TARGET_COUNTRIES:
    for period in PERIODS:
        if counts[(country, period)] == 0:
            print(f"{country}: {period} has no eligible genomes")
