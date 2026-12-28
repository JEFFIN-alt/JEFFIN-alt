# Basics 06 — While loops (repeat until...)
**28 Dec 2026 · Python from zero**

## The idea in one line
A `while` loop repeats the same lines **again and again, as long as its condition stays `True`** — like "keep counting while the number is 5 or less".

## First, the 3 parts every `while` loop needs
1. **Start** — a variable with a starting value, before the loop.
2. **Condition** — the question Python asks before every round.
3. **Change** — something inside the loop that moves you closer to stopping.

Miss part 3 and the loop runs forever. That is the whole lesson, da.

## Example 1 — count 1 to 5
```python
count = 1              # 1. START: count begins at 1

while count <= 5:      # 2. CONDITION: "is count 5 or less?"
    print(count)
    count += 1         # 3. CHANGE: count goes up by 1 each round

print("Done!")
```
Output:
```text
1
2
3
4
5
Done!
```

Walk through it slowly:
- `count` is `1`. Is `1 <= 5`? True → print `1`, then `count` becomes `2`.
- Is `2 <= 5`? True → print `2`, `count` becomes `3`. Same for 3, 4, 5.
- After printing `5`, `count` becomes `6`. Is `6 <= 5`? **False** → loop stops, `Done!` prints.

The indented lines (4 spaces in) are *inside* the loop — those are the ones that repeat. `print("Done!")` is not indented, so it runs only once, after the loop ends.

## What is `count += 1`?
It is a shortcut. These two lines mean exactly the same thing:
```python
count += 1        # shortcut
count = count + 1 # long way: take old count, add 1, store it back
```
`+=` means "add to what is already there". You will use it in almost every loop.

## Example 2 — countdown
```python
seconds = 3

while seconds > 0:
    print(seconds)
    seconds -= 1       # -= means subtract: seconds = seconds - 1

print("Go!")
```
Output: `3`, `2`, `1`, `Go!` — each on its own line.
When `seconds` becomes `0`, `0 > 0` is False, so the loop stops. `0` itself never prints.

## Example 3 — add numbers up (a running total)
```python
total = 0
number = 1

while number <= 4:
    total += number    # total keeps growing: 0+1, then +2, then +3, then +4
    number += 1

print(total)           # 10  (1 + 2 + 3 + 4)
```
Two variables, two jobs: `number` walks 1 → 2 → 3 → 4, `total` collects the sum.

## ⚠️ Beginner trap — the infinite loop
```python
count = 1
while count <= 5:
    print(count)
    # forgot count += 1  ← count stays 1 forever!
```
`1 <= 5` is always True, so Python prints `1` forever and never stops. If this ever happens to you, press **Ctrl + C** in the terminal to force-stop it. No damage done, da — every programmer has done this.

Quick check before running any `while` loop: *"What changes inside, and will the condition ever become False?"* If you can't answer, don't run it yet.

## Remember
- `while condition:` = "keep repeating the indented lines while this is True".
- Every loop needs: start value → condition → change inside.
- `count += 1` means `count = count + 1`. `seconds -= 1` means subtract 1.
- Forgot the change = infinite loop. Stop it with **Ctrl + C**.

## Your turn (reply in chat)
1. Predict first, don't run yet — what does this print, line by line?
```python
n = 2
while n <= 8:
    print(n)
    n += 2
```
2. Write your own: use a `while` loop to print the numbers **5, 4, 3, 2, 1**, then print `"Blast off!"` after the loop. Type it yourself, run it, and send me your code + output.

Small one today, da. Reply with the prediction + your code.
