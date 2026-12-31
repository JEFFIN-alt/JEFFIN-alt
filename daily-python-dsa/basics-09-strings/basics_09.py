"""Basics 09 - Strings (text, letter by letter)
31 Dec 2026 - Python from zero

Run me:  python basics_09.py
"""

# --- 1. Indexing: pick one letter (counting starts at 0!) ---
name = "Jeffin"
#        J  e  f  f  i  n
# index: 0  1  2  3  4  5

print(name[0])    # J  <- first letter is index 0
print(name[1])    # e
print(name[5])    # n  <- last letter
print(name[-1])   # n  <- -1 means "last one"
print(len(name))  # 6  <- len = length, how many letters

# --- 2. Slicing: cut out a piece, name[start:stop] ---
# Includes start, stops BEFORE stop (same rule as range).
print(name[0:3])  # Jef  <- indexes 0, 1, 2
print(name[3:])   # fin  <- from index 3 to the end
print(name[:2])   # Je   <- from the start to before index 2

# --- 3. Methods: built-in cleaning tools (dot + name + ()) ---
word = "  Hello Da  "

print(word.strip())          # Hello Da   <- removes spaces from both ends
print(word.strip().upper())  # HELLO DA   <- upper() = ALL CAPS
print("JEFFIN".lower())      # jeffin     <- lower() = all small
print("aqua flow".replace(" ", "-"))  # aqua-flow

# Methods return a NEW string, the original is untouched.
# Save the result if you want to keep it:
clean = word.strip()
print(clean)  # Hello Da

# --- 4. f-strings: variables inside text ---
# f before the quote, { } around the variable.
score = 8
print(f"{name} scored {score} out of 10")

# --- Self-checks (if any line below is wrong, Python stops with an error) ---
assert name[0] == "J"
assert name[-1] == "n"
assert len(name) == 6
assert name[0:3] == "Jef"
assert name[3:] == "fin"
assert name[:2] == "Je"
assert word.strip() == "Hello Da"
assert word.strip().upper() == "HELLO DA"
assert "JEFFIN".lower() == "jeffin"
assert "aqua flow".replace(" ", "-") == "aqua-flow"
assert word == "  Hello Da  "  # original unchanged by methods

print("All checks passed. Basics 09 done!")
