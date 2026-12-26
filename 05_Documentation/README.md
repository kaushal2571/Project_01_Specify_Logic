
# Project 01 – Specify Logic

## 1. Project Overview

This project develops a digital logic specification
using the supplied fictional practice dataset.

The main objective is to identify the Boolean logic,
generate a truth table, and validate the expected outputs.

## 2. Logic Function

The output is HIGH only when:

- reset = 0
- enable = 1
- input_a = 1
- input_b = 1

Boolean expression:

Y = NOT(reset) AND enable AND input_a AND input_b

## 3. Project Structure

- 01_Original_Data: Original CSV input files.
- 02_Working_Files: Python implementation and verification.
- 03_Truth_Table: Generated truth table and verification report.
- 04_Validation: Validation results.
- 05_Documentation: Project documentation.
- 06_Evidence: Screenshots and test evidence.

## 4. Software Requirements

- Windows 11
- Python 3
- Visual Studio Code

No external Python libraries are required.

## 5. How to Run

Open PowerShell in the project root directory.

Run the logic implementation:

python 02_Working_Files/logic_specification.py

Run validation:

python 02_Working_Files/validation.py

Run independent verification:

python 02_Working_Files/verify_truth_table.py

## 6. Verification Results

Logic implementation:
16 PASS, 0 FAIL

Validation:
3 PASS, 0 FAIL

Independent truth-table verification:
16 unique combinations found.
0 missing combinations.
0 duplicate combinations.
0 output errors.

## 7. Clock and Reset

Refer to design_assumptions.md.

The supplied dataset does not specify clock timing
or whether reset is synchronous or asynchronous.

## 8. Limitations

- The project uses fictional practice data.
- No physical hardware implementation is included.
- No clock timing analysis is performed.
- The logic is modelled as combinational logic.

## 9. Reproducibility

The original CSV files are preserved separately.
Python scripts can be executed again to reproduce
the generated outputs and verification results.
