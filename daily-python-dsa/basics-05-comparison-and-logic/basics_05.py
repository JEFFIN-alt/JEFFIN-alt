"""Basics 05 - Comparison & logic (and / or / not)
27 Dec 2026 - Python from zero

Run me:  python basics_05.py
"""

# --- 1. and: BOTH must be True ---
marks = 72
attendance = 80

if marks >= 40 and attendance >= 75:
    print("Eligible")        # both True -> this runs
else:
    print("Not eligible")

# --- 2. or: AT LEAST ONE must be True ---
day = "Sunday"

if day == "Saturday" or day == "Sunday":
    print("Weekend")         # second side True -> this runs
else:
    print("Working day")

# --- 3. not: flip True <-> False ---
is_raining = False

if not is_raining:
    print("Go for a walk")   # not False is True -> this runs

# --- 4. Truth table in code ---
print(True and True)     # True
print(True and False)    # False
print(True or False)     # True
print(False or False)    # False
print(not True)          # False
print(not False)         # True

# --- 5. Range check ---
age = 20
print(18 <= age <= 60)   # True
print(18 <= 10 <= 60)    # False

# --- Self-checks (if any line below is wrong, Python stops with an error) ---
assert (marks >= 40 and attendance >= 75) is True
assert (day == "Saturday" or day == "Sunday") is True
assert (not is_raining) is True
assert (True and False) is False
assert (False or False) is False
assert (18 <= age <= 60) is True

print("All checks passed. Basics 05 done!")
