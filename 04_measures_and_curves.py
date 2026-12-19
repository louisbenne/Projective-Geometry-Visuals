"""
LESSON 4 - Measures of a line, and closed vs open curves
--------------------------------------------------------
This is the full program. It uses the same join and meet tools as
Lessons 2 and 3, plus one new idea: points at infinity (w = 0).
Every construction uses only two operations, just like a straightedge:
    join(P, Q)  -> the line through two points
    meet(l, m)  -> the point where two lines cross

Points and lines are stored in *homogeneous coordinates* (x, y, w).
A point with w = 0 is a point at infinity, so parallel lines still meet,
exactly as in projective geometry. This is the same trick used in
computer graphics engines.
"""

import numpy as np
import matplotlib.pyplot as plt

# Points at infinity make Python try to divide by 0 in a few places.
# That's expected here, so we ask numpy not to print warnings about it.
np.seterr(all="ignore")


# ---------- the two straightedge operations ----------

def pt(x, y):
    """An ordinary point."""
    return np.array([x, y, 1.0])

def pt_at_infinity(dx, dy):
    """A point at infinity in direction (dx, dy)."""
    return np.array([dx, dy, 0.0])

def join(P, Q):
    """The line through points P and Q."""
    return np.cross(P, Q)

def meet(l, m):
    """The point where lines l and m cross."""
    return np.cross(l, m)

def xy(P):
    """Convert back to ordinary (x, y) for plotting."""
    return P[0] / P[2], P[1] / P[2]


# ---------- drawing helpers ----------

def draw_line(ax, l, colour="grey", lw=0.6, xlim=(-10, 10)):
    a, b, c = l  # line: a*x + b*y + c = 0
    if abs(b) > 1e-9:
        xs = np.array(xlim)
        ax.plot(xs, -(a * xs + c) / b, color=colour, lw=lw)
    else:
        ax.axvline(-c / a, color=colour, lw=lw)

def draw_point(ax, P, colour="black", label=None, size=20):
    x, y = xy(P)
    ax.scatter([x], [y], color=colour, s=size, zorder=5)
    if label:
        ax.annotate(label, (x, y), textcoords="offset points",
                    xytext=(4, 4), fontsize=8)

def setup(ax, title):
    ax.set_title(title, fontsize=10)
    ax.set_aspect("equal")
    ax.set_xlim(-8, 8)
    ax.set_ylim(-1.5, 5)
    ax.axis("off")


# ---------- a measure on line p, built from two perspectivities ----------

def measure(ax, X, Y, q, r, A, B, P0, steps, title):
    """
    p is the line through the invariant points X and Y.
    q is a line through X, r is a line through Y, A and B lie in r.
    One step:  P -> (line AP meets q at Q) -> (line BQ meets p at P_next)
    """
    p = join(pt(0, 0), pt(1, 0))   # line p (the x-axis)
    setup(ax, title)
    for l, c in [(p, "black"), (q, "tab:blue"), (r, "tab:red")]:
        draw_line(ax, l, colour=c, lw=1.0)
    draw_point(ax, A, "tab:red", "A")
    draw_point(ax, B, "tab:red", "B")
    if X[2] != 0:
        draw_point(ax, X, "black", "X")
    if Y[2] != 0 and not np.allclose(np.cross(X, Y), 0):
        draw_point(ax, Y, "black", "Y")

    P = P0
    for i in range(steps):
        Q = meet(join(A, P), q)
        P_next = meet(join(B, Q), p)
        for S, T in [(A, P), (B, P_next)]:
            if abs(S[2]) > 1e-9 and abs(T[2]) > 1e-9:
                (x1, y1), (x2, y2) = xy(S), xy(T)
                ax.plot([x1, x2], [y1, y2], color="lightgrey", lw=0.5)
        draw_point(ax, P, "tab:green", str(i + 1), size=15)
        P = P_next


# ---------- the figure ----------

fig, axes = plt.subplots(2, 3, figsize=(15, 9))
p_y = 0  # line p is the x-axis

