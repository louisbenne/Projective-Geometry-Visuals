# ============================================================
#  LESSON 3 - Point-to-point projective correspondence
#  (your Drawing 3)
#
#  Two perspective correspondences, one after the other:
#     line a  --(through N)-->  line b  --(through M)-->  line c
#  The points in a and c are in PROJECTIVE correspondence:
#  the lines A1C1, A2C2 ... do NOT all meet in one point.
#
#  New idea: we can reuse a recipe (function) inside another one.
# ============================================================

import numpy as np
import matplotlib.pyplot as plt

# ---- same tools as Lesson 2 ----
def pt(x, y):        return np.array([x, y, 1.0])
def join(P, Q):      return np.cross(P, Q)
def meet(l, m):      return np.cross(l, m)
def xy(P):           return P[0] / P[2], P[1] / P[2]

def draw_segment(ax, P, Q, colour, width=0.8):
    (x1, y1), (x2, y2) = xy(P), xy(Q)
    ax.plot([x1, x2], [y1, y2], color=colour, linewidth=width)

def draw_point(ax, P, colour, label):
    x, y = xy(P)
    ax.scatter([x], [y], color=colour, zorder=5)
    ax.text(x + 0.1, y + 0.15, label, fontsize=9)


# ---- a NEW recipe built from the old ones ----
def perspective(P, centre, target_line):
    """Send point P through the centre onto the target line.
    This is ONE perspective correspondence."""
    return meet(join(centre, P), target_line)


# ---------- THE CONSTRUCTION ----------
line_a = join(pt(-6, 4), pt(6, 4))     # line a (top)
line_b = join(pt(-6, 0), pt(6, 1))     # line b (middle)
line_c = join(pt(-6, -4), pt(6, -3))   # line c (bottom)

N = pt(-1, 2)      # centre between a and b
M = pt(2, -2)      # centre between b and c

A_points = [pt(-4, 4), pt(-2, 4), pt(0, 4), pt(2, 4)]

fig, ax = plt.subplots(figsize=(7, 7))
for left, right in [((-6, 4), (6, 4)), ((-6, 0), (6, 1)), ((-6, -4), (6, -3))]:
    draw_segment(ax, pt(*left), pt(*right), "black", 1.2)
draw_point(ax, N, "orange", "N")
draw_point(ax, M, "orange", "M")

for number, A in enumerate(A_points, start=1):
    B = perspective(A, N, line_b)      # a -> b through N
    C = perspective(B, M, line_c)      # b -> c through M
    draw_segment(ax, A, B, "lightgrey")
    draw_segment(ax, B, C, "lightgrey")
    draw_segment(ax, A, C, "tab:green", 0.6)   # the pair A-C
    draw_point(ax, A, "red", f"A{number}")
    draw_point(ax, B, "purple", f"B{number}")
    draw_point(ax, C, "blue", f"C{number}")

ax.set_aspect("equal")
ax.axis("off")
ax.set_title("Lesson 3: two perspectivities make one projectivity\n"
             "(green lines A-C do not meet in one point)")
plt.savefig("lesson3.png")
plt.show()

# ------------------------------------------------------------
#  TRY THIS:
#  1. Move M so that the green lines DO all meet in one point.
#     (Hint: what if M, N and the point where a meets c are in a line?)
#  2. Add a third centre and a line d: a -> b -> c -> d.
# ------------------------------------------------------------
