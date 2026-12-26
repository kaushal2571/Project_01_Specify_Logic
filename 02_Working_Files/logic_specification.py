import csv
from pathlib import Path

# 1. Set up file paths
project_folder = Path(__file__).resolve().parent.parent
input_file = project_folder / "01_Original_Data" / "practice-data.csv"
output_folder = project_folder / "03_Truth_Table"
output_file = output_folder / "truth_table.csv"
output_folder.mkdir(parents=True, exist_ok=True)

# 2. Define the controller logic
def controller_logic(reset, enable, input_a, input_b):
    output = (1 - reset) & enable & input_a & input_b
    return output


# 3. Check column names and read the CSV
expected_columns = ["case_id", "reset", "enable", "input_a", "input_b", "expected_output"]
results = []
passed = 0
failed = 0
with open(input_file, "r", newline="") as file:
    reader = csv.DictReader(file)
    if reader.fieldnames != expected_columns:
        raise ValueError("Input CSV columns do not match the specification.")
    row_number = 2  # Data starts on row 2 (row 1 is the header)
    for row in reader:
        reset_text = row["reset"].strip()
        enable_text = row["enable"].strip()
        a_text = row["input_a"].strip()
        b_text = row["input_b"].strip()
        expected_text = row["expected_output"].strip()


        if reset_text not in ("0", "1"):
            raise ValueError(f"Invalid reset at CSV row {row_number}: {reset_text!r}")
        if enable_text not in ("0", "1"):
            raise ValueError(f"Invalid enable at CSV row {row_number}: {enable_text!r}")
        if a_text not in ("0", "1"):
            raise ValueError(f"Invalid input_a at CSV row {row_number}: {a_text!r}")
        if b_text not in ("0", "1"):
            raise ValueError(f"Invalid input_b at CSV row {row_number}: {b_text!r}")
        if expected_text not in ("0", "1"):
            raise ValueError(f"Invalid expected_output at row {row_number}")

        reset = int(reset_text)
        enable = int(enable_text)
        input_a = int(a_text)
        input_b = int(b_text)
        expected = int(expected_text)

        # Calculate the output
        calculated = controller_logic(reset, enable, input_a, input_b)
        if expected == calculated:
            status = "PASS"
            passed = passed + 1
        else:
            status = "FAIL"
            failed = failed + 1

        # Save this row result
        results.append({
            "case_id": row["case_id"],
            "reset": reset,
            "enable": enable,
            "input_a": input_a,
            "input_b": input_b,
            "expected_output": expected,
            "calculated_output": calculated,
            "status": status
        })
        row_number = row_number + 1


# 4. Save the truth table to a new CSV
output_columns = expected_columns + ["calculated_output", "status"]

with open(output_file, "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=output_columns)
    writer.writeheader()
    writer.writerows(results)


# 5. Print 
print("")
print("PROJECT 01: LOGIC SPECIFICATION")
print("--------------------------------")
print("Total cases :", len(results))
print("Passed      :", passed)
print("Failed      :", failed)
print("")
print("Case-wise results:")

for result in results:
    print(
        f'{result["case_id"]}: '
        f'Expected={result["expected_output"]}, '
        f'Calculated={result["calculated_output"]}, '
        f'Status={result["status"]}'
    )
print("")
print("Truth table saved at:")
print(output_file)
print("")
if failed == 0:
    print("All supplied cases match the logic.")
else:
    print("Some cases do not match the logic.")