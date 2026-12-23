# Basics 01 — Variables, Types & Printing
**23 Dec 2026 · Python from zero**

## The idea in one line
A variable is a named box. You put a value in with `=`, and Python remembers what type it is.

## The 4 types you need first
```python
name = "Jeffin"      # str  — text, in quotes
age = 21             # int  — whole number
cgpa = 6.83          # float — decimal number
is_student = True    # bool — True or False (capital T/F)
```

## Printing
```python
print(name)                          # Jeffin
print("My CGPA is", cgpa)           # My CGPA is 6.83
print(f"{name} is {age} years old")  # f-string: put variables inside {}
```
The `f"..."` (f-string) is the modern way — you'll use it everywhere.

## Checking and converting types
```python
type(age)        # <class 'int'>
int("42")        # 42   — text to number
str(42)          # "42" — number to text
float("6.83")    # 6.83
```
⚠️ Classic beginner trap: `input()` always gives you **text**, even if the user types a number. Convert it:
```python
marks = int(input("Enter marks: "))   # now it's a real number
```

## Maths basics
```python
10 + 3   # 13
10 - 3   # 7
10 * 3   # 30
10 / 3   # 3.333...  (always float)
10 // 3  # 3         (floor division, drops decimal)
10 % 3   # 1         (remainder — very useful in DSA)
2 ** 3   # 8         (power)
```

## Remember
- `=` puts a value in a box. `==` asks "are these equal?" (that's for later lessons).
- Variable names: lowercase with underscores, e.g. `my_marks`, `total_price`.
- No semicolons, no declaring types. Indentation will matter soon.

## Your turn (reply in chat)
Write 3 lines: store your name, your college, and your CGPA in variables, then print one f-string sentence using all three.
