# Calculator
A simple GUI-based calculator application built using Python and Tkinter.  
It supports basic arithmetic operations and a few scientific functions such as trigonometric functions, powers, roots, and logarithms.

## Features
- Graphical User Interface (GUI) using Tkinter
- Equation display to show input expressions and results
- Basic operations:
  - Addition
  - Subtraction
  - Multiplication
  - Division
- Utility functions:
  - Clear (C)
  - Backspace (⌫)
  - Percentage (%)
  - Sign change (+/-)
- Scientific functions:
  - sin, cos, tan (in degrees)
  - x² (square)
  - √x (square root)
  - 3√x (cube root)
  - ln (natural logarithm)
  - log10 (base-10 logarithm)

## Requirements
- Python 3.x
- Tkinter (comes bundled with standard Python installation on most systems)

## How to Run
1. Clone or download this project.
2. Open a terminal/command prompt in the project folder.
3. Run:

   ```bash
   python calculator.py
   ```

4. The calculator window will open and you can start performing calculations.

## How It Works (Short Overview)
- The application maintains a global string called `expression` that stores the current input.
- Every button click either:
  - Appends a character (digit, operator, or dot) to `expression`, or
  - Triggers a special action (clear, backspace, percentage, sign change, evaluation).
- When `=` is pressed, the program evaluates `expression` using Python’s expression evaluation and displays the result.
- Scientific buttons (sin, cos, tan, x², √x, 3√x, ln, log10) operate on the current numeric value in `expression` using functions from Python’s `math` module.

## Learning Outcomes
- Understanding of basic Python programming concepts.
- Practical experience with Tkinter for GUI development.
- Handling user input and events (button clicks).
- Using Python’s `math` library for scientific calculations.
- Using an IDE like Visual Studio Code and version control with Git/GitHub.
