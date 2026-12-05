# Sets

A set is an unordered collection of data that is iterable and mutable — and **has no duplicate elements**. Each element is unique and must be immutable.

## What's in `sets.py`

- Creating sets — duplicates are dropped automatically, e.g. `{77, 88, 99, 100, 200, 77, 88}` keeps each number once
- Empty set: `set()` (not `{}`)
- Set methods:
  - `.add()` — add an element
  - `.remove()` — remove an element
  - `.clear()` — remove all elements
  - `.pop()` — remove a random element
  - `.union()` — a new set with all items from both sets
  - `.intersection()` — a new set with only the items in both sets
- Practice: how many classrooms are needed for a list of subjects? (The set removes the repeated subjects.)

## Run it

```bash
python3 sets.py
```
