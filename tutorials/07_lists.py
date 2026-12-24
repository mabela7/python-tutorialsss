"""
TUTORIAL 07 — Lists
LEARN TWO THINGS: creating/indexing lists; modifying and looping over lists.
"""
# THING 1: CREATE AND ACCESS
scores = [82, 91, 76, 88]
print(scores[0])                 # First item.
print(scores[-1])                # Last item.
print(scores[1:3])               # Slice: positions 1 and 2.
print(len(scores))

# THING 2: MODIFY AND ITERATE
scores.append(95)                # Add at the end.
scores[0] = 85                   # Replace an item.
scores.remove(76)                # Remove the first matching value.
for score in scores:
    print(score)
print("Highest:", max(scores))
print("Average:", sum(scores) / len(scores))

# EXPERIMENT: create a list of five favorite subjects and print each one.
# CHECK: What is the difference between append() and remove()?
