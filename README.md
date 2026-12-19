# Projective Geometry in Python — a beginner's guide

This folder teaches you to turn your hand-drawn projective geometry
constructions into Python code, **starting from zero**. You don't need
to have coded before.

Work through the lessons in order. Each one adds one new idea.

| File | What it draws | New idea |
|---|---|---|
| `01_first_drawing.py` | A line through two points | Variables, drawing with matplotlib |
| `02_perspective_correspondence.py` | Your Drawing 1 (Sun point S) | Functions, lists, loops, `join` and `meet` |
| `03_projective_correspondence.py` | Your Drawing 3 (centres N and M) | Building new functions from old ones |
| `04_measures_and_curves.py` | Breathing, growth, step and circling measures; ellipse vs spiral | Points at infinity, repeating a step many times |
| `05_my_drawing_template.py` | A blank page with all the tools | Make your own drawing |

---

## Part 1 — Getting set up (do this once)

The easiest way to start is **Thonny**, a free program made for beginners.
It comes with Python included, so there's only one thing to install.

1. Go to **thonny.org** and download Thonny for your computer (Windows or Mac).
2. Install it like any other program and open it.
3. Install the two toolboxes these files need:
   - In Thonny, click **Tools → Manage packages…**
   - Type `numpy`, click **Search**, then **Install**.
   - Do the same for `matplotlib`.
4. Click **File → Open…** and open `01_first_drawing.py` from this folder.
5. Click the green **Run** button (▶). A window should appear with your drawing.

> **Tip:** Keep all the files in this folder together. Each one saves its
> picture (e.g. `lesson2.png`) into the same folder when you run it.

*Already have Python another way?* Open a terminal in this folder and type
`pip install numpy matplotlib`, then `python 01_first_drawing.py`.

---

## Part 2 — The Python you need (just six ideas)

You only need a handful of ideas to read every file here.

**1. Comments.** Anything after `#` is a note for humans. Python ignores it.
```python
# this is a comment
```

**2. Variables** store a value under a name.
```python
S = pt(0, 6)      # "S" now means the point (0, 6)
```

**3. Functions** are reusable recipes. `def` creates one; `return` gives the answer back.
```python
def join(P, Q):
    return np.cross(P, Q)
```
After that, `join(A, B)` means "the line through A and B".

**4. Lists** hold several things in order, inside square brackets.
```python
A_points = [pt(-3, 2.8), pt(-1, 2.6), pt(1, 2.4)]
```

**5. Loops** repeat steps for every item — exactly like "Repeat" in your write-ups.
```python
for A in A_points:
    C = meet(join(S, A), line_c)
```
The indented lines (4 spaces in) are what gets repeated. **Indentation matters in Python.**

**6. Imports** load toolboxes other people wrote.
```python
import numpy as np                 # maths
import matplotlib.pyplot as plt    # drawing
```

---

## Part 3 — How the geometry works

### Your two straightedge moves become two functions

Every construction in your projective geometry module uses only two moves:

| By hand | In code |
|---|---|
| Lay the ruler through two points and draw the line | `join(P, Q)` |
| Mark where two lines cross | `meet(l, m)` |

So a step from your notes like *"Draw a line from A1 through N, creating
point B1 in line b"* becomes one line of code:

```python
B1 = meet(join(A1, N), line_b)
```

That's the whole trick. Every drawing is built from these two moves.

### Why points have three numbers: (x, y, 1)

You'd expect a point to be `(x, y)`. Here it's stored as `(x, y, 1)`.
The extra number is called **w**. This way of storing points is called
**homogeneous coordinates**.

- An ordinary point has **w = 1**, for example `(3, 2, 1)` is the point (3, 2).
- A **point at infinity** has **w = 0**, for example `(1, 0, 0)` is the
  infinitely distant point in the horizontal direction.

This is how the code handles your *infinitely distant elements*. Two
parallel lines still `meet` — the answer just comes back with w = 0,
meaning "they meet at infinity". No dividing by zero and no special cases.

A **line** is also stored as three numbers `(a, b, c)`, meaning the line
`a·x + b·y + c = 0`.

### Why one calculation does both jobs

`join` and `meet` both use `np.cross`, a ready-made calculation called the
**cross product**. You don't need to know the arithmetic inside it. The
interesting part: **the same calculation** turns two points into a line,
*and* two lines into a point. That's the **principle of duality** from
your module (points ↔ lines), working inside the computer.

