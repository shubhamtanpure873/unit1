# 4. Flowcharts

Mermaid diagrams — GitHub renders them automatically.

## F1. Display Menu / Main Loop
```mermaid
flowchart TD
    A([Start]) --> B[running = True]
    B --> C{running?}
    C -- No --> Z([End])
    C -- Yes --> D[/Display menu & read choice/]
    D --> E{choice}
    E -- 1 --> F[Add student]
    E -- 2 --> G[Display students]
    E -- 3 --> H[Search student]
    E -- 4 --> I[Average and grade]
    E -- 5 --> J[Print goodbye; running = False]
    E -- other --> K[/Print invalid choice/]
    F --> C
    G --> C
    H --> C
    I --> C
    J --> C
    K --> C
```

## F2. Add Student
```mermaid
flowchart TD
    A([Start]) --> B[/Read roll number/]
    B --> C{Empty or duplicate?}
    C -- Yes --> D[/Show error/] --> Z([End])
    C -- No --> E[/Read name, department, semester/]
    E --> F[/Read marks for 3 subjects/]
    F --> G{0 to 100?}
    G -- No --> H[/Show error/] --> F
    G -- Yes --> I[/Read attendance/]
    I --> J{0 to 100?}
    J -- No --> K[/Show error/] --> I
    J -- Yes --> L[Append record to lists]
    L --> M[/Show success/] --> Z
```

## F3. Search Student
```mermaid
flowchart TD
    A([Start]) --> B[/Read roll number/]
    B --> C[index = -1, i = 0]
    C --> D{i < count?}
    D -- Yes --> E{rolls i == input?}
    E -- Yes --> F[index = i] --> G
    E -- No --> H[i = i + 1] --> D
    D -- No --> G{index == -1?}
    G -- Yes --> I[/Student not found/] --> Z([End])
    G -- No --> J[/Display record, average, grade/] --> Z
```

## F4. Grade Calculation
```mermaid
flowchart TD
    A([Start]) --> B[/Receive average/]
    B --> C{avg >= 90?}
    C -- Yes --> G1[A+]
    C -- No --> D{avg >= 80?}
    D -- Yes --> G2[A]
    D -- No --> E{avg >= 70?}
    E -- Yes --> G3[B]
    E -- No --> F{avg >= 60?}
    F -- Yes --> G4[C]
    F -- No --> H{avg >= 50?}
    H -- Yes --> G5[D]
    H -- No --> G6[F]
    G1 --> Z[/Return grade/]
    G2 --> Z
    G3 --> Z
    G4 --> Z
    G5 --> Z
    G6 --> Z
    Z --> End([End])
```

## F5. Exit System
```mermaid
flowchart TD
    A([Choice = 5]) --> B[/Print goodbye message/]
    B --> C[running = False]
    C --> D([Loop ends, program terminates])
```
