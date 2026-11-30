# Student Record and Academic Management System — Unit 1

**Computational Thinking and Basic Programming**

A console-based, menu-driven prototype that stores student records, searches them, and calculates average marks and grades. The emphasis of this unit is **logical reasoning**: the program was designed through problem analysis, algorithms, flowcharts and pseudocode *before* any Python was written.

- **Author:** Khushi Pansare (Roll No. 48)
- **Language:** Python 3.8+ (no external libraries)

## Features
| # | Feature | Description |
|---|---------|-------------|
| 1 | Add student | Roll no., name, department, semester, 3 subject marks, attendance |
| 2 | Display all students | Tabular list with average and grade |
| 3 | Search student | Look up by roll number and show full details |
| 4 | Average & grade | Average of 3 subjects and letter grade |
| 5 | Exit | Ends the program cleanly |

Input validation: marks and attendance must be 0–100, semester 1–8, roll number must be unique and non-empty.

## Grading scale
| Average | Grade |
|---------|-------|
| 90–100 | A+ |
| 80–89.99 | A |
| 70–79.99 | B |
| 60–69.99 | C |
| 50–59.99 | D |
| below 50 | F |

## Run
```bash
python src/student_records.py
```

## Run the tests
```bash
python -m unittest discover -s tests -v
```

## Repository structure
```
.
├── README.md
├── src/student_records.py          # menu-driven prototype
├── tests/test_student_records.py   # unit tests (average, grade boundaries, search)
├── docs/
│   ├── 01_problem_statement.md
│   ├── 02_requirement_analysis.md
│   ├── 03_algorithms.md
│   ├── 04_flowcharts.md            # Mermaid diagrams (render on GitHub)
│   ├── 05_pseudocode.md
│   ├── 06_testing_report.md
│   └── 07_learning_reflection.md
└── screenshots/                    # PNG screenshots + raw text output
```

## Development workflow
`Problem understanding → Requirements → Algorithm → Flowchart → Pseudocode → Python → Testing → Documentation`

## Screenshots
![Add and display](screenshots/01_add_and_display.png)
![Validation](screenshots/02_input_validation.png)
![Search, average, exit](screenshots/03_search_average_exit.png)
