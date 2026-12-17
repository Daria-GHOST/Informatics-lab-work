import turtle
from random import randint
from time import sleep

turtle.tracer(False)

# Рисуем стенки сосуда
turtle.penup()
turtle.goto(-200, -200)
turtle.pendown()

for i in range(4):
    turtle.forward(400)
    turtle.left(90)

turtle.hideturtle()

# Создаём список частиц
pool = []

for i in range(35):
    unit = turtle.Turtle(shape='circle')
    unit.shapesize(0.3)
    unit.penup()
    unit.goto(randint(-190, 190), randint(-190, 190))
    unit.setheading(randint(0, 359))
    pool.append(unit)

# Движение частиц
for i in range(1000):
    for unit in pool:
        unit.forward(3)

        if abs(unit.xcor()) >= 196:
            unit.setheading(180 - unit.heading())
            unit.setx(196 if unit.xcor() > 0 else -196)

        if abs(unit.ycor()) >= 196:
            unit.setheading(-unit.heading())
            unit.sety(196 if unit.ycor() > 0 else -196)

    turtle.update()
    sleep(0.01)

turtle.done()

