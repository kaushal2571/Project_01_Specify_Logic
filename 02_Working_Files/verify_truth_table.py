import csv
from pathlib import Path
from itertools import product
PROJECT_DIR = Path(__file__).resolve().parent.parent
INPUT_FILE = PROJECT_DIR / "01_Original_Data" / "practice-data.csv"
OUTPUT_FILE = PROJECT_DIR / "03_Truth_Table" / "verification_report.txt"

with open(INPUT_FILE, "r", newline="") as file:
    rows = list(csv.DictReader(file))

all_combinations = set(product([0, 1], repeat=4))
found_combinations = []
errors = []

for row in rows:
    reset, enable, a, b = int(row["reset"]), int(row["enable"]), int(row["input_a"]), int(row["input_b"])
    combination = (reset, enable, a, b)
    found_combinations.append(combination)
    expected = 1 if combination == (0, 1, 1, 1) else 0
    actual = int(row["expected_output"])
    if actual != expected:
        errors.append(f"{row['case_id']}: Expected {expected}, found {actual}")

found_set = set(found_combinations)
missing = all_combinations - found_set
duplicates = len(found_combinations) - len(found_set)

report = [
    "INDEPENDENT TRUTH TABLE VERIFICATION",
    "------------------------------------",
    f"Total CSV rows: {len(rows)}",
    f"Possible combinations: {len(all_combinations)}",
    f"Unique combinations found: {len(found_set)}",
    f"Missing combinations: {len(missing)}",
    f"Duplicate combinations: {duplicates}",
    f"Output errors: {len(errors)}",
]

if missing:
    report.append(f"Missing: {sorted(missing)}")
if errors:
    report.append("Output errors:")
    report.extend(errors)

if len(rows) == 16 and found_set == all_combinations and duplicates == 0 and len(errors) == 0:
    report.append("\nFINAL RESULT: PASS")
else:
    report.append("\nFINAL RESULT: FAIL")

OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)
OUTPUT_FILE.write_text("\n".join(report), encoding="utf-8")
print("\n".join(report))
print(f"\nReport saved at: {OUTPUT_FILE}")