"""
TUTORIAL 18 — Matplotlib 3D
LEARN TWO THINGS: 3D axes; plotting a 3D curve and surface.
Install: python -m pip install numpy matplotlib
"""
import numpy as np
import matplotlib.pyplot as plt

# THING 1: 3D AXES AND A CURVE
fig = plt.figure()
ax = fig.add_subplot(111, projection="3d")
t = np.linspace(0, 8 * np.pi, 300)
x = np.cos(t)
y = np.sin(t)
z = t
ax.plot(x, y, z)
ax.set_xlabel("X")
ax.set_ylabel("Y")
ax.set_zlabel("Z")
ax.set_title("3D helix")

# THING 2: A SURFACE (run this as a separate figure)
fig2 = plt.figure()
surface_ax = fig2.add_subplot(111, projection="3d")
xv = np.linspace(-3, 3, 60)
yv = np.linspace(-3, 3, 60)
X, Y = np.meshgrid(xv, yv)
Z = np.sin(np.sqrt(X**2 + Y**2))
surface_ax.plot_surface(X, Y, Z)
surface_ax.set_title("Ripple surface")
plt.savefig("3d_surface.png", dpi=160, bbox_inches="tight")
plt.show()

# EXPERIMENT: change the equation for Z and rotate the plot.
# CHECK: What does meshgrid create, and why does plot_surface need it?
