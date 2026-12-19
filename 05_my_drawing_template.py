# ============================================================
#  YOUR OWN DRAWING - template
#  Copy this file, rename it (e.g. drawing_14.py) and build
#  one of your constructions step by step.
#  Write your hand-drawn steps as comments first, then turn
#  each comment into a line of code underneath it.
# ============================================================

import numpy as np
import matplotlib.pyplot as plt
np.seterr(all="ignore")

# ---------- toolbox (don't change these) ----------
def pt(x, y):              return np.array([x, y, 1.0])     # ordinary point
def pt_at_infinity(dx, dy): return np.array([dx, dy, 0.0])  # point at infinity in direction (dx, dy)
def join(P, Q):            return np.cross(P, Q)            # line through two points
def meet(l, m):            return np.cross(l, m)            # point where two lines cross
def xy(P):                 return P[0] / P[2], P[1] / P[2]  # back to ordinary (x, y)

def draw_line(ax, l, colour="black", width=1.0):
    """Draw a whole line l (it runs right across the picture)."""
    a, b, c = l
    if abs(b) > 1e-9:
        xs = np.array([-20, 20])
        ax.plot(xs, -(a * xs + c) / b, color=colour, linewidth=width)
    else:
        ax.axvline(-c / a, color=colour, linewidth=width)

def draw_segment(ax, P, Q, colour="lightgrey", width=0.6):
    """Draw only the piece between two points."""
    (x1, y1), (x2, y2) = xy(P), xy(Q)
    ax.plot([x1, x2], [y1, y2], color=colour, linewidth=width)

def draw_point(ax, P, colour="black", label=""):
    x, y = xy(P)
    ax.scatter([x], [y], color=colour, s=20, zorder=5)
    ax.text(x + 0.1, y + 0.15, label, fontsize=9)


# ---------- your construction ----------
fig, ax = plt.subplots(figsize=(8, 7))

# Step 1: choose the horizon line p
p = join(pt(-5, 0), pt(5, 0))
draw_line(ax, p)

# Step 2: choose a point A
A = pt(-2, 3)
draw_point(ax, A, "red", "A")

# Step 3: ... write your next step here as a comment, then the code


# ---------- finish ----------
ax.set_xlim(-8, 8)       # how much of the page to show, left to right
ax.set_ylim(-6, 6)       # bottom to top
ax.set_aspect("equal")
ax.axis("off")
ax.set_title("My drawing")
plt.savefig("my_drawing.png", dpi=130)
plt.show()
