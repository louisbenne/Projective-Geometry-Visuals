# ============================================================
#  LESSON 2 - Point-to-point perspective correspondence
#  (your Drawing 1)
#
#  Choose a Sun point S, a line a and a line c.
#  Choose points A1..A4 in line a.
#  Draw a line from S through each A to meet line c at C.
#  A1C1, A2C2, A3C3, A4C4 are the point pairs.
#
#  New ideas in this lesson: FUNCTIONS and LOOPS.
# ============================================================

import numpy as np                 # numpy = maths toolbox, nicknamed "np"
import matplotlib.pyplot as plt


# ---------- THE TWO STRAIGHTEDGE TOOLS ----------
# A FUNCTION is a reusable recipe. "def" starts one.
# You give it inputs (in brackets) and it "return"s an answer.

def pt(x, y):
    """Make a point. We store it as (x, y, 1). The extra 1 is explained
    in the guide: it is what lets us have points at infinity later."""
    return np.array([x, y, 1.0])

def join(P, Q):
    """The LINE through two points.
    np.cross is a ready-made calculation (the 'cross product').
    You don't need to know how it works: it just does the job of a ruler."""
    return np.cross(P, Q)

def meet(l, m):
    """The POINT where two lines cross. Same calculation, other way round!
    (That's the duality of projective geometry, in one line of code.)"""
    return np.cross(l, m)

def xy(P):
    """Turn a stored point back into ordinary (x, y) for drawing."""
    return P[0] / P[2], P[1] / P[2]

def draw_segment(ax, P, Q, colour):
    """Draw a straight piece from point P to point Q."""
    (x1, y1), (x2, y2) = xy(P), xy(Q)
    ax.plot([x1, x2], [y1, y2], color=colour, linewidth=0.8)

def draw_point(ax, P, colour, label):
    x, y = xy(P)
    ax.scatter([x], [y], color=colour, zorder=5)
    ax.text(x + 0.1, y + 0.15, label, fontsize=9)


# ---------- THE CONSTRUCTION ----------

S = pt(0, 6)                       # the Sun point (centre of perspective)

line_a = join(pt(-5, 3), pt(5, 2))  # line a: through two chosen points
line_c = join(pt(-5, -2), pt(5, 0)) # line c

# A LIST holds several things in order, inside [ ].
A_points = [pt(-3, 2.8), pt(-1, 2.6), pt(1, 2.4), pt(3, 2.2)]

fig, ax = plt.subplots(figsize=(7, 6))

# Draw lines a and c (long segments so they show nicely)
draw_segment(ax, pt(-8, 3.3), pt(6, 1.9), "black")
draw_segment(ax, pt(-8, -2.6), pt(6, 0.2), "black")
draw_point(ax, S, "orange", "S")

# A LOOP repeats the same steps for every item in a list.
# enumerate() also counts for us: number = 1, 2, 3, 4
for number, A in enumerate(A_points, start=1):
    sun_line = join(S, A)          # ruler from S through A...
    C = meet(sun_line, line_c)     # ...see where it hits line c
    draw_segment(ax, S, C, "lightgrey")
    draw_point(ax, A, "red", f"A{number}")
    draw_point(ax, C, "blue", f"C{number}")

ax.set_aspect("equal")
ax.axis("off")
ax.set_title("Lesson 2: perspective correspondence from line a to line c")
plt.savefig("lesson2.png")
plt.show()

# ------------------------------------------------------------
#  TRY THIS:
#  1. Move S to pt(0, 10). How do the C points change?
#  2. Add a fifth point pt(4, 2.1) to A_points.
#  3. Make line c parallel to line a. What happens to the spacing?
# ------------------------------------------------------------
