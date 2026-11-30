# 3. Algorithms

## A1. Add Student
1. Start.
2. Read roll number. If empty → show error, stop.
3. If the roll number already exists → show error, stop.
4. Read name (must not be empty), department and semester (1–8).
5. For each of the 3 subjects, repeat reading marks until 0 ≤ marks ≤ 100.
6. Read attendance until 0 ≤ attendance ≤ 100.
7. Append all values to the record lists.
8. Display "added successfully". Stop.

## A2. Search Student
1. Read roll number.
2. Set `index = -1`. For each stored roll number, if it equals the input, set `index` to its position and stop looping.
3. If `index = -1` → display "Student not found".
4. Otherwise display the record, average and grade.

## A3. Average Calculation
1. Set `total = 0`.
2. For each mark, add it to `total`.
3. `average = total / number_of_marks`.
4. Return `average`.

## A4. Grade Calculation
1. Receive `average`.
2. If ≥ 90 → A+; else if ≥ 80 → A; else if ≥ 70 → B; else if ≥ 60 → C; else if ≥ 50 → D; else F.
3. Return the grade.

## A5. Display Records
1. If there are no records → display "No records available" and stop.
2. Print the table heading.
3. For each student: calculate average, find grade, print one row.
4. Print the total number of students.

## A6. Menu and Exit
1. Set `running = True`.
2. While `running`: show the menu, read the choice.
3. Choice 1–4 → run the matching algorithm; choice 5 → display goodbye and set `running = False`; anything else → show "Invalid choice".