# 1. Breathing measure: two separate invariant points X and Y
X, Y = pt(-6, p_y), pt(6, p_y)
q = join(X, pt(-2, 4))
r = join(Y, pt(-2, 4.5))
A = meet(r, join(pt(-1, 0), pt(-1, 1)))
B = meet(r, join(pt(0.3, 0), pt(0.3, 1)))
measure(axes[0, 0], X, Y, q, r, A, B, pt(-5.2, p_y), 14,
        "Breathing measure\n(invariant points X and Y)")

# 2. Growth measure: Y moves to infinity, so r is parallel to p
X = pt(-6, p_y)
Y = pt_at_infinity(1, 0)
q = join(X, pt(-2, 4))
r = join(pt(0, 3), pt(1, 3))          # parallel to p
B, A = pt(-4.5, 3), pt(-3.9, 3)
measure(axes[0, 1], X, Y, q, r, A, B, pt(-5.5, p_y), 9,
        "Growth measure\n(Y at infinity: r parallel to p)")

# 3. Step measure: X and Y coincide, so p, q, r all meet in XY
X = pt(6, p_y)
q = join(X, pt(-6, 2))
r = join(X, pt(-6, 4))
B, A = meet(r, join(pt(-4, 0), pt(-4, 1))), meet(r, join(pt(-3.5, 0), pt(-3.5, 1)))
measure(axes[0, 2], X, X, q, r, A, B, pt(-7, p_y), 12,
        "Step measure\n(X and Y coincide)")

# 4. Step measure with equal steps: XY at infinity, q and r parallel to p
X = pt_at_infinity(1, 0)
q = join(pt(0, 2), pt(1, 2))
r = join(pt(0, 4), pt(1, 4))
B, A = pt(-6, 4), pt(-5, 4)
measure(axes[1, 0], X, X, q, r, A, B, pt(-7.5, p_y), 15,
        "Step measure with equal steps\n(q and r parallel to p)")

# 5. Circling measure: lines through a centre, every 20 degrees, cut p
ax = axes[1, 1]
setup(ax, "Equiangular circling measure\n(20° turns from a centre of rotation)")
ax.set_ylim(-4, 3)
p = join(pt(0, p_y), pt(1, p_y))
O = pt(0, -3)
draw_line(ax, p, "black", 1.0)
draw_point(ax, O, "tab:red", "centre")
for k in range(9):
    angle = np.radians(20 * k)
    ray = join(O, pt(np.cos(angle), -3 + np.sin(angle)))
    H = meet(ray, p)
    draw_line(ax, ray, "lightgrey", 0.5)
    if abs(H[2]) > 1e-9 and abs(xy(H)[0]) < 8:
        draw_point(ax, H, "tab:green", str(k), size=15)


# 6. Ellipse vs spiral: repeat one transformation of the plane
ax = axes[1, 2]
setup(ax, "Closed vs open: ellipse and spiral\n(same 20° circling, spiral adds growth)")
ax.set_xlim(-6, 6)
ax.set_ylim(-5, 6)

def turn(theta, growth=1.0):
    c, s = np.cos(theta), np.sin(theta)
    return np.array([[growth * c, -growth * s, 0],
                     [growth * s,  growth * c, 0],
                     [0, 0, 1]])

# A perspective "view" of the plane, so circles appear as ellipses
H = np.array([[1.0, 0.2, 0.0],
              [0.1, 0.8, 0.0],
              [0.0, 0.08, 1.0]])
Hinv = np.linalg.inv(H)

for growth, colour, start in [(1.00, "tab:blue", pt(2.5, 0)),
                              (1.06, "tab:orange", pt(0.5, 0))]:
    M = H @ turn(np.radians(20), growth) @ Hinv
    P = H @ start
    pts = []
    for _ in range(18 if growth == 1 else 40):
        pts.append(xy(P))
        P = M @ P
    pts = np.array(pts)
    closed = np.vstack([pts, pts[:1]]) if growth == 1 else pts
    ax.plot(closed[:, 0], closed[:, 1], color=colour, lw=1.2)
    ax.scatter(pts[:, 0], pts[:, 1], color=colour, s=10)
ax.text(-5.8, -4.6, "blue: closed rotation (ellipse)\norange: opens out (spiral)",
        fontsize=8)

plt.tight_layout()
plt.savefig("lesson4.png", dpi=130)
print("Saved lesson4.png")
plt.show()
