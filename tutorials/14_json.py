"""
TUTORIAL 14 — JSON
LEARN TWO THINGS: serialize Python data; parse JSON from a file.
"""
import json
from pathlib import Path

# THING 1: PYTHON OBJECT -> JSON TEXT
profile = {"name": "Mina", "lessons": [1, 2, 3], "active": True}
json_text = json.dumps(profile, indent=2)
print(json_text)

# THING 2: SAVE AND LOAD
path = Path("profile.json")
path.write_text(json_text, encoding="utf-8")
loaded_profile = json.loads(path.read_text(encoding="utf-8"))
print(loaded_profile["lessons"])

# dumps/loads work with strings; dump/load work directly with file objects.
# JSON supports objects, arrays, strings, numbers, booleans, and null.
# EXPERIMENT: save a 2D list such as [[0, 1], [1, 0]] and load it again.
# CHECK: Why is JSON useful for saving pixel arrays or settings?
