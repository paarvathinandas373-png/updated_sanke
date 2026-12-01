import turtle
import time
import random
delay = 0.1
NUM_BLOCKS = 5          # NEW: how many obstacle blocks

wd = turtle.Screen()
wd.title("Snake Game")
wd.bgcolor("black")
wd.setup(width=600, height=600)
wd.tracer(0)

head = turtle.Turtle()
head.speed(0)
head.shape("square")
head.color("yellow")
head.penup()
head.goto(0,0)
head.direction = "stop"

food = turtle.Turtle()
food.speed(0)
food.shape("circle")
food.color("red")
food.penup()
food.goto(0,100)

segment = []

# NEW: create the obstacle blocks
blocks = []
for i in range(NUM_BLOCKS):
    b = turtle.Turtle()
    b.speed(0)
    b.shape("square")
    b.color("orange")
    b.penup()
    blocks.append(b)

# NEW: put every block at a random grid spot,
# but not too close to the head or the food
def place_blocks():
    for b in blocks:
        while True:
            x = random.randint(-14, 14) * 20
            y = random.randint(-14, 14) * 20
            b.goto(x, y)
            if b.distance(head) > 80 and b.distance(food) > 40:
                break

# NEW: restart the game
def reset_game():
    time.sleep(1)
    head.goto(0,0)
    head.direction = "stop"
    for s in segment:
        s.goto(1000,1000)   # move old segments off-screen
    segment.clear()
    food.goto(0,100)
    place_blocks()

def go_up():
    head.direction = "up"
def go_down():
    head.direction = "down"
def go_right():
    head.direction = "right"
def go_left():
    head.direction = "left"

def move():
    if head.direction == "up":
        head.sety(head.ycor() + 20)
    if head.direction == "down":
        head.sety(head.ycor() - 20)
    if head.direction == "left":
        head.setx(head.xcor() - 20)
    if head.direction == "right":
        head.setx(head.xcor() + 20)

wd.listen()
wd.onkeypress(go_up,"w")
wd.onkeypress(go_down,"s")
wd.onkeypress(go_left,"a")
wd.onkeypress(go_right,"d")

place_blocks()   # NEW: place blocks at the start

while True:
    wd.update()
    move()
    time.sleep(delay)

    # NEW: hitting a block restarts the game
    for b in blocks:
        if head.distance(b) < 20:
            reset_game()

    # eating the food
    if head.distance(food) < 20:
        x = random.randint(-14, 14) * 20
        y = random.randint(-14, 14) * 20
        food.goto(x, y)

        place_blocks()   # NEW: blocks change position

        new_segment = turtle.Turtle()
        new_segment.speed(0)
        new_segment.shape("square")
        new_segment.color("grey")
        new_segment.penup()
        segment.append(new_segment)