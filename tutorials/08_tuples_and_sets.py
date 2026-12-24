"""
TUTORIAL 08 — Tuples and sets
LEARN TWO THINGS: immutable tuples; unique-value sets.
"""
# THING 1: TUPLES
point = (4, 9)
x, y = point                     # Unpacking.
print("x =", x, "y =", y)
# Tuples are ordered, but their elements cannot be reassigned.
# Try: point[0] = 7  -> TypeError.

# THING 2: SETS
tags = {"python", "math", "python", "art"}
print(tags)                      # Duplicates disappear.
tags.add("physics")
tags.discard("art")
print("python" in tags)
a = {1, 2, 3}
b = {3, 4, 5}
print("union:", a | b)
print("intersection:", a & b)

# EXPERIMENT: use a set to remove duplicates from a list.
# CHECK: Which structure is better for a fixed coordinate pair, and why?
