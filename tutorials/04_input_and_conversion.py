"""
TUTORIAL 04 — Input and conversion
LEARN TWO THINGS: input(); converting text into numbers.
"""
# THING 1: INPUT
name = input("What is your name? ")
print("Hello,", name)
# input() always returns a string, even if the user types digits.

# THING 2: TYPE CONVERSION
age_text = input("How old are you? ")
age = int(age_text)              # Convert digit text to an integer.
next_year = age + 1
print(f"Next year you will be {next_year}.")

# For decimal input, use float(input(...)).
# Invalid text such as "abc" cannot be converted with int().
# EXPERIMENT: ask for two numbers and print their sum.
# CHECK: Why must we convert input before doing arithmetic?
