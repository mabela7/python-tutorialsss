"""
TUTORIAL 20 — Mini data report
LEARN TWO THINGS: summarize a dataset; visualize and export a result.
Install: python -m pip install numpy matplotlib
"""
import json
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

# THING 1: LOAD, INSPECT, AND SUMMARIZE DATA
# Example measurements; replace these with your own data.
measurements = np.array([12, 15, 14, 18, 20, 17, 16], dtype=float)
report = {
    "count": int(measurements.size),
    "mean": float(np.mean(measurements)),
    "minimum": float(np.min(measurements)),
    "maximum": float(np.max(measurements)),
    "standard_deviation": float(np.std(measurements)),
}
print(report)

# THING 2: VISUALIZE AND EXPORT
plt.plot(measurements, marker="o")
plt.title("Measurement report")
plt.xlabel("Sample")
plt.ylabel("Measurement")
plt.grid(True)
plt.savefig("report.png", dpi=160, bbox_inches="tight")
Path("report.json").write_text(json.dumps(report, indent=2), encoding="utf-8")
plt.show()

# Final challenge: read values from a JSON file, calculate statistics,
# create a graph, and save both the graph and a JSON summary.
# CHECK: Why convert NumPy results to int/float before JSON serialization?
