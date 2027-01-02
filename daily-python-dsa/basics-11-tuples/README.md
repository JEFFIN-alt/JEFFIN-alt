# Basics 11 — Tuples (a list that cannot change)
**2 Jan 2027 · Python from zero**

## The idea in one line
A **tuple** holds many values in order, like yesterday's list — but once you make it, you **cannot change it**. Use a tuple for fixed things that should stay fixed.

List vs tuple, side by side:

| | List (Basics 10) | Tuple (today) |
| :--- | :--- | :--- |
| Brackets | `[ ]` square | `( )` round |
| Example | `subjects = ["Python", "DSA"]` | `days = ("Mon", "Tue")` |
| Can change after? | Yes — `append`, replace items | **No** — fixed forever |

## Example 1 — make a tuple, pick items out
Everything you learned about indexes still works exactly the same:

```python
days = ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun")
# index:  0      1      2      3      4      5      6

print(days)       # ('Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun')
print(days[0])    # Mon  <- first item, index 0
print(days[-1])   # Sun  <- -1 means "last one"
print(len(days))  # 7    <- len = how many items
```

Read it piece by piece:
- `(` `)` — round brackets mean "this is a tuple"
- `"Mon", "Tue", ...` — the items, separated by commas `,`, same as a list
- Why a tuple here? The days of the week never change. Nobody should accidentally add an 8th day — a tuple makes that impossible.

## Example 2 — trying to change a tuple crashes (on purpose)
```python
days = ("Mon", "Tue", "Wed")

days[0] = "Monday"   # CRASH!
# TypeError: 'tuple' object does not support item assignment
```

That error is Python protecting your fixed data. It is not a bug in your code to fix by trying harder — it means "this thing was made unchangeable, use a list if you need to change it."

The fancy word for "cannot change" is **immutable**. You don't need the word today, just the idea: list = changeable, tuple = fixed.

There is also no `append` on a tuple — `days.append("Extra")` crashes too, for the same reason.

## Example 3 — loop through a tuple
Same `for` loop as lists (Basics 08 + 10):

```python
days = ("Mon", "Tue", "Wed")

for day in days:
    print(day)
# Mon
# Tue
# Wed
```

## Example 4 — unpacking: give each item its own name
**Unpacking** means taking the items out of a tuple into separate variables, in one line:

```python
point = (10, 20)      # a fixed pair: x = 10, y = 20
x, y = point

print(x)  # 10
print(y)  # 20
```

Read `x, y = point` as: "take the first item and call it `x`, take the second and call it `y`." The number of names on the left must match the number of items — 2 names, 2 items.

## ⚠️ Beginner traps
1. **One-item tuple needs a trailing comma.**
```python
a = (5)    # this is just the number 5 in brackets — NOT a tuple!
b = (5,)   # the comma makes it a tuple with one item
print(type(a))  # <class 'int'>
print(type(b))  # <class 'tuple'>
```
The comma is what makes a tuple, not only the brackets.
2. **Don't try to change or append to a tuple.** If your data needs to grow or change, that's a list's job: `[ ]`.
3. **Unpacking count must match.** `x, y = (10, 20, 30)` crashes — 2 names, 3 items. Count both sides.

## Remember
- `days = ("Mon", "Tue")` — `( )` makes a tuple, commas separate items.
- Index, `-1`, `len`, and `for` loops work exactly like lists.
- A tuple **cannot change** after you make it — no replacing items, no `append`.
- List `[ ]` = changeable data. Tuple `( )` = fixed data.
- `x, y = (10, 20)` unpacks: `x` gets `10`, `y` gets `20`.
- One-item tuple: `(5,)` — don't forget the comma.

## Your turn (reply in chat)
Just one small thing today, da — predict first, don't run yet. What does each line print, and which line crashes (if any)?

```python
colours = ("red", "green", "blue")
print(colours[1])
print(len(colours))
a, b, c = colours
print(c)
```

Then, only if you feel like it: make your own tuple of 3 fixed things (for example your 3 favourite foods — fixed menu 😄), and print the first and last item. Send me your prediction + code when you can. Your answers tell me whether to speed up or repeat — older exercises are still open, no stress, today's prediction alone is enough.
