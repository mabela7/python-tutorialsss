"""
TUTORIAL 12 — Errors and debugging
LEARN TWO THINGS: common error types; try/except and deliberate debugging.
"""
# THING 1: RECOGNIZE ERRORS
# SyntaxError: Python cannot parse the code.
# NameError: a name has not been defined.
# TypeError: an operation has incompatible types.
# ValueError: the type is acceptable but the value is not.
# IndexError: a sequence index is outside its valid range.

# Uncomment one line at a time to inspect an error:
# print(unknown_name)
# print("age" + 4)
# print(int("hello"))
# print([10, 20][5])

# THING 2: HANDLE EXPECTED ERRORS
raw = "42"
try:
    number = int(raw)
except ValueError:
    print("Please provide a whole number.")
else:
    print("Converted:", number)
finally:
    print("Conversion attempt finished.")

# Debugging method: read the final traceback line, inspect the named line,
# print intermediate values, and reduce the problem to a tiny example.
# EXPERIMENT: change raw to "forty-two".
# CHECK: Why should we catch ValueError instead of every possible exception?
