"""
TUTORIAL 10 — Functions
LEARN TWO THINGS: defining/calling functions; parameters and return values.
"""
# THING 1: DEFINE AND CALL
def greet():
    print("Welcome to Python!")

greet()                           # Calling executes the function body.

# THING 2: PARAMETERS AND RETURN
def rectangle_area(width, height):
    return width * height         # Send a result back to the caller.

area = rectangle_area(4, 6)
print("Area:", area)

def power(base, exponent=2):      # Default argument.
    return base ** exponent

print(power(5))                   # Uses exponent=2.
print(power(2, 5))

# EXPERIMENT: write a function that converts Celsius to Fahrenheit.
# Formula: F = C * 9/5 + 32.
# CHECK: How is print() different from return?
