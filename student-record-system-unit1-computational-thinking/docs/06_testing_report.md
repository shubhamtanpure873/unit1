# 6. Testing Report

Tests were run with `python -m unittest discover -s tests -v` (6 automated tests, all passing) plus manual runs of the console program (see `screenshots/`).

## 6.1 Dry-run test
Input marks 85, 92, 78 → total = 255 → average = 255 / 3 = **85.00** → 85 ≥ 80 and < 90 → grade **A**. The program output matches (screenshot 03).

## 6.2 Logical and boundary test cases
| ID | Test | Input | Expected | Result |
|----|------|-------|----------|--------|
| T1 | Average, simple | 80, 90, 100 | 90.0 | Pass |
| T2 | Average, all zero | 0, 0, 0 | 0 | Pass |
| T3 | Average, all full | 100, 100, 100 | 100 | Pass |
| T4 | Grade at 90 | 90 | A+ | Pass |
| T5 | Grade just below 90 | 89.99 | A | Pass |
| T6 | Grade at 80 / 79.99 | 80 / 79.99 | A / B | Pass |
| T7 | Grade at 70 / 69.99 | 70 / 69.99 | B / C | Pass |
| T8 | Grade at 60 / 59.99 | 60 / 59.99 | C / D | Pass |
| T9 | Grade at 50 / 49.99 | 50 / 49.99 | D / F | Pass |
| T10 | Grade at 0 and 100 | 0 / 100 | F / A+ | Pass |
| T11 | Search existing roll | "102" | index 1 | Pass |
| T12 | Search missing roll | "999" | -1 / "not found" | Pass |

## 6.3 Input validation (manual)
| ID | Test | Input | Expected | Result |
|----|------|-------|----------|--------|
| M1 | Non-numeric marks | `abc` | "valid number" message, re-prompt | Pass |
| M2 | Marks above range | `150` | range message, re-prompt | Pass |
| M3 | Negative marks | `-5` | range message, re-prompt | Pass |
| M4 | Boundary marks | `0` and `100` | accepted | Pass |
| M5 | Duplicate roll number | `101` twice | "already exists" | Pass |
| M6 | Invalid menu choice | `x` | "Invalid choice" | Pass |
| M7 | Display with no records | menu 2 first | "No records available" | Pass |
| M8 | Exit | `5` | goodbye, program ends | Pass |

## 6.4 Error prevention and correction
Typical defects for this kind of program, and the safeguard/test that covers each:
- **Grade boundary off-by-one** (`>` vs `>=`): guarded by tests T4–T10 at exact boundaries.
- **Crash on non-numeric marks** (`int("abc")`): prevented by the `read_number` helper that re-prompts (M1).
- **Duplicate roll numbers:** prevented by the `find_index` check (M5).
- *Add any bug you actually hit while developing, and how you fixed it, here.*

## 6.5 Output verification
Averages and grades were verified by hand for the sample students: Aarav Patil (85, 92, 78 → 85.00, A) and Diya Joshi (45, 52, 38 → 45.00, F).
