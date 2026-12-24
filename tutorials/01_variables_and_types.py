"""
TUTORIAL 01 — Variables and data types
======================================

LEARN TWO THINGS
1. Variables: names that refer to values.
2. Basic data types: int, float, str, and bool.

Run:
    python 01_variables_and_types.py

A variable is a name bound to an object/value. The = sign assigns a value;
it does not mean "is equal to" in the mathematical sense.

Python is dynamically typed: you do not declare a variable's type first.
The type belongs to the value, and type(value) lets you inspect it.
"""

# THING 1: VARIABLES
student_name = "Oz"
completed_lessons = 3

print("Student:", student_name)
print("Lessons completed:", completed_lessons)

# Reassignment: the same name can refer to a different value later.
completed_lessons = completed_lessons + 1
print("After one more lesson:", completed_lessons)

# THING 2: BASIC DATA TYPES
age = 18                    # int: whole number
height_m = 1.72             # float: number with a fractional part
language = "Python"         # str: text
is_learning = True          # bool: True or False

print("\\nTypes:")
print(type(age))
print(type(height_m))
print(type(language))
print(type(is_learning))

# Convert values when appropriate.
age_as_text = str(age)
height_as_whole_number = int(height_m)  # int(1.72) becomes 1; it truncates.

print("\\nConverted values:")
print(age_as_text, type(age_as_text))
print(height_as_whole_number, type(height_as_whole_number))

# EXPERIMENT
# 1. Change the values above and run the file again.
# 2. Add a variable called favorite_subject.
# 3. Print its value and its type.
# 4. Try int("hello") and observe the error. Why can't Python convert it?

# CHECK YOUR UNDERSTANDING
# A. What is the difference between 7 and "7"?
# B. What type is 4.0?
# C. What does = do in an assignment?
