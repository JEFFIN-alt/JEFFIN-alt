# Basics 07 — Revision + mini quiz (Basics 01–06)
**29 Dec 2026 · Python from zero**

## The idea in one line
No new concept today, da — day 7 is for checking that Basics 01–06 actually stayed in your head before we move to `for` loops tomorrow.

## Quick recap — one line each
| Lesson | The one thing to remember |
| :--- | :--- |
| 01 Variables & types | `name = "Jeffin"` stores a value in a box. Text in quotes is a **string** (`str`), whole numbers are `int`, decimals are `float`, `True`/`False` is `bool`. |
| 02 Input & output | `input()` **always gives back a string**, even if you type `21`. Convert with `int(...)` before doing maths. |
| 03 Operators | `+ - * /` are normal maths. `//` = divide and drop the decimal part. `%` = remainder. `**` = power. |
| 04 If / elif / else | Python checks top to bottom and runs **only the first** branch whose condition is `True`. Indentation (4 spaces) decides what is inside. |
| 05 Comparison & logic | `==` asks "equal?" (one `=` stores). `and` needs both sides True. `or` needs at least one side True. `not` flips True ↔ False. |
| 06 While loops | `while condition:` repeats while the condition is True. Every loop needs start → condition → change inside, or it runs forever. |

## One program using everything together
```python
age_text = "21"          # like input() gave us: a STRING, not a number
age = int(age_text)      # convert "21" (text) -> 21 (number)

if age >= 18 and age < 60:   # comparison + and: both must be True
    print("Adult")
elif age >= 60:
    print("Senior")
else:
    print("Minor")

total = 0
number = 1
while number <= 4:       # repeat while number is 4 or less
    total += number      # total = total + number
    number += 1          # change inside, so the loop can stop

print(total)             # 10  (1 + 2 + 3 + 4)
print(17 // 5)           # 3   (whole part of 17 / 5)
print(17 % 5)            # 2   (remainder: 5*3=15, 17-15=2)
```
Output:
```text
Adult
10
3
2
```

## ⚠️ Beginner trap — `"5" + "5"` is not `10`
```python
x = "5"
print(x + x)         # "55"  — joining two pieces of text, not adding
print(int(x) + int(x))  # 10 — convert to numbers first, then add
```
This is exactly the `input()` trap from Basics 02: what you type arrives as text. If Python ever says you cannot add a string and a number, this is why.

## Remember
- `=` stores, `==` compares. `"21"` is text, `21` is a number — `int()` converts.
- `if/elif/else` runs only the first True branch. `and` = both, `or` = at least one.
- A `while` loop without a change inside never stops (Ctrl + C to escape).

## Your turn — mini quiz (reply in chat)
Predict first, **don't run these yet**, da. Just reply with your 5 answers, like `1) ... 2) ...`. Wrong answers are fine — they tell me what to re-teach before we advance.

**Q1.** What do these two lines print?
```python
x = "5"
print(x + x)
print(int(x) + int(x))
```

**Q2.** What does this print?
```python
print(17 // 5)
print(17 % 5)
```

**Q3.** What does this print, and why only that one line?
```python
marks = 72
if marks >= 90:
    print("A")
elif marks >= 60:
    print("B")
else:
    print("C")
```

**Q4.** What does this print?
```python
age = 20
has_id = True
print(age >= 18 and has_id)
print(age < 18 or has_id)
```

**Q5.** What does this print, line by line?
```python
n = 1
while n <= 3:
    print(n * 10)
    n += 1
```

**Bonus (one line):** which of Basics 01–06 felt hardest? Tomorrow is `for` loops + `range` — unless the quiz says we repeat something first.
