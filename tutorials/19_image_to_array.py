"""
TUTORIAL 19 — Image to array and back
LEARN TWO THINGS: image pixels as arrays; saving/reconstructing an image.
Install: python -m pip install pillow numpy
"""
from PIL import Image
import numpy as np

# Put a picture named input.jpg beside this script.
# THING 1: IMAGE -> PIXEL ARRAY
image = Image.open("input.jpg").convert("RGB")
pixels = np.array(image)
print("shape:", pixels.shape)     # (height, width, 3) for RGB.
print("top-left RGB pixel:", pixels[0, 0])
print("pixel data type:", pixels.dtype)

# THING 2: ARRAY -> IMAGE
# Keep RGB values in 0..255 and use uint8 for a standard 8-bit image.
reconstructed = Image.fromarray(pixels.astype(np.uint8), mode="RGB")
reconstructed.save("reconstructed.png")

# Grayscale has shape (height, width), not (height, width, 3).
# To normalize for machine learning: normalized = pixels.astype(float) / 255.
# EXPERIMENT: resize to 28x28, convert to grayscale, print its shape, save it.
# CHECK: In an RGB array, what does the final dimension of size 3 represent?
