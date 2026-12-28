"""Basics 06 - While loops (repeat until...)
28 Dec 2026 - Python from zero

Run me:  python basics_06.py
"""

# --- 1. Count 1 to 5 ---
# Every while loop needs 3 parts: START, CONDITION, CHANGE.
count = 1              # 1. START

while count <= 5:      # 2. CONDITION: asked again before every round
    print(count)
    count += 1         # 3. CHANGE: count = count + 1

print("Done!")         # not indented -> runs once, after the loop

# --- 2. Countdown ---
seconds = 3

while seconds > 0:
    print(seconds)
    seconds -= 1       # seconds = seconds - 1

print("Go!")

# --- 3. Running total: 1 + 2 + 3 + 4 ---
total = 0
number = 1

while number <= 4:
    total += number    # total collects: 0+1, +2, +3, +4
    number += 1

print(total)           # 10

# --- Self-checks (if any line below is wrong, Python stops with an error) ---
assert count == 6      # loop stopped because 6 <= 5 is False
assert seconds == 0    # loop stopped because 0 > 0 is False
assert total == 10

print("All checks passed. Basics 06 done!")
