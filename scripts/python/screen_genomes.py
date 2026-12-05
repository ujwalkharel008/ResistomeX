import csv
from collections import Counter
from pathlib import Path

SOURCE = Path("data/processed/klebsiella_candidates.csv")

with SOURCE.open(newline="") as f:
    rows = list(csv.DictReader(f))

def number(row, field):
    try:
        return int(row[field])
    except (ValueError, TypeError):
        return None

def assess(row):
    length = number(row, "total_sequence_length")
    contigs = number(row, "number_of_contigs")
    n50 = number(row, "contig_n50")

    checks = {
        "genome_length": length is not None and 4_800_000 <= length <= 6_500_000,
        "contig_count": contigs is not None and contigs <= 10,
        "contig_n50": n50 is not None and n50 >= 4_000_000,
        "unique_biosample": bool(row["biosample_accession"]),
    }

    return all(checks.values()), checks

results = []
failure_counts = Counter()

for row in rows:
    passed, checks = assess(row)

    for criterion, success in checks.items():
        if not success:
            failure_counts[criterion] += 1

    results.append((row, passed, checks))

passed_rows = [r for r, passed, _ in results if passed]

# Resolve any repeated BioSamples by retaining the assembly
# with the highest N50, then the lowest contig count.
selected = {}

for row in passed_rows:
    sample = row["biosample_accession"]
    rank = (
        number(row, "contig_n50") or 0,
        -(number(row, "number_of_contigs") or 999999),
        row["release_date"] or "",
    )

    if sample not in selected or rank > selected[sample][0]:
        selected[sample] = (rank, row)

final_candidates = [item[1] for item in selected.values()]

output = Path("data/processed/klebsiella_qc_candidates.csv")

with output.open("w", newline="") as f:
    writer = csv.DictWriter(f, fieldnames=rows[0].keys())
    writer.writeheader()
    writer.writerows(final_candidates)

print("\n===== GENOME QUALITY SCREEN =====")
print(f"Initial candidate assemblies: {len(rows):,}")

for criterion, count in failure_counts.items():
    print(f"Failed {criterion}: {count:,}")

print(f"\nPassed all criteria: {len(passed_rows):,}")
print(f"Unique BioSamples after screening: {len(final_candidates):,}")

print("\n===== PASSED ASSEMBLY LEVELS =====")
levels = Counter(r["assembly_level"] for r in final_candidates)
for level, count in levels.items():
    print(f"{level}: {count:,}")

print("\n===== OUTPUT =====")
print(output)
