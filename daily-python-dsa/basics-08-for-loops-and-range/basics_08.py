"""Basics 08 - For loops & range (repeat a known number of times)
30 Dec 2026 - Python from zero

Run me:  python basics_08.py
"""

# --- 1. Count 1 to 5 ---
# range(1, 6) gives 1, 2, 3, 4, 5 -- it stops BEFORE 6.
# Python puts each value into `number`, one per round.
seen = []  # just to check ourselves at the end (lists come later, da)

for number in range(1, 6):
    print(number)
    seen.append(number)

print("Done!")         # not indented -> runs once, after the loop

# --- 2. Step: jump by 2 ---
# range(start, stop, step): start 2, stop before 11, jump by 2.
evens = []

for n in range(2, 11, 2):
    print(n)
    evens.append(n)

# --- 3. Running total: 1 + 2 + 3 + 4 (same as Basics 06, shorter) ---
total = 0

for number in range(1, 5):   # number walks 1, 2, 3, 4
    total += number          # total collects: 0+1, +2, +3, +4

print(total)                 # 10

# --- 4. Repeat a message ---
for round_number in range(1, 4):
    print("Round", round_number, "- keep going da!")

# --- Self-checks (if any line below is wrong, Python stops with an error) ---
assert seen == [1, 2, 3, 4, 5]   # range(1, 6) includes 1, excludes 6
assert evens == [2, 4, 6, 8, 10]  # step of 2
assert total == 10
assert list(range(5)) == [0, 1, 2, 3, 4]  # one number: starts at 0

print("All checks passed. Basics 08 done!")
