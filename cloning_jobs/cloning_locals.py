from .cloning_utils import calculate_file_hash
from constants import INPUT_DATA_DIR
import os
import csv
from datetime import datetime

MASTER_DATA_FILE = "master_data.csv"

master_hashes = set()

if os.path.exists(MASTER_DATA_FILE):
    with open(MASTER_DATA_FILE, newline="") as f:
        reader = csv.reader(f)
        rows = list(reader)

        if rows:
            start = 1 if any(
                "hash" in (cell or "").lower()
                for cell in rows[0]
            ) else 0

            for row in rows[start:]:
                if row:
                    master_hashes.add(row[4])   # file_hash column

new_rows = []
for pdf in INPUT_DATA_DIR.iterdir():

    if not pdf.is_file():
        continue

    file_hash = calculate_file_hash(pdf)

    if file_hash in master_hashes:
        print(f"{pdf.name} unchanged")
        continue

    print(f"{pdf.name} NEW")

    new_rows.append([
        pdf.stem,                    # doc_id
        pdf.name,                    # doc_name
        "pdf",                       # doc_type
        1,                           # version
        file_hash,
        datetime.now().isoformat()
    ])

if new_rows:

    file_exists = os.path.exists(MASTER_DATA_FILE)

    with open(
        MASTER_DATA_FILE,
        "a",
        newline=""
    ) as f:

        writer = csv.writer(f)

        if not file_exists or os.path.getsize(MASTER_DATA_FILE) == 0:

            writer.writerow([
                "doc_id",
                "doc_name",
                "doc_type",
                "version",
                "file_hash",
                "last_processed"
            ])

        writer.writerows(new_rows)