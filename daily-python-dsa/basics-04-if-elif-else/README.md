# Basics 04 — `if / elif / else` (making decisions)
**26 Dec 2026 · Python from zero**

## The idea in one line
`if` lets your code choose: *if this is true, do this; otherwise, do that.*

Real life: "If marks >= 40, pass. Else, fail." Python says the same thing.

## First, the question symbols
Inside `if` we ask a yes/no question. The answer is `True` or `False`.

```python
print(10 > 5)    # True   — greater than
print(10 < 5)    # False  — less than
print(10 >= 10)  # True   — greater than OR equal
print(10 == 10)  # True   — equal? (double ==)
print(10 != 5)   # True   — not equal
```

⚠️ **Biggest beginner trap:** `=` and `==` are different!
- `x = 10` → *put* 10 into x (assignment)
- `x == 10` → *ask*: is x equal to 10? (question)

## The `if / else` shape
```python
marks = 72

if marks >= 40:
    print("Pass ✅")
else:
    print("Fail ❌")
```
Read it like English: *if marks is 40 or more, print Pass; otherwise print Fail.*

Three rules, no exceptions:
1. The line ends with a colon `:`
2. The lines inside are pushed right with **4 spaces** (indentation). This is how Python knows which lines belong to the `if`.
3. Only **one** branch runs — never both.

## More than two choices? `elif`
`elif` = "else if" — check another condition.
```python
marks = 72

if marks >= 90:
    print("A grade")
elif marks >= 75:
    print("B grade")
elif marks >= 40:
    print("Pass")
else:
    print("Fail")
```
Python checks top to bottom and stops at the **first** true one. 72 is not >= 90, not >= 75, but is >= 40 → prints `Pass`. The `else` catches everything left over.

⚠️ Trap: order matters. If you put `marks >= 40` first, a student with 95 would print "Pass" and never reach "A grade". Always check the biggest condition first.

## Using yesterday's `%`
```python
number = 17
if number % 2 == 0:
    print("Even")
else:
    print("Odd")
```
`number % 2` is the remainder after dividing by 2. Remainder 0 → even. This is a classic interview one-liner, da.

## Remember
- `if condition:` → colon + 4-space indent inside.
- `==` asks, `=` assigns. Never mix them.
- `elif` for extra choices, `else` for "everything else".
- First true branch wins; the rest are skipped.

## Your turn (reply in chat)
1. Predict the output first, then run:
```python
age = 17
if age >= 18:
    print("Can vote")
else:
    print("Wait a bit")
```
2. Write your own: take `temperature = 31`. Print `"Hot"` if it's above 30, `"Pleasant"` if it's 20 or above, else `"Cold"`. Then change the value to 15 and run again — tell me both outputs.
3. Still pending, one line: what type does `input()` return, and how do you convert it to a number?

Type it yourself, da — no copy-paste. Reply with predictions + code + output.