> Real computer graphics (games, 3D animation, phone cameras) use exactly
> this system of storing points with an extra w number.

---

## Part 4 — What each lesson does

### Lesson 1 — A line through two points
Plain matplotlib. Two points, one line, some labels. Change the numbers and
re-run to get used to the Run → look → change → Run cycle.

### Lesson 2 — Perspective correspondence (Drawing 1)
- Makes the Sun point `S`, line `a` and line `c` using `join`.
- Puts four points in a list.
- A **loop** goes through each point A: draws the sun line `join(S, A)`
  and finds where it hits line c with `meet`.

### Lesson 3 — Projective correspondence (Drawing 3)
- Adds a new function `perspective(P, centre, target_line)`, which is one
  perspective correspondence.
- Uses it twice: a → b through N, then b → c through M.
- The green lines join each A to its C. They **don't** all meet in one
  point. That shows two perspectivities making one projectivity.
- Notice B1–B4 come out in reverse order on line b. That's an
  **indirect** correspondence.

### Lesson 4 — Measures and curves
The `measure()` function is your breathing / growth / step construction:

```
P  →  line A P meets q at Q  →  line B Q meets p at the next P   (repeat)
```

Each panel only changes the **setup**:

| Measure | Setup in the code |
|---|---|
| Breathing | X and Y are two separate points on p |
| Growth | Y is a point at infinity, so r is parallel to p |
| Step | X and Y are the same point |
| Equal steps | X = Y is at infinity, so q and r are both parallel to p |
| Circling | Lines through a centre at 20° turns, cut by the horizon |

That's the "same algorithm, different setup" idea in action.

**The ellipse and spiral panel works differently.** It doesn't copy your
Drawings 14 and 15 line by line. Instead it repeats a 20° turn many
times. Turning only gives a closed curve. Turning *plus a little growth
each step* gives a spiral that opens out. It shows the closed-vs-open idea,
but it is not your exact hand construction. Coding that is a good challenge
(see Part 5).

---

## Part 5 — Making your own drawing

Use `05_my_drawing_template.py`. The method:

1. **Copy** the template and rename it, e.g. `drawing_14.py`.
2. **Write your hand steps as comments first**, straight from your notes:
   ```python
   # Choose a horizon line
   # Choose a centre of rotation on the other side of the horizon
   # Draw lines through the centre every 20 degrees
   ```
3. **Under each comment, write the code** using only `pt`, `join`, `meet`,
   `draw_line`, `draw_segment` and `draw_point`.
4. **Run after every step or two.** Look at the picture. Small steps make
   mistakes easy to find.
5. When a step says **"Repeat"**, that's your cue for a `for` loop.

### Challenges (easiest first)
1. **Lesson 2:** move `S` and watch the C points spread out or squeeze together.
2. **Lesson 3:** add a line `d` and a third centre: a → b → c → d.
3. **Lesson 4:** move A and B in the breathing measure. How does the spacing change?
4. **Lesson 4:** change `growth` from `1.06` to `0.95`. What does the spiral do?
5. **Big one:** code your Drawing 14 (point-woven ellipse) line by line,
   using your own steps from your write-up.

---

## Part 6 — When something goes wrong

| Message | What it usually means |
|---|---|
| `ModuleNotFoundError: No module named 'numpy'` | Install numpy (Part 1, step 3). |
| `IndentationError` | A line has the wrong number of spaces at the start. Use 4 spaces per level. |
| `NameError: name 'X' is not defined` | You used a name before creating it, or there's a spelling difference (Python cares about capitals). |
| `SyntaxError` | A missing bracket `)` or colon `:` near that line. |
| The picture is empty or a point is missing | The point might be at infinity (w = 0) or outside the visible area. Try changing `set_xlim` / `set_ylim`. |

**Reading an error:** look at the **last line** first (what went wrong) and
the **line number** just above it (where).

---

## Where this leads in computer science

- **Computer graphics:** points stored as (x, y, z, w) and points at
  infinity are how 3D engines project a scene onto a flat screen.
- **Computer vision:** your projective correspondences are called
  *homographies*. Phone scanner apps use them to flatten a photo of a page.
- **Algorithms:** each construction is a fixed set of steps plus a loop.
  Changing one value in the setup changes the whole result.
