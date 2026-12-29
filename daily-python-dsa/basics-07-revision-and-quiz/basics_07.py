"""Basics 07 - Revision + mini quiz (Basics 01-06)
29 Dec 2026 - Python from zero

Run me:  python basics_07.py
The quiz questions are in README.md - predict them BEFORE running
anything. This file is only the worked recap example.
"""

# --- Basics 01 + 02: types, and input() always returns a string ---
age_text = "21"            # what input() would give you: text, not a number
age = int(age_text)        # convert "21" (str) -> 21 (int)

print(type(age_text))      # <class 'str'>
print(type(age))           # <class 'int'>

# The trap: text + text joins, number + number adds
x = "5"
print(x + x)               # "55"
print(int(x) + int(x))     # 10

# --- Basics 04 + 05: if/elif/else with comparison and 'and' ---
if age >= 18 and age < 60:  # both sides must be True
    category = "Adult"
elif age >= 60:
    category = "Senior"
else:
    category = "Minor"

print(category)            # Adult

# --- Basics 06: while loop with a running total ---
total = 0
number = 1

while number <= 4:         # condition, asked before every round
    total += number        # total = total + number
    number += 1            # change inside, so the loop can stop

print(total)               # 10  (1 + 2 + 3 + 4)

# --- Basics 03: floor division and remainder ---
print(17 // 5)             # 3  (whole part of 17 / 5)
print(17 % 5)              # 2  (remainder)

# --- Self-checks (if any line below is wrong, Python stops with an error) ---
assert age == 21
assert x + x == "55"
assert int(x) + int(x) == 10
assert category == "Adult"
assert total == 10
assert number == 5         # loop stopped because 5 <= 4 is False
assert 17 // 5 == 3
assert 17 % 5 == 2

print("All checks passed. Basics 07 revision done - now try the quiz!")
