# Functions

A function is a block of statements that performs a specific task. It stops repetition of code — write it once, use it many times.

Defined with `def`.

## What's in `function.py`

```python
def calSum(a, b):
    sum = a + b
    print(sum)
    return(sum)
```

- `calSum(35, 53)` — adds two fixed numbers
- `cal_sum(inp1, inp2)` — adds two numbers you enter, using `input()`
- `return` gives the result back so it can be reused, like `print` but reusable

## Run it

```bash
python3 function.py
```

It will ask for two numbers — type them and press Enter.
