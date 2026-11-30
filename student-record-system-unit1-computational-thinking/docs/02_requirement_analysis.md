# 2. Requirement Analysis

## Functional Requirements
| ID | Requirement |
|----|-------------|
| FR1 | Add student information (roll no., name, department, semester, marks, attendance) |
| FR2 | Display all student records |
| FR3 | Search a student by roll number |
| FR4 | Calculate average marks |
| FR5 | Display grades from the average |
| FR6 | Exit the application |

## Non-Functional Requirements
| ID | Requirement | How it is met |
|----|-------------|---------------|
| NFR1 | Simplicity | Plain console menu, single file, no libraries |
| NFR2 | Ease of use | Numbered menu, clear prompts and messages |
| NFR3 | Accuracy | Average computed from validated marks; grade thresholds tested at boundaries |
| NFR4 | Reliability | Invalid input is re-prompted; the program never crashes on bad entries |

## Inputs and Outputs
- **Inputs:** menu choice, roll number, name, department, semester, 3 marks, attendance
- **Outputs:** confirmation messages, record table, full student details, average, grade

## Assumptions
- Three subjects per student (Mathematics, Science, English).
- Records live in memory for the duration of the run.
- Roll numbers are unique text values.
