# ==============================
# AI BREAKOUT GAME (BFS + DFS AI)
# ==============================

import turtle
import random
import time
import math
from collections import deque

# ==============================
# WINDOW SETUP
# ==============================

wn = turtle.Screen()
wn.title("AI Breakout Game")
wn.bgcolor("black")
wn.setup(width=900, height=700)
wn.tracer(0)

# ==============================
# SCORE
# ==============================

score = 0
lives = 3

pen = turtle.Turtle()
pen.hideturtle()
pen.color("white")
pen.penup()
pen.goto(0, 320)

# ==============================
# PADDLE
# ==============================

paddle = turtle.Turtle()
paddle.speed(0)
paddle.shape("square")
paddle.color("cyan")
paddle.shapesize(stretch_wid=1, stretch_len=6)
paddle.penup()
paddle.goto(0, -300)

# ==============================
# BALL
# ==============================

ball = turtle.Turtle()
ball.speed(0)
ball.shape("circle")
ball.color("white")
ball.penup()
ball.goto(0, -100)

ball.dx = 4
ball.dy = 4

# ==============================
# BRICKS
# ==============================

bricks = []

colors = ["red", "orange", "yellow", "green", "blue"]

for row in range(5):
    for col in range(10):

        brick = turtle.Turtle()
        brick.speed(0)
        brick.shape("square")
        brick.color(colors[row])
        brick.shapesize(stretch_wid=1, stretch_len=3)
        brick.penup()

        x = -360 + (col * 80)
        y = 250 - (row * 40)

        brick.goto(x, y)

        bricks.append(brick)

# ==============================
# UPDATE SCORE
# ==============================

def update_score():

    pen.clear()

    pen.write(
        f"Score: {score}   Lives: {lives}",
        align="center",
        font=("Arial", 20, "bold")
    )

update_score()

# ==============================
# BFS AI
# ==============================

def bfs_predict():

    """
    BFS predicts where ball reaches paddle
    """

    queue = deque()

    start = (
        ball.xcor(),
        ball.ycor(),
        ball.dx,
        ball.dy
    )

    queue.append(start)

    visited = set()

    while queue:

        x, y, dx, dy = queue.popleft()

        if y <= -280:
            return x

        state = (round(x), round(y), dx, dy)

        if state in visited:
            continue

        visited.add(state)

        nx = x + dx
        ny = y + dy

        ndx = dx
        ndy = dy

        # Wall bounce

        if nx > 430 or nx < -430:
            ndx *= -1

        if ny > 330:
            ndy *= -1

        queue.append((nx, ny, ndx, ndy))

    return ball.xcor()

# ==============================
# DFS AI
# ==============================

def dfs_search(x, y, depth):

    """
    DFS future path search
    """

    if depth <= 0:
        return x

    nx = x + ball.dx
    ny = y + ball.dy

    if nx > 430 or nx < -430:
        return dfs_search(x, ny, depth - 1)

    return dfs_search(nx, ny, depth - 1)

# ==============================
# AI PADDLE MOVEMENT
# ==============================

def ai_move():

    bfs_target = bfs_predict()

    dfs_target = dfs_search(
        ball.xcor(),
        ball.ycor(),
        20
    )

    target = (bfs_target + dfs_target) / 2

    paddle_x = paddle.xcor()

    if paddle_x < target:
        paddle.setx(paddle_x + 8)

    elif paddle_x > target:
        paddle.setx(paddle_x - 8)

# ==============================
# MAIN GAME LOOP
# ==============================

while True:

    wn.update()

    ai_move()

    # ==============================
    # BALL MOVEMENT
    # ==============================

    ball.setx(ball.xcor() + ball.dx)
    ball.sety(ball.ycor() + ball.dy)

    # ==============================
    # WALL COLLISION
    # ==============================

    if ball.xcor() > 440:
        ball.setx(440)
        ball.dx *= -1

    if ball.xcor() < -440:
        ball.setx(-440)
        ball.dx *= -1

    if ball.ycor() > 340:
        ball.sety(340)
        ball.dy *= -1

    # ==============================
    # BALL FALL
    # ==============================

    if ball.ycor() < -340:

        lives -= 1

        update_score()

        ball.goto(0, -100)

        ball.dx = random.choice([-4, 4])
        ball.dy = 4

        time.sleep(1)

        if lives == 0:

            pen.goto(0, 0)

            pen.write(
                "GAME OVER",
                align="center",
                font=("Arial", 30, "bold")
            )

            break

    # ==============================
    # PADDLE COLLISION
    # ==============================

    if (
        ball.ycor() < -280 and
        ball.ycor() > -310 and
        abs(ball.xcor() - paddle.xcor()) < 70
    ):

        ball.sety(-280)

        ball.dy *= -1

        offset = (
            ball.xcor() - paddle.xcor()
        ) / 15

        ball.dx = offset

    # ==============================
    # BRICK COLLISION
    # ==============================

    for brick in bricks[:]:

        if ball.distance(brick) < 35:

            brick.goto(1000, 1000)

            bricks.remove(brick)

            score += 10

            update_score()

            ball.dy *= -1

            break

    # ==============================
    # WIN CONDITION
    # ==============================

    if len(bricks) == 0:

        pen.goto(0, 0)

        pen.write(
            "AI WINS!",
            align="center",
            font=("Arial", 35, "bold")
        )

        break

    time.sleep(0.01)

wn.mainloop()