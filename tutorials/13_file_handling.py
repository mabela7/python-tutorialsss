"""
TUTORIAL 13 — File handling
LEARN TWO THINGS: reading/writing text; safe file paths and context managers.
"""
from pathlib import Path

# THING 1: WRITE AND READ
path = Path("notes.txt")
path.write_text("Python stores this text.\nSecond line.\n", encoding="utf-8")
contents = path.read_text(encoding="utf-8")
print(contents)

# THING 2: CONTEXT MANAGER
# open(..., "a") appends. with ensures the file is closed after the block.
with path.open("a", encoding="utf-8") as file:
    file.write("A third line.\n")

with path.open("r", encoding="utf-8") as file:
    for line in file:
        print("LINE:", line.rstrip())

# Modes: "r" read, "w" overwrite/create, "a" append, "x" create only.
# EXPERIMENT: create a second file and write your own learning log.
# CHECK: Why is "w" dangerous if you want to preserve old contents?
