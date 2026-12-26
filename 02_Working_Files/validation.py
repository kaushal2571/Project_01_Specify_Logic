import csv
from pathlib import Path
PROJECT_DIR = Path(__file__).resolve().parent.parent
OUTPUT_DIR = PROJECT_DIR / "04_Validation"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
OUTPUT_FILE = OUTPUT_DIR / "validation_results.csv"

def validate_and_calculate(reset, enable, a, b):
    signals = {"reset": reset, "enable": enable, "input_a": a, "input_b": b}
    for name, value in signals.items():
        if value is None or str(value).strip() == "":
            raise ValueError(f"{name} is missing")
        if str(value).strip() not in ("0", "1"):
            raise ValueError(f"{name} must be 0 or 1")
    return (1 - int(reset)) & int(enable) & int(a) & int(b)


tests = [
    {"test_id": "T01", "test_case": "Normal input", "inputs": (0, 1, 1, 1), "expected": "Output = 1"},
    {"test_id": "T02", "test_case": "Missing input", "inputs": (0, 1, "", 1), "expected": "Input rejected"},
    {"test_id": "T03", "test_case": "Constraint violation", "inputs": (0, 1, 2, 1), "expected": "Input rejected"},
]

results = []
passed = 0
failed = 0

for test in tests:
    reset, enable, a, b = test["inputs"]
    try:
        output = validate_and_calculate(reset, enable, a, b)
        observed = f"Output = {output}"
    except ValueError as error:
        observed = f"Input rejected: {error}"
    if test["expected"] == "Input rejected":
        is_pass = observed.startswith("Input rejected:")
    else:
        is_pass = observed == test["expected"]
    if is_pass:
        status = "PASS"
        passed += 1
    else:
        status = "FAIL"
        failed += 1
    results.append({
        "test_id": test["test_id"],
        "test_case": test["test_case"],
        "expected": test["expected"],
        "observed": observed,
        "pass_fail": status,
        "evidence": f'{test["test_id"]}_validation.txt',
    })
    print(f'{test["test_id"]}: {test["test_case"]} | {status} | {observed}')

fields = ["test_id", "test_case", "expected", "observed", "pass_fail", "evidence"]
with open(OUTPUT_FILE, "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=fields)
    writer.writeheader()
    writer.writerows(results)
print("\nVALIDATION SUMMARY\n------------------")
print(f"Total tests: {len(results)}\nPassed: {passed}\nFailed: {failed}")
print(f"\nResults saved at:\n{OUTPUT_FILE}")