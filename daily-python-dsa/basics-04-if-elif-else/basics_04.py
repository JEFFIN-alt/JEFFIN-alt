# Basics 04 — if / elif / else (making decisions)
# Run it:  python basics_04.py

# 1) Question symbols: answers are True or False
print("10 > 5   =", 10 > 5)    # True
print("10 < 5   =", 10 < 5)    # False
print("10 >= 10 =", 10 >= 10)  # True (greater OR equal)
print("10 == 10 =", 10 == 10)  # True (== asks, = assigns!)
print("10 != 5  =", 10 != 5)   # True (not equal)

# 2) if / else — only ONE branch runs
marks = 72
if marks >= 40:
    print("Pass ✅")
else:
    print("Fail ❌")

# 3) elif — extra choices, checked top to bottom
#    First true branch wins, rest are skipped.
if marks >= 90:
    grade = "A grade"
elif marks >= 75:
    grade = "B grade"
elif marks >= 40:
    grade = "Pass"
else:
    grade = "Fail"
print("marks =", marks, "->", grade)

# 4) Yesterday's % meets today's if: even or odd?
number = 17
if number % 2 == 0:   # remainder 0 means even
    print(number, "is Even")
else:
    print(number, "is Odd")

# Quick self-checks
assert (10 > 5) == True
assert (10 == 5) == False
assert grade == "Pass"          # 72: not >=90, not >=75, yes >=40
assert 17 % 2 == 1              # so 17 is odd
assert 20 % 2 == 0              # so 20 is even
print("All checks passed ✅")
