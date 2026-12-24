"""
TUTORIAL 11 — Scope and mutability
LEARN TWO THINGS: local/global scope; mutable vs immutable objects.
"""
# THING 1: SCOPE
message = "outside"               # Global name.

def show_message():
    message = "inside"            # Local name, separate from the global one.
    print(message)

show_message()
print(message)

# THING 2: MUTABILITY
numbers = [1, 2]
alias = numbers                   # Both names refer to the same list.
alias.append(3)
print(numbers)                    # [1, 2, 3]

text = "cat"
other_text = text
other_text = other_text + "s"     # Creates a new string.
print(text, other_text)

# Lists are mutable; strings and tuples are immutable.
# EXPERIMENT: pass a list into a function and append an item inside it.
# CHECK: Why did changing alias also appear to change numbers?
