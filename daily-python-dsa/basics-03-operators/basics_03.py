# Basics 03 — Operators (maths symbols)
# Run it:  python basics_03.py

# The normal four
print("10 + 3 =", 10 + 3)
print("10 - 3 =", 10 - 3)
print("10 * 3 =", 10 * 3)   # * is multiply, not x
print("10 / 3 =", 10 / 3)   # / always gives a decimal
print("10 / 2 =", 10 / 2)   # 5.0, not 5!

# The three specials
print("10 // 3 =", 10 // 3)  # whole part only
print("10 % 3  =", 10 % 3)   # remainder only
print("2 ** 3  =", 2 ** 3)   # power: 2 x 2 x 2

# Order of maths: * before +, brackets first
print("2 + 3 * 4   =", 2 + 3 * 4)    # 14
print("(2 + 3) * 4 =", (2 + 3) * 4)  # 20

# Shortcut +=  (same as score = score + 5)
score = 10
score += 5
print("score after += 5:", score)

# Real example: split minutes into hours + leftover
total_minutes = 135
print(f"{total_minutes} minutes = {total_minutes // 60} hours and {total_minutes % 60} minutes")

# Quick self-checks
assert 10 / 2 == 5.0
assert 10 // 3 == 3
assert 10 % 3 == 1
assert 2 ** 3 == 8
assert 2 + 3 * 4 == 14
assert (2 + 3) * 4 == 20
assert score == 15
assert 135 // 60 == 2 and 135 % 60 == 15
print("All checks passed ✅")
