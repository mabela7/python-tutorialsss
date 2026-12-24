"""
TUTORIAL 16 — NumPy arrays
LEARN TWO THINGS: ndarray creation/shape; vectorized calculations and indexing.
Install if needed: python -m pip install numpy
"""
import numpy as np

# THING 1: CREATE ARRAYS AND READ SHAPE
pixels = np.array([[0, 50, 100], [150, 200, 255]], dtype=np.uint8)
print(pixels)
print("shape:", pixels.shape)     # (2, 3): 2 rows, 3 columns.
print("dimensions:", pixels.ndim)
print("data type:", pixels.dtype)
print("pixel at row 1, col 2:", pixels[1, 2])

# THING 2: VECTOR OPERATIONS
normalized = pixels / 255.0      # Every element divided by 255.
brighter = np.clip(pixels.astype(float) + 30, 0, 255)
print(normalized)
print(brighter)

# Unlike a Python list, an ndarray supports efficient element-wise math.
# EXPERIMENT: create a 3x3 array and multiply every value by 2.
# CHECK: What does shape=(28, 28) tell you about a grayscale image?
