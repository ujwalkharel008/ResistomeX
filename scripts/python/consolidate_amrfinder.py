import csv
from pathlib import Path
from collections import Counter

input_dir = Path("results/amrfinder")
output_dir = Path("results/tables")
output_dir.mkdir(parents=True, exist_ok=True)

output_file = output_dir / "resistomex_amrfinder_all.tsv"

files = sorted(input_dir.glob("*_amrfinder.tsv"))
all_rows = []

for file in files:
    accession = file.name.replace("_amrfinder.tsv", "")

    with file.open(newline="") as f:
        reader = csv.DictReader(f, delimiter="\t")

        for row in reader:
            row["Genome accession"] = accession
            all_rows.append(row)

if not all_rows:
    raise SystemExit("No result records found.")

fieldnames = ["Genome accession"] + [
    name for name in all_rows[0] if name != "Genome accession"
]

with output_file.open("w", newline="") as f:
    writer = csv.DictWriter(
        f, fieldnames=fieldnames, delimiter="\t"
    )
    writer.writeheader()
    writer.writerows(all_rows)

print(f"Genomes processed: {len(files)}")
print(f"Total detection records: {len(all_rows)}")
print(f"Master table: {output_file}")

print("\nRecords by scope:")
for scope, count in Counter(
    row.get("Scope", "") for row in all_rows
).items():
    print(f"{scope}: {count}")

print("\nRecords by class:")
for category, count in Counter(
    row.get("Class", "") for row in all_rows
).most_common():
    print(f"{category}: {count}")
