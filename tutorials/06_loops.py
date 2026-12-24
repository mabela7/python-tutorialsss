"""
TUTORIAL 06 — Loops
LEARN TWO THINGS: for loops; while loops and loop control.
"""
# THING 1: FOR
for number in range(1, 6):       # 1, 2, 3, 4, 5; stop value is excluded.
    print(number)
for letter in "Python":
    print(letter)

# THING 2: WHILE, BREAK, CONTINUE
count = 0
while count < 5:
    count += 1                   # Same as count = count + 1.
    if count == 3:
        continue                 # Skip the rest of this iteration.
    if count == 5:
        break                    # Exit the loop completely.
    print("count:", count)

# EXPERIMENT: calculate the sum of integers from 1 to 100.
# CHECK: Why would a while loop that never changes its condition run forever?
