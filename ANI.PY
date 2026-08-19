import turtle
import math
import time

# =====================================================
# TWO CHILDREN GOING TO ZP SCHOOL
# 3D STYLE TURTLE ANIMATION
# =====================================================

screen = turtle.Screen()
screen.setup(1200, 700)
screen.title("Two Children Going to ZP School")
screen.bgcolor("#87CEEB")
screen.tracer(0)

t = turtle.Turtle()
t.hideturtle()
t.speed(0)


# =====================================================
# BASIC FUNCTIONS
# =====================================================

def polygon(points, color):

    t.penup()
    t.goto(points[0])

    t.color(color)
    t.begin_fill()

    for p in points[1:]:
        t.goto(p)

    t.goto(points[0])
    t.end_fill()


def circle(x, y, r, color):

    t.penup()
    t.goto(x, y - r)

    t.color(color)
    t.begin_fill()
    t.circle(r)
    t.end_fill()


# =====================================================
# SUN
# =====================================================

def draw_sun():

    circle(470, 270, 50, "#FFD700")


# =====================================================
# CLOUDS
# =====================================================

def draw_cloud(x, y):

    circle(x, y, 25, "white")
    circle(x + 30, y + 12, 32, "white")
    circle(x + 65, y, 25, "white")
    circle(x + 35, y - 8, 30, "white")


# =====================================================
# MOUNTAINS
# =====================================================

def draw_mountains():

    polygon([
        (-600, 100),
        (-400, 320),
        (-200, 100),
        (-50, 270),
        (130, 100),
        (300, 300),
        (600, 80),
        (600, -50),
        (-600, -50)
    ], "#6B8E23")


# =====================================================
# TREES
# =====================================================

def draw_tree(x, y, scale=1):

    # trunk

    polygon([
        (x, y),
        (x + 25 * scale, y),
        (x + 25 * scale, y + 100 * scale),
        (x, y + 100 * scale)
    ], "#8B4513")

    # leaves

    circle(
        x + 12 * scale,
        y + 130 * scale,
        55 * scale,
        "#228B22"
    )

    circle(
        x - 25 * scale,
        y + 115 * scale,
        40 * scale,
        "#2E8B57"
    )

    circle(
        x + 50 * scale,
        y + 115 * scale,
        40 * scale,
        "#2E8B57"
    )


# =====================================================
# ROAD
# =====================================================

def draw_road():

    # main road

    polygon([
        (-600, -300),
        (600, -230),
        (600, -80),
        (-600, -150)
    ], "#4B5563")

    # road center line

    t.color("white")
    t.pensize(6)

    for x in range(-550, 600, 130):

        t.penup()
        t.goto(x, -220 + x * 0.05)
        t.pendown()

        t.goto(x + 60, -215 + (x + 60) * 0.05)


# =====================================================
# SCHOOL
# =====================================================

def draw_school():

    # Main building

    polygon([
        (250, -70),
        (510, -70),
        (510, 110),
        (250, 110)
    ], "#F4A261")

    # 3D side wall

    polygon([
        (510, -70),
        (570, -40),
        (570, 135),
        (510, 110)
    ], "#D97745")

    # Roof

    polygon([
        (220, 110),
        (380, 210),
        (540, 110)
    ], "#B91C1C")

    # Door

    polygon([
        (350, -70),
        (410, -70),
        (410, 50),
        (350, 50)
    ], "#654321")

    # Windows

    for x in [275, 430]:

        polygon([
            (x, 10),
            (x + 50, 10),
            (x + 50, 65),
            (x, 65)
        ], "#38BDF8")

    # School board

    polygon([
        (300, 130),
        (460, 130),
        (460, 175),
        (300, 175)
    ], "#166534")

    t.penup()
    t.goto(380, 140)
    t.color("white")

    t.write(
        "ZP SCHOOL",
        align="center",
        font=("Arial", 20, "bold")
    )

    # Flag pole

    t.color("#333333")
    t.pensize(4)

    t.penup()
    t.goto(470, 175)
    t.pendown()
    t.goto(470, 270)

    # Flag

    polygon([
        (470, 270),
        (530, 250),
        (470, 230)
    ], "#FF9933")

    circle(470, 250, 5, "#000080")


