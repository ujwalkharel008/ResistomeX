import csv
from collections import defaultdict

source = "results/tables/resistomex_amrfinder_all.tsv"
output = "results/tables/amr_determinants_annotated.tsv"

groups = defaultdict(lambda: {
    "genomes": set(),
    "records": 0
})

with open(source, newline="") as f:
    for row in csv.DictReader(f, delimiter="\t"):
        if row["Type"] != "AMR":
            continue

        key = (
            row["Element symbol"],
            row["Subtype"],
            row["Class"],
            row["Subclass"],
            row["Method"],
            row["Scope"]
        )

        groups[key]["genomes"].add(row["Genome accession"])
        groups[key]["records"] += 1

with open(output, "w", newline="") as f:
    writer = csv.writer(f, delimiter="\t")
    writer.writerow([
        "Element", "Subtype", "Class", "Subclass",
        "Method", "Scope", "Genome count",
        "Percentage", "Detection records"
    ])

    for key, data in sorted(
        groups.items(),
        key=lambda x: len(x[1]["genomes"]),
        reverse=True
    ):
        writer.writerow([
            *key,
            len(data["genomes"]),
            round(len(data["genomes"]) / 30 * 100, 1),
            data["records"]
        ])

print("Annotated AMR table:", output)
print("Annotated determinant entries:", len(groups))
