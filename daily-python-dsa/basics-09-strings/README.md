# Basics 09 — Strings (text, letter by letter)
**31 Dec 2026 · Python from zero**

## The idea in one line
A **string** is text inside quotes, like `"Jeffin"` — and Python lets you pick out single letters, cut out a piece, and clean the text up.

You already used strings in Basics 01 (`name = "Jeffin"`). Today we open one up and look inside.

## Example 1 — indexing: pick one letter
Each letter has a position number called an **index**. Counting starts at **0**, not 1:

```python
name = "Jeffin"
#        J  e  f  f  i  n
# index: 0  1  2  3  4  5

print(name[0])   # J   <- first letter
print(name[1])   # e
print(name[5])   # n   <- last letter
print(name[-1])  # n   <- -1 means "last one" (counting from the end)
print(len(name)) # 6   <- len = length, how many letters
```

Read `name[0]` word by word:
- `name` — the variable holding `"Jeffin"`
- `[` `]` — square brackets mean "pick the item at this position"
- `0` — position zero = the **first** letter

Why start at 0? Same reason `range(5)` started at 0 yesterday — Python counts positions from 0 everywhere. `"Jeffin"` has 6 letters, indexes `0` to `5`. There is no index `6`.

## Example 2 — slicing: cut out a piece
`name[start:stop]` gives a piece of the string. Like `range`, it includes `start` and stops **before** `stop`:

```python
name = "Jeffin"

print(name[0:3])  # Jef  <- indexes 0, 1, 2 (stops before 3)
print(name[3:])   # fin  <- from index 3 to the end (empty stop = "to the end")
print(name[:2])   # Je   <- from the start to before index 2 (empty start = "from beginning")
```

The `:` inside the brackets is what makes it a slice (a piece) instead of one letter.

## Example 3 — methods: built-in cleaning tools
A **method** is a tool attached to the string, used with a dot: `name.method()`. The `()` means "run it".

```python
word = "  Hello Da  "

print(word.strip())        # Hello Da   <- strip() removes spaces from both ends
print(word.strip().upper())# HELLO DA   <- upper() makes ALL CAPS
print("JEFFIN".lower())    # jeffin     <- lower() makes all small
print("aqua flow".replace(" ", "-"))  # aqua-flow  <- replace(old, new) swaps text
```

Important: these do **not** change the original. `word` is still `"  Hello Da  "` after — each method returns a **new** string. If you want to keep the cleaned version, save it:

```python
clean = word.strip()
print(clean)  # Hello Da
```

## Example 4 — join text with f-strings
An **f-string** puts variables inside text. Put `f` before the opening quote, and `{ }` around the variable:

```python
name = "Jeffin"
score = 8
print(f"{name} scored {score} out of 10")
# Jeffin scored 8 out of 10
```

Without the `f`, Python would print the braces literally. The `f` means "fill in the `{ }` parts".

## ⚠️ Beginner traps
1. **Index starts at 0.** `name[1]` is the *second* letter, not the first.
2. **Going too far crashes.** `name[6]` on `"Jeffin"` gives `IndexError: string index out of range` — because indexes only go `0` to `5`. If you see that error, your number is too big (or too small).
3. **Methods don't change the original.**
```python
word = "hello"
word.upper()
print(word)   # hello  <- still small! upper() made a new string, nobody saved it
```
Fix: `word = word.upper()` — save the result back.
4. **Quotes matter.** `"Jeffin"` is text. `Jeffin` without quotes is a variable name — Python looks for a variable called that and errors if there isn't one.

## Remember
- `"Jeffin"[0]` = `J`, `[-1]` = last letter, `len("Jeffin")` = `6`.
- Slice `name[0:3]` = indexes 0,1,2 — stop is excluded, same as `range`.
- `.strip()` cleans spaces, `.upper()` / `.lower()` change case, `.replace(a, b)` swaps text — all return a **new** string, save it if you want to keep it.
- f-string: `f"{name} scored {score}"` — `f` before quote, `{ }` around variables.

## Your turn (reply in chat)
1. Predict first, don't run yet — what does each line print?
```python
city = "Kannur"
print(city[0])
print(city[-1])
print(city[1:4])
print(len(city))
```
2. Write your own: make a variable with your name in messy form, like `me = "  jeffin  "`, then print it cleaned and in ALL CAPS using methods (hint: chain `.strip()` and `.upper()` like Example 3). Then print one f-string line about yourself, e.g. your name + your city. Type it yourself, run it, send me your code + output.

And da — Basics 08's exercise (predict `range(3, 8)` doubled, print 10–50) and the Basics 07 quiz are still open. No stress, send when you can; your answers tell me the pace. Small one today, last lesson of the year. 🎉
