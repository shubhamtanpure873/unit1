# 5. Pseudocode

## Main menu
```
SET running TO True
WHILE running
    DISPLAY menu
    READ choice
    IF choice = "1" THEN add_student()
    ELSE IF choice = "2" THEN display_students()
    ELSE IF choice = "3" THEN search_student()
    ELSE IF choice = "4" THEN show_average_and_grade()
    ELSE IF choice = "5" THEN
        DISPLAY "Goodbye"
        SET running TO False
    ELSE DISPLAY "Invalid choice"
    END IF
END WHILE
```

## add_student
```
READ roll
IF roll is empty OR find_index(roll) != -1 THEN DISPLAY error; RETURN
READ name, department
IF name is empty THEN DISPLAY error; RETURN
semester <- read_number("Semester", 1, 8)
FOR EACH subject IN SUBJECTS
    APPEND read_number("Marks", 0, 100) TO marks
END FOR
attendance <- read_number("Attendance", 0, 100)
APPEND all values TO the record lists
DISPLAY success
```

## read_number(prompt, low, high)
```
LOOP
    READ text
    IF text is not a number THEN DISPLAY error; CONTINUE
    IF value < low OR value > high THEN DISPLAY error; CONTINUE
    RETURN value
END LOOP
```

## find_index / search_student
```
FUNCTION find_index(roll)
    FOR i FROM 0 TO length(rolls) - 1
        IF rolls[i] = roll THEN RETURN i
    END FOR
    RETURN -1

PROCEDURE search_student
    READ roll
    i <- find_index(roll)
    IF i = -1 THEN DISPLAY "Student not found"
    ELSE print_student(i)
```

## calculate_average / calculate_grade
```
FUNCTION calculate_average(marks)
    total <- 0
    FOR EACH m IN marks: total <- total + m
    RETURN total / length(marks)

FUNCTION calculate_grade(avg)
    IF avg >= 90 RETURN "A+"
    ELSE IF avg >= 80 RETURN "A"
    ELSE IF avg >= 70 RETURN "B"
    ELSE IF avg >= 60 RETURN "C"
    ELSE IF avg >= 50 RETURN "D"
    ELSE RETURN "F"
```

## display_students
```
IF length(rolls) = 0 THEN DISPLAY "No records"; RETURN
DISPLAY table heading
FOR i FROM 0 TO length(rolls) - 1
    avg <- calculate_average(marks_list[i])
    DISPLAY roll, name, department, semester, avg, calculate_grade(avg)
END FOR
DISPLAY total count
```
