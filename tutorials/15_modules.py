"""
TUTORIAL 15 — Modules
LEARN TWO THINGS: importing modules; making your own reusable module.
"""
# THING 1: IMPORT A STANDARD-LIBRARY MODULE
import math
import random

print(math.sqrt(81))
print(math.pi)
print(random.randint(1, 6))

# THING 2: YOUR OWN MODULE
# Create a sibling file named helpers.py containing:
# def double(value):
#     return value * 2
#
# Then uncomment:
# import helpers
# print(helpers.double(12))
#
# A module is a Python file that can provide functions, values, and classes.
# EXPERIMENT: create helpers.py and import one function from it.
# CHECK: What does "import math" make available?
