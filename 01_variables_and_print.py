"""
PYTHON TUTORIAL 01
Two ideas: variables and print()

A variable is a name that refers to a value.
print() displays information in the terminal.
"""

# IDEA 1: VARIABLES
# The equals sign (=) assigns the value on the right to the name on the left.
name = "Oz"
age = 18
height_m = 1.75

# Strings are text; integers are whole numbers; floats are decimal numbers.
# These values can be reused by referring to their variable names.
print(name)
print(age)
print(height_m)

# IDEA 2: print()
# print() displays one or more values.
print("Hello, Python!")

# Separate values passed to print() are displayed with spaces between them.
print("My name is", name, "and I am", age, "years old.")

# f-strings let us insert variable values directly into text.
print(f"My name is {name}.")
print(f"I am {age} years old and {height_m} metres tall.")

# TRY IT:
# 1. Change the name, age, and height values.
# 2. Add a variable called favourite_subject.
# 3. Print a sentence that uses all four variables.
