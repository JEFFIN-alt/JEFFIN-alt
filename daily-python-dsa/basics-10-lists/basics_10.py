"""Basics 10 - Lists (many values in one box)
1 Jan 2027 - Python from zero

Run me:  python basics_10.py
"""

# --- 1. Make a list, pick items out (index starts at 0, same as strings) ---
subjects = ["Python", "DSA", "English"]
# index:      0         1        2

print(subjects)       # ['Python', 'DSA', 'English']  <- whole list
print(subjects[0])    # Python  <- first item
print(subjects[-1])   # English <- -1 means "last one"
print(len(subjects))  # 3       <- len = how many items

# --- 2. append: add an item to the end ---
# Unlike string methods, append CHANGES the list itself.
# Never write: subjects = subjects.append("Maths")  -> that erases the list!
subjects.append("Maths")

print(subjects)       # ['Python', 'DSA', 'English', 'Maths']
print(len(subjects))  # 4

# --- 3. Change one item: give its index a new value ---
marks = [8, 9, 7]
marks[0] = 10

print(marks)  # [10, 9, 7]  <- first item replaced, others untouched

# --- 4. Loop through a list (for, from Basics 08) ---
for subject in subjects:
    print(subject)
# Python
# DSA
# English
# Maths

# --- Self-checks (if any line below is wrong, Python stops with an error) ---
assert subjects == ["Python", "DSA", "English", "Maths"]
assert subjects[0] == "Python"
assert subjects[-1] == "Maths"
assert len(subjects) == 4
assert marks == [10, 9, 7]
assert marks[1] == 9

print("All checks passed. Basics 10 done!")
