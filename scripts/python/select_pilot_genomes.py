
import csv
import random
from collections import defaultdict
from pathlib import Path

SOURCE = Path("data/processed/klebsiella_qc_candidates.csv")
OUTPUT = Path("data/processed/resistomex_pilot_30.csv")

SEED = 20261203

COUNTRIES = [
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

random.seed(SEED)

with SOURCE.open(newline="") as f:
    rows = list(csv.DictReader(f))


def valid(value):
    return bool(value and value.strip().lower() not in {
        "missing", "not collected", "not applicable",
        "unknown", "na", "n/a"
    })


def get_year(value):
    if not valid(value):
        return None
    year = value.strip()[:4]
    return int(year) if year.isdigit() else None


def get_country(value):
    return value.split(":")[0].strip()


# Restrict to eligible human-associated genomes.
eligible = []

for row in rows:
    if row["host"].strip().lower() != "homo sapiens":
        continue

    if not all(valid(row[field]) for field in [
        "geographic_location",
        "collection_date",
        "isolation_source",
        "biosample_accession",
    ]):
        continue

    row_year = get_year(row["collection_date"])
    if row_year is None:
        continue

    row_country = get_country(row["geographic_location"])

    if row_country in COUNTRIES:
        eligible.append(row)


# Organize candidates by country and collection period.
groups = defaultdict(list)

for row in eligible:
    year = get_year(row["collection_date"])

    for period, (start, end) in PERIODS.items():
        if start <= year <= end:
            groups[(get_country(row["geographic_location"]), period)].append(row)
            break


selected = []
used_biosamples = set()

for country in COUNTRIES:
    country_selected = []

    # Randomize candidates within each period.
    for period in PERIODS:
        candidates = [
            row for row in groups[(country, period)]
            if row["biosample_accession"] not in used_biosamples
        ]
        random.shuffle(candidates)

        if candidates:
            chosen = candidates[0]
            country_selected.append(chosen)
            used_biosamples.add(chosen["biosample_accession"])

        if len(country_selected) == 3:
            break

    # If fewer than three periods were available, fill remaining slots
    # from other eligible years in that country.
    if len(country_selected) < 3:
        remaining = [
            row for row in eligible
            if get_country(row["geographic_location"]) == country
            and row["biosample_accession"] not in used_biosamples
        ]
        random.shuffle(remaining)

        for row in remaining:
            country_selected.append(row)
            used_biosamples.add(row["biosample_accession"])

            if len(country_selected) == 3:
                break

    if len(country_selected) != 3:
        raise ValueError(
            f"{country}: Could not select 3 unique BioSamples."
        )

    selected.extend(country_selected)


# Export selected genomes.
if len(selected) != 30:
    raise ValueError(f"Expected 30 genomes, selected {len(selected)}.")

OUTPUT.parent.mkdir(parents=True, exist_ok=True)

with OUTPUT.open("w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=selected[0].keys())
    writer.writeheader()
    writer.writerows(selected)

print("===== RESISTOMEX PILOT SELECTION =====")
print(f"Selected genomes: {len(selected)}")
print(f"Unique BioSamples: {len(used_biosamples)}")
print(f"Random seed: {SEED}")

for row in selected:
    print(
        row["accession"],
        "|",
        get_country(row["geographic_location"]),
        "|",
        row["collection_date"],
        "|",
        row["isolation_source"],
    )

print(f"\nSaved: {OUTPUT}")
