# ============================================================
#  LESSON 1 - Your first drawing
#  Goal: draw two points and the line through them.
#  Run it, look at the picture, then change the numbers.
# ============================================================

# "import" loads a toolbox someone else wrote.
# matplotlib.pyplot is the drawing toolbox. We nickname it "plt".
import matplotlib.pyplot as plt

# A VARIABLE is a name that stores a value.
# Here each point is stored as a pair of numbers (x, y).
A = (1, 1)
B = (5, 3)

# Make an empty drawing sheet.
# "fig" is the whole sheet, "ax" is the area we draw on.
fig, ax = plt.subplots()

# Draw the line from A to B.
# plot() wants all the x values in one list, then all the y values.
ax.plot([A[0], B[0]], [A[1], B[1]], color="blue")
#        ^ A[0] means "the first number inside A" (its x).
#          Python counts from 0, so A[1] is the second number (its y).

# Draw the two points as dots.
ax.scatter([A[0], B[0]], [A[1], B[1]], color="red")

# Write labels next to the points.
ax.text(A[0], A[1] + 0.2, "A")
ax.text(B[0], B[1] + 0.2, "B")

# Make 1 unit across the same size as 1 unit up, like squared paper.
ax.set_aspect("equal")
ax.margins(0.2)          # leave some space around the edges
ax.set_title("Lesson 1: a line through two points")

# Save the picture to a file, then show it in a window.
plt.savefig("lesson1.png")
plt.show()

# ------------------------------------------------------------
#  TRY THIS:
#  1. Change B to (5, -2). Run again. What happens?
#  2. Add a third point C = (3, 4) and draw a line from B to C.
#  3. Change color="blue" to color="green".
# ------------------------------------------------------------
