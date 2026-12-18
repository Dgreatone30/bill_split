# Bill Splitter & Tip Calculator (`bill_splitter.py`)

A command-line Python script that calculates the tip, total bill, and per-person split—with defensive input handling so invalid entries never crash the program.

Built as part of practicing **CS50’s Introduction to Programming with Python (CS50P)** Lectures 0–3.

## Features
- Prompts for bill subtotal (`₹`), tip percentage, and number of people.
- Rejects non-numeric text (e.g. `abc`, empty input) without crashing using `try` / `except ValueError`.
- Rejects invalid numeric edge cases (subtotal `<= 0`, negative tip, fewer than `1` person).
- Formats currency output cleanly to two decimal places with thousands separators (`₹1,250.00`).

## Concepts Practiced (CS50P L0–L3)
- **Lecture 0 (Functions & Variables):** `def`, `main()`, parameters, `return`, `float`/`int` conversion, f-strings (`:,.2f`).
- **Lecture 1 (Conditionals):** `if` validation checks for positive numbers and non-negative tips.
- **Lecture 2 (Loops):** `while True` loops to repeatedly prompt until valid input is given.
- **Lecture 3 (Exceptions):** `try`, `except ValueError`, `else`, and `pass` inside reusable helper functions.

## How to Run
```bash
python3 bill_splitter.py
