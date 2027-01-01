# Basics 10 — Lists (many values in one box)
**1 Jan 2027 · Python from zero**

## The idea in one line
A **list** holds many values in order, inside square brackets `[ ]` — like one bag with many items inside, instead of one variable per item.

Yesterday a string was letters in order. Today a list is *items* in order — and the same index rules apply.

## Example 1 — make a list, pick items out
```python
subjects = ["Python", "DSA", "English"]
# index:      0         1        2

print(subjects)      # ['Python', 'DSA', 'English']  <- whole list
print(subjects[0])   # Python  <- first item, index 0 (same as strings!)
print(subjects[-1])  # English <- -1 means "last one"
print(len(subjects)) # 3       <- len = how many items
```

Read it piece by piece:
- `[` `]` — square brackets mean "this is a list"
- `"Python", "DSA", "English"` — the items, separated by commas `,`
- Each item here is a string (quotes), but a list can hold numbers too: `marks = [8, 9, 7]`

## Example 2 — add an item with append
**append** means "add to the end". It is a method, so dot + name + `()`:

```python
subjects = ["Python", "DSA", "English"]
subjects.append("Maths")

print(subjects)      # ['Python', 'DSA', 'English', 'Maths']
print(len(subjects)) # 4
```

Big difference from yesterday: string methods made a *new* string and left the original alone. `append` **changes the list itself** — no saving back needed. `subjects.append("Maths")` and done.

## Example 3 — change one item
Give the index a new value with `=`:

```python
marks = [8, 9, 7]
marks[0] = 10

print(marks)  # [10, 9, 7]  <- first item replaced, others untouched
```

## Example 4 — loop through a list
You already know `for` from Basics 08. A list is the most common thing to loop over:

```python
subjects = ["Python", "DSA", "English", "Maths"]

for subject in subjects:
    print(subject)
# Python
# DSA
# English
# Maths
```

Read `for subject in subjects:` as: "take each item from `subjects`, one by one, call it `subject`, and run the indented line." The name `subject` is your choice — any name works.

## ⚠️ Beginner traps
1. **Index starts at 0.** `subjects[1]` is the *second* item. And `subjects[4]` on a 4-item list crashes with `IndexError: list index out of range` — same error as strings yesterday.
2. **Forgetting commas.**
```python
bad = ["Python" "DSA"]   # no comma -> Python glues them into 'PythonDSA', ONE item!
print(len(bad))          # 1  <- not 2. Silent bug, no error.
```
Always a comma between items.
3. **append changes the list, don't save it back.**
```python
subjects = subjects.append("Maths")  # WRONG
print(subjects)  # None  <- append returns nothing, you just erased your list!
```
Just write `subjects.append("Maths")` on its own line.
4. **`len` counts items, last index is `len - 1`.** 4 items → indexes `0, 1, 2, 3`. There is no index `4`.

## Remember
- `subjects = ["Python", "DSA"]` — `[ ]` makes a list, commas separate items.
- `subjects[0]` first item, `subjects[-1]` last, `len(subjects)` how many.
- `subjects.append("Maths")` adds to the end and changes the list itself — never write `subjects = subjects.append(...)`.
- `marks[0] = 10` replaces one item.
- `for subject in subjects:` visits every item, one by one.

## Your turn (reply in chat)
1. Predict first, don't run yet — what does each line print?
```python
cities = ["Kannur", "Kochi", "Calicut"]
cities.append("Kottayam")
print(cities[1])
print(cities[-1])
print(len(cities))
```
2. Write your own: make a list called `goals` with 3 things you want this year (strings, your words), `append` one more, then use a `for` loop to print each one. Type it yourself, run it, send me your code + output.

And da — Happy New Year 🎉 Basics 09's exercise (predict `"Kannur"`, clean your name) is still open, plus the older ones. No stress and no pile-up lecture — just send today's when you can; your answers tell me whether to speed up or repeat. One small list today, that's it.
