"""Basics 11 - Tuples (a list that cannot change)
2 Jan 2027 - Python from zero

Run me:  python basics_11.py
"""

# --- 1. Make a tuple, pick items out (index starts at 0, same as lists) ---
days = ("Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun")
# index:  0      1      2      3      4      5      6

print(days)       # ('Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun')
print(days[0])    # Mon  <- first item
print(days[-1])   # Sun  <- -1 means "last one"
print(len(days))  # 7    <- len = how many items

# --- 2. A tuple CANNOT change ---
# These two lines would crash, so they stay as comments:
# days[0] = "Monday"   # TypeError: 'tuple' object does not support item assignment
# days.append("Extra") # AttributeError: 'tuple' object has no attribute 'append'
# If data needs to change or grow, use a list [ ] instead.

# --- 3. Loop through a tuple (for, from Basics 08) ---
short_days = ("Mon", "Tue", "Wed")

for day in short_days:
    print(day)
# Mon
# Tue
# Wed

# --- 4. Unpacking: give each item its own name ---
point = (10, 20)  # a fixed pair: x = 10, y = 20
x, y = point

print(x)  # 10
print(y)  # 20

# --- 5. One-item tuple needs a trailing comma ---
a = (5)   # just the number 5 in brackets - NOT a tuple
b = (5,)  # the comma makes it a tuple with one item

print(type(a))  # <class 'int'>
print(type(b))  # <class 'tuple'>

# --- Self-checks (if any line below is wrong, Python stops with an error) ---
assert days[0] == "Mon"
assert days[-1] == "Sun"
assert len(days) == 7
assert short_days == ("Mon", "Tue", "Wed")
assert x == 10
assert y == 20
assert type(a) == int
assert type(b) == tuple
assert len(b) == 1

print("All checks passed. Basics 11 done!")
