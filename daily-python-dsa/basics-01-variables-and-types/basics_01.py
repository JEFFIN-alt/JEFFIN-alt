"""Basics 01 — Variables, types & printing."""

name = "Jeffin"       # str
age = 21              # int
cgpa = 6.83           # float
is_student = True     # bool

print(name)
print("My CGPA is", cgpa)
print(f"{name} is {age} years old")

# Type conversion (input() always returns str, so convert it)
marks = int("42")
assert marks == 42
assert type(age) is int
assert type(cgpa) is float
assert 10 // 3 == 3
assert 10 % 3 == 1
assert 2 ** 3 == 8
print("All checks passed ✅")
