"""
TUTORIAL 05 — Conditions
LEARN TWO THINGS: if/elif/else; combining conditions with and/or/not.
"""
# THING 1: BRANCHING
temperature = 24
if temperature >= 30:
    print("Hot")
elif temperature >= 18:
    print("Comfortable")
else:
    print("Cold")
# Python checks branches from top to bottom and runs the first true branch.

# THING 2: LOGICAL OPERATORS
age = 20
has_ticket = True
if age >= 18 and has_ticket:
    print("Entry allowed")
if age < 13 or age > 100:
    print("Check age")
if not has_ticket:
    print("A ticket is required")

# EXPERIMENT: build a grade classifier: 90+ A, 80+ B, 70+ C, otherwise.
# CHECK: What changes if and is replaced by or?
