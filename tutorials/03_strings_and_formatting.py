"""
TUTORIAL 03 — Strings and formatting
LEARN TWO THINGS: string operations; f-string formatting.
"""
# THING 1: STRINGS
first = "Ada"
last = "Lovelace"
full = first + " " + last       # Concatenation joins strings.
print(full)
print("ha" * 3)                 # Repetition.
print(full.upper())
print(full.lower())
print(full.replace("Ada", "Augusta"))
print(full[0], full[-1])        # Indexing: first and last character.
print(full[0:3])                # Slicing: start included, end excluded.
print(len(full))                # Number of characters.

# THING 2: F-STRINGS
age = 28
pi = 3.14159265
print(f"{full} is {age} years old.")
print(f"Pi to 2 decimal places: {pi:.2f}")

# EXPERIMENT: print the middle of your own name using slicing.
# CHECK: Why does "Python"[0:2] return "Py" rather than "Pyt"?
