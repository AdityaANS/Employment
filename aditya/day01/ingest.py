import csv
from datetime import date
from pathlib import Path
import json

csv_path = Path("day01/docs.csv")

with open(csv_path, newline="") as f:
    reader = csv.DictReader(f)
    rows = list(reader)          # <- this line is what defines "rows"


clean = []
skipped = 0

for row in rows:
    if row["title"] == "":
        skipped += 1
        continue
    

    try:
        doc = {
            "id": int(row["id"]),
            "title": row["title"],
            "category": row["category"],
            "pages": int(row["pages"]),
            "uploaded_at": date.fromisoformat(row["uploaded_at"]),
            "uploader": row["uploader"],
        }
        if doc["pages"] == 0:
                skipped += 1
                continue
    except ValueError:
        skipped += 1
        continue

    clean.append(doc)

for doc in clean:
    doc["uploaded_at"] = doc["uploaded_at"].isoformat()

out_dir = Path("day01/out")
out_dir.mkdir(exist_ok=True)          # create the folder if it doesn't exist

with open(out_dir / "docs.json", "w") as f:
    json.dump(clean, f, indent=2)

counts = {}
for doc in clean:
    cat = doc["category"]
    if cat not in counts:
        counts[cat] = 1
    else:
        counts[cat] += 1

summary = {"total_docs": len(clean), "skipped": skipped, "by_category": counts}

with open(out_dir / "summary.json", "w") as f:
    json.dump(summary, f, indent=2)

print(f"summary: {summary}")