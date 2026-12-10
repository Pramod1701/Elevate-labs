# Calculator CLI App

A simple command-line calculator written in Python.

## Features
- Addition, subtraction, multiplication, division
- Separate function for each operation
- Input validation (non-numeric input, invalid menu choice)
- Division-by-zero handling
- Loops until the user chooses to exit

## Requirements
- Python 3.6+

## Run
python calculator.py

## Project Structure
calculator_cli/
├── calculator.py   # main program
└── README.md       # usage notes
```

## Sample Output
Welcome to the Calculator CLI!

CALCULATOR
1. Addition        (+)
2. Subtraction     (-)
3. Multiplication  (*)
4. Division        (/)
5. Exit
Choose an option (1-5): 1
Enter first number: 2
Enter second number: 3

Result: 2 + 3 = 5

Do another calculation? (y/n): y

CALCULATOR
1. Addition        (+)
2. Subtraction     (-)
3. Multiplication  (*)
4. Division        (/)
5. Exit
Choose an option (1-5): 2
Enter first number: 4
Enter second number: 2

Result: 4 - 2 = 2

Do another calculation? (y/n): y

CALCULATOR
1. Addition        (+)
2. Subtraction     (-)
3. Multiplication  (*)
4. Division        (/)
5. Exit
Choose an option (1-5): 3
Enter first number: 4
Enter second number: 2

Result: 4 * 2 = 8

Do another calculation? (y/n): y

CALCULATOR
1. Addition        (+)
2. Subtraction     (-)
3. Multiplication  (*)
4. Division        (/)
5. Exit
Choose an option (1-5): 4
Enter first number: 5
Enter second number: 2

Result: 5 / 2 = 2.5

Do another calculation? (y/n): y

CALCULATOR
1. Addition        (+)
2. Subtraction     (-)
3. Multiplication  (*)
4. Division        (/)
5. Exit
Choose an option (1-5): 5
Goodbye!
