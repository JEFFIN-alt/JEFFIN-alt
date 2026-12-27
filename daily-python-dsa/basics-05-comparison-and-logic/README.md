# Basics 05 — Comparison & logic (`and` / `or` / `not`)
**27 Dec 2026 · Python from zero**

## The idea in one line
Yesterday one `if` asked one question. Today: ask **two questions together** — "marks >= 40 **and** attendance >= 75?"

## The three joining words

### 1. `and` — BOTH must be True
```python
marks = 72
attendance = 80

if marks >= 40 and attendance >= 75:
    print("Eligible ✅")
else:
    print("Not eligible ❌")
```
Read it like English. `marks >= 40` is True, `attendance >= 75` is True → both True → prints `Eligible ✅`.
If even **one** side is False, the whole `and` is False.

### 2. `or` — AT LEAST ONE must be True
```python
day = "Sunday"

if day == "Saturday" or day == "Sunday":
    print("Weekend 🎉")
else:
    print("Working day")
```
Only one side needs to be True. `day` can't be both Saturday and Sunday — that's exactly why `or` exists.

### 3. `not` — flip True ↔ False
```python
is_raining = False

if not is_raining:
    print("Go for a walk 🚶")
```
`is_raining` is `False`, `not False` is `True` → the `if` runs. `not` just reverses the answer.

## Truth table (keep this in your head)
| A | B | `A and B` | `A or B` |
| :--- | :--- | :--- | :--- |
| True | True | True | True |
| True | False | False | True |
| False | False | False | False |

And `not True` = `False`, `not False` = `True`. That's the whole topic, da.

## Range check — Python's neat trick
```python
age = 20
print(18 <= age <= 60)   # True — age is between 18 and 60
```
This means `age >= 18 and age <= 60`, written shorter. Other languages can't do this; Python can.

## ⚠️ Beginner traps
1. **Don't write English chains like maths:**
   ```python
   # ❌ Wrong — Python reads this as (day == "Saturday") or ("Sunday"), always True!
   if day == "Saturday" or "Sunday":
   ```
   ✅ Always repeat the full question: `day == "Saturday" or day == "Sunday"`.
2. **`=` vs `==` again:** inside `if` always `==` (asking), never `=` (assigning).
3. **Use brackets when mixing** `and`/`or` so it's clear:
   ```python
   if (marks >= 40 and attendance >= 75) or is_topper:
   ```

## Remember
- `and` → both True. `or` → at least one True. `not` → flip.
- Repeat the full comparison on both sides of `or`/`and`.
- `18 <= age <= 60` checks a range in one line.

## Your turn (reply in chat)
1. Predict first, then run — tell me True or False for each:
```python
print(5 > 3 and 2 > 10)
print(5 > 3 or 2 > 10)
print(not (5 > 3))
```
2. Write your own: `age = 17`, `has_id = True`. Print `"Entry allowed"` only if age is 18 or above **and** `has_id` is True, else print `"No entry"`. Then change `age` to `21` and run again — tell me both outputs.
3. Still pending from before, one line: what type does `input()` return, and how do you convert it to a number?

Type it yourself, da — no copy-paste. Reply with predictions + code + output.
