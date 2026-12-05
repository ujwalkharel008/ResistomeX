import csv
from collections import defaultdict
from pathlib import Path

metadata_file = "data/processed/resistomex_pilot_30.csv"
amr_file = "results/tables/resistomex_amrfinder_all.tsv"
out = Path("results/tables")
out.mkdir(exist_ok=True)

metadata = {}
with open(metadata_file, newline="") as f:
    for r in csv.DictReader(f):
        country = r["geographic_location"].split(":")[0].strip()
        metadata[r["accession"]] = country

countries = sorted(set(metadata.values()))
classes = defaultdict(set)
country_classes = defaultdict(set)

with open(amr_file, newline="") as f:
    for r in csv.DictReader(f, delimiter="\t"):
        if r["Type"] != "AMR":
            continue
        cls = r["Class"]
        accession = r["Genome accession"]
        if cls and cls != "NA":
            classes[cls].add(accession)
            country_classes[(metadata[accession], cls)].add(accession)

with open(out / "corrected_amr_class_frequency.tsv", "w", newline="") as f:
    w = csv.writer(f, delimiter="\t")
    w.writerow(["Class", "Genomes detected", "Total genomes", "Percentage"])
    for cls, hits in sorted(classes.items(), key=lambda x: -len(x[1])):
        w.writerow([cls, len(hits), 30, round(len(hits)/30*100, 1)])

with open(out / "corrected_country_amr_class.tsv", "w", newline="") as f:
    w = csv.writer(f, delimiter="\t")
    w.writerow(["Country", "Class", "Genomes detected", "Total genomes", "Percentage"])
    for country in countries:
        for cls in sorted(classes):
            n = len(country_classes[(country, cls)])
            w.writerow([country, cls, n, 3, round(n/3*100, 1)])

print("Corrected summaries created.")
print("\nOverall class frequencies:")
for cls, hits in sorted(classes.items(), key=lambda x: -len(x[1])):
    print(f"{cls:45} {len(hits)}/30 ({len(hits)/30*100:.1f}%)")
