# Basics 02 — Input & Output
**24 Dec 2026 · Python from zero**

## The idea in one line
`print()` talks to the user. `input()` listens — but it **always** hands you text (`str`), even if the user typed a number.

## Asking for input
```python
name = input("What is your name? ")
print(f"Hello, {name}!")
```
Step by step:
- The text inside `input("...")` is the **prompt** — the question shown on screen.
- Python pauses and waits for you to type, then press Enter.
- Whatever you typed is stored in the variable `name`.

## The trap (this bites every beginner)
```python
age = input("Your age: ")   # you type 21
print(age + 1)              # 💥 ERROR: text + number doesn't work
print("5" + "3")            # "53" — text + text just joins them!
```
Why? `input()` gives `str` (text). `"21"` is not the number `21` — it's two characters, like letters.

## The fix: convert with `int()` / `float()`
```python
age = int(input("Your age: "))   # int() turns text "21" into number 21
print(age + 1)                   # 22 ✅

cgpa = float(input("Your CGPA: "))  # float() for decimal numbers
print(cgpa)
```
Read it inside-out: `input(...)` gets the text first, then `int(...)` converts it.

## Remember
- `input()` → always `str`. No exceptions.
- Need maths? Wrap it: `int(input(...))` for whole numbers, `float(input(...))` for decimals.
- Name/city/subject (real text) → plain `input()` is fine, no conversion.
- If the user types letters where `int()` expects a number, Python crashes with `ValueError` — we'll learn to handle that in the error-handling lesson.

## Your turn (reply in chat)
Write a program that:
1. Asks the user's name with `input()`
2. Asks the user's age, converted with `int()`
3. Prints one f-string: `"<name>, next year you will be <age + 1>"`

Reply with your code **and** the output you got when you ran it. Also answer yesterday's pending question in one line: what type does `input()` return, and how do you convert it to a number?
