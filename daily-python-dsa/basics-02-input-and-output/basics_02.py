# Basics 02 — Input & Output
# Run it:  python basics_02.py
# It will ask you two questions. Type your answer and press Enter.

# --- Part 1: proof that input() gives text ---
# We pretend the user typed 21. input() would store it as the text "21".
typed = "21"
print("What input() gives you:", typed, "| type:", type(typed))

# Text + text just joins (concatenates) — no maths happens:
print('"5" + "3" =', "5" + "3")  # 53, not 8!

# Convert first, then maths works:
age_number = int(typed)
print("After int():", age_number, "| type:", type(age_number))
print("Next year:", age_number + 1)

# Quick self-checks (assert = "this must be true, crash if not")
assert type(typed) is str
assert int("21") + 1 == 22
assert float("6.83") == 6.83
assert "5" + "3" == "53"
print("All checks passed ✅")

# --- Part 2: now try it for real ---
name = input("What is your name? ")
age = int(input("Your age: "))  # int() converts the typed text to a number
print(f"Hello {name}, next year you will be {age + 1}")
