"""
TUTORIAL 09 — Dictionaries
LEARN TWO THINGS: key-value storage; safe lookup and iteration.
"""
# THING 1: KEY-VALUE PAIRS
student = {"name": "Mina", "score": 92, "passed": True}
print(student["name"])
student["score"] = 96             # Update a value.
student["grade"] = "A"            # Add a new key.
print(student)

# THING 2: LOOKUP AND ITERATION
print(student.get("school", "Not supplied"))  # Safe missing-key lookup.
for key, value in student.items():
    print(key, "->", value)

# Keys are unique. A later assignment to an existing key replaces its value.
# EXPERIMENT: make a dictionary describing a book and print every pair.
# CHECK: Why can get("missing") be safer than dictionary["missing"]?