# =====================================================
# CHILD
# =====================================================

def draw_child(x, y, shirt, pants, bag, step):

    # ---------------- HEAD ----------------

    circle(
        x,
        y + 125,
        22,
        "#D9A066"
    )

    # Hair

    circle(
        x - 4,
        y + 140,
        23,
        "#24120A"
    )

    # ---------------- BODY ----------------

    polygon([
        (x - 25, y + 100),
        (x + 25, y + 100),
        (x + 30, y + 40),
        (x - 30, y + 40)
    ], shirt)

    # ---------------- SCHOOL BAG ----------------

    polygon([
        (x - 35, y + 90),
        (x - 55, y + 80),
        (x - 55, y + 30),
        (x - 30, y + 35)
    ], bag)

    # ---------------- ARMS ----------------

    t.color("#D9A066")
    t.pensize(7)

    t.penup()
    t.goto(x - 22, y + 85)
    t.pendown()
    t.goto(x - 40, y + 55)

    t.penup()
    t.goto(x + 22, y + 85)
    t.pendown()
    t.goto(x + 38, y + 55)

    # ---------------- LEGS ----------------

    t.color(pants)
    t.pensize(9)

    # Walking effect

    t.penup()
    t.goto(x - 12, y + 40)
    t.pendown()

    t.goto(
        x - 12 + step,
        y
    )

    t.penup()
    t.goto(x + 12, y + 40)
    t.pendown()

    t.goto(
        x + 12 - step,
        y
    )

    # Shoes

    t.color("#111111")
    t.pensize(7)

    t.penup()
    t.goto(x - 12 + step, y)
    t.pendown()
    t.goto(x - 25 + step, y)

    t.penup()
    t.goto(x + 12 - step, y)
    t.pendown()
    t.goto(x + 25 - step, y)


# =====================================================
# FLOWERS
# =====================================================

def draw_flowers():

    colors = [
        "#FF1493",
        "#FFFF00",
        "#FF4500"
    ]

    for i, x in enumerate(range(-500, 200, 70)):

        circle(
            x,
            -135,
            5,
            colors[i % 3]
        )


# =====================================================
# ANIMATION VARIABLES
# =====================================================

child1_x = -500
child2_x = -550

step = 0
direction = 1

cloud_x = -500


# =====================================================
# MAIN ANIMATION
# =====================================================

while True:

    t.clear()

    # ---------------- BACKGROUND ----------------

    draw_sun()

    draw_cloud(cloud_x, 250)
    draw_cloud(cloud_x + 400, 300)

    draw_mountains()

    # ---------------- TREES ----------------

    draw_tree(-480, -80, 1.2)
    draw_tree(-300, -70, 0.9)
    draw_tree(100, -80, 1)
    draw_tree(600, -70, 1.1)

    # ---------------- SCHOOL ----------------

    draw_school()

    # ---------------- ROAD ----------------

    draw_road()

    # ---------------- FLOWERS ----------------

    draw_flowers()

    # ---------------- CHILDREN ----------------

    draw_child(
        child1_x,
        -135,
        "#2563EB",
        "#1E3A8A",
        "#DC2626",
        step
    )

    draw_child(
        child2_x,
        -155,
        "#16A34A",
        "#374151",
        "#7C3AED",
        -step
    )

    # ---------------- WALKING ----------------

    step += direction * 2

    if step > 12:
        direction = -1

    if step < -12:
        direction = 1

    # ---------------- MOVE CHILDREN ----------------

    child1_x += 2.2
    child2_x += 2.2

    # ---------------- CLOUD MOVEMENT ----------------

    cloud_x += 1

    if cloud_x > 650:
        cloud_x = -650

    # ---------------- REACH SCHOOL ----------------

    if child1_x > 200:

        child1_x = -500
        child2_x = -550

        time.sleep(1)

    # ---------------- UPDATE ----------------

    screen.update()

    time.sleep(0.03)
