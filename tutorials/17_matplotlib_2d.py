"""
TUTORIAL 17 — Matplotlib 2D plots
LEARN TWO THINGS: line plots; labels, grids, and saving an image.
Install: python -m pip install matplotlib
"""
import matplotlib.pyplot as plt

# THING 1: LINE PLOT
time = [0, 1, 2, 3, 4]
distance = [0, 2, 8, 18, 32]
plt.plot(time, distance, marker="o", label="distance")
# THING 2: MAKE THE GRAPH READABLE AND SAVE IT
plt.title("Distance over time")
plt.xlabel("Time (s)")
plt.ylabel("Distance (m)")
plt.grid(True)
plt.legend()
plt.savefig("distance_plot.png", dpi=160, bbox_inches="tight")
plt.show()

# Other useful plots: plt.scatter(x, y), plt.bar(names, values),
# plt.hist(values), and plt.imshow(image_array).
# EXPERIMENT: plot y = x**2 for x values from -5 to 5.
# CHECK: Why should axes have labels and units?
