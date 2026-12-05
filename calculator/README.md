# Calculator

A calculator in pure Python, built using dictionaries, sets and operators.

## How it works

1. Enter the first number
2. Choose an operator: `+`, `-`, `*`, `/`, `**`, `%`
3. Enter the second number

- A **set** of valid operators checks your choice — an invalid operator shows an error
- A **dictionary** maps each operator to its result
- Dividing by zero is guarded: it never crashes on `/` or `%` with 0

## Run it

```bash
python3 calculator.py
```
