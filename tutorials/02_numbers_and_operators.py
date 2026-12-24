"""
TUTORIAL 02 — Numbers and operators
LEARN TWO THINGS: arithmetic operators; comparison operators.
Run: python 02_numbers_and_operators.py
"""
# THING 1: ARITHMETIC
a, b = 17, 5
print("addition:", a + b)
print("subtraction:", a - b)
print("multiplication:", a * b)
print("division:", a / b)       # Always produces a float.
print("floor division:", a // b) # Quotient rounded down.
print("remainder:", a % b)       # What is left after division.
print("power:", a ** b)

# THING 2: COMPARISONS
print(a > b, a < b, a == b, a != b, a >= b, a <= b)
# Comparisons produce bool values: True or False.

# EXPERIMENT: change a and b. Predict a // b and a % b before running.
# CHECK: What is 17 % 5? Why is 17 / 5 different from 17 // 5?
