# Basics 08 — For loops & range (repeat a known number of times)
**30 Dec 2026 · Python from zero**

## The idea in one line
A `for` loop repeats lines **once for each value in a sequence** — and `range(...)` gives it numbers to walk through, like `1, 2, 3, 4, 5`.

Yesterday's `while` loop (Basics 06) was "keep going *while* this is True" — you managed the counter yourself. A `for` loop is easier when you already know how many rounds you want: Python hands you the next number automatically. No start/change bookkeeping, da.

## Example 1 — count 1 to 5
```python
for number in range(1, 6):
    print(number)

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

Read it word by word:
- `for` — "for each..."
- `number` — a variable name *you* choose. Python puts the next value into it each round.
- `in` — "...in this sequence..."
- `range(1, 6)` — the numbers `1, 2, 3, 4, 5` (see the trap below for why it's 6, not 5)
- `:` — "the indented lines below are the loop body"
- The indented `print(number)` repeats. `print("Done!")` is not indented, so it runs once, after the loop.

Round by round: `number` becomes `1` → print. Then `2` → print. Then `3`, `4`, `5`. No more numbers, loop ends.

## What is `range(...)` exactly?
`range(start, stop)` makes numbers from `start` up to — but **not including** — `stop`.

```python
range(1, 6)   # 1, 2, 3, 4, 5
range(0, 3)   # 0, 1, 2
range(5)      # 0, 1, 2, 3, 4   <- one number only: start defaults to 0
```

There's also a third number, the **step** (how much to jump each round):
```python
for n in range(2, 11, 2):   # start 2, stop before 11, jump by 2
    print(n)
# prints: 2, 4, 6, 8, 10  (each on its own line)
```

## Example 2 — a running total, the short way
Same job as Basics 06 Example 3 (`1 + 2 + 3 + 4`), but Python handles the counting:
```python
total = 0

for number in range(1, 5):   # number walks 1, 2, 3, 4
    total += number          # total collects: 0+1, +2, +3, +4

print(total)                 # 10
```
Two variables, two jobs — same as before: `number` walks, `total` collects. Only now there's no `number += 1` line to forget, so no infinite-loop risk here.

## Example 3 — repeat a message
```python
for round_number in range(1, 4):
    print("Round", round_number, "- keep going da!")
```
Output:
```text
Round 1 - keep going da!
Round 2 - keep going da!
Round 3 - keep going da!
```
`print("Round", round_number, ...)` — commas inside `print` print several things on one line with spaces between them.

## ⚠️ Beginner trap — `range` stops *before* the last number
This catches **everyone**, da:
```python
for n in range(1, 5):
    print(n)
# prints 1, 2, 3, 4  — NOT 5!
```
You wanted 1 to 5, you got 1 to 4. The second number in `range` is where Python **stops before reaching**, not the last number printed.

Memory trick: `range(1, 6)` = "start at 1, stop before 6". Want 5 included? Write `range(1, 6)`. Want 10 included? `range(1, 11)`.

Also: `range(5)` starts at **0**, not 1 — it gives `0, 1, 2, 3, 4`. That's 5 numbers, which is why programmers like it for "do this 5 times".

## Remember
- `for number in range(1, 6):` = "put 1, then 2, 3, 4, 5 into `number`, one per round, run the indented lines each time".
- `range(start, stop)` includes `start`, **excludes** `stop`. `range(5)` = `0, 1, 2, 3, 4`.
- `range(2, 11, 2)` — third number is the step/jump.
- Use `for` when you know how many rounds; use `while` when you repeat until something changes.

## Your turn (reply in chat)
1. Predict first, don't run yet — what does this print, line by line?
```python
for n in range(3, 8):
    print(n * 2)
```
2. Write your own: use a `for` loop with `range` to print the numbers **10, 20, 30, 40, 50** (hint: step, or multiply inside). Type it yourself, run it, send me your code + output.

And da — Basics 07's 5-question quiz is still open. No stress, but send those answers when you can; they tell me whether to slow down or keep this pace. Small one today.
