import csv
import json
from pathlib import Path

SOURCE = Path("data/metadata/klebsiella_summary.jsonl")
OUTPUT_JSONL = Path("data/processed/klebsiella_candidates.jsonl")
OUTPUT_CSV = Path("data/processed/klebsiella_candidates.csv")

FIELDS = [
    "accession",
    "organism_name",
    "assembly_level",
    "assembly_status",
    "assembly_name",
    "release_date",
    "submitter",
    "refseq_category",
    "bioproject_accession",
    "biosample_accession",
    "collection_date",
    "geographic_location",
    "isolation_source",
    "host",
    "strain",
    "total_sequence_length",
    "number_of_contigs",
    "contig_n50",
    "number_of_scaffolds",
    "scaffold_n50",
]

def extract_attributes(biosample):
    return {
        item.get("name"): item.get("value")
        for item in biosample.get("attributes", [])
        if item.get("name")
    }

candidates = []
seen_biosamples = set()

with SOURCE.open() as source, OUTPUT_JSONL.open("w") as json_out:
    for line in source:
        record = json.loads(line)

        accession = record.get("accession", "")
        assembly = record.get("assembly_info", {})
        level = assembly.get("assembly_level")
        status = assembly.get("assembly_status")

        if not (
            accession.startswith("GCF_")
            and status == "current"
            and level in {"Complete Genome", "Chromosome"}
        ):
            continue

        biosample = assembly.get("biosample", {})
        attributes = extract_attributes(biosample)
        stats = record.get("assembly_stats", {})
        organism = record.get("organism", {})

        biosample_id = biosample.get("accession")

        row = {
            "accession": accession,
            "organism_name": organism.get("organism_name"),
            "assembly_level": level,
            "assembly_status": status,
            "assembly_name": assembly.get("assembly_name"),
            "release_date": assembly.get("release_date"),
            "submitter": assembly.get("submitter"),
            "refseq_category": assembly.get("refseq_category"),
            "bioproject_accession": assembly.get("bioproject_accession"),
            "biosample_accession": biosample_id,
            "collection_date": attributes.get("collection_date"),
            "geographic_location": attributes.get("geo_loc_name"),
            "isolation_source": attributes.get("isolation_source"),
            "host": attributes.get("host"),
            "strain": organism.get("infraspecific_names", {}).get("strain"),
            "total_sequence_length": stats.get("total_sequence_length"),
            "number_of_contigs": stats.get("number_of_contigs"),
            "contig_n50": stats.get("contig_n50"),
            "number_of_scaffolds": stats.get("number_of_scaffolds"),
            "scaffold_n50": stats.get("scaffold_n50"),
        }

        candidates.append(row)
        json_out.write(json.dumps(record) + "\n")

with OUTPUT_CSV.open("w", newline="") as csv_out:
    writer = csv.DictWriter(csv_out, fieldnames=FIELDS)
    writer.writeheader()
    writer.writerows(candidates)

print("===== CANDIDATE EXPORT =====")
print(f"Candidate assemblies: {len(candidates):,}")
print(f"Unique BioSamples: {len({r['biosample_accession'] for r in candidates if r['biosample_accession']}):,}")
print(f"JSONL output: {OUTPUT_JSONL}")
print(f"CSV output: {OUTPUT_CSV}")

print("\n===== SELECTED FIELD COMPLETENESS =====")
for field in FIELDS:
    present = sum(
        row.get(field) not in (None, "")
        for row in candidates
    )
    print(f"{field:25} {present:>5,}/{len(candidates):,} ({present/len(candidates):.1%})")
