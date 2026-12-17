import turtle
import math

turtle.shape('turtle')
turtle.speed(0)

def arc(R, angle):
    for i in range(angle):
        turtle.forward(2 * math.pi * R / 360)
        turtle.left(1)

def circle(R):
    arc(R, 360)

# Голова
turtle.penup()
turtle.goto(0, -100)
turtle.pendown()

turtle.fillcolor('yellow')
turtle.begin_fill()
circle(100)
turtle.end_fill()

# Глаза
for x in [-40, 40]:
    turtle.penup()
    turtle.goto(x, 35)
    turtle.pendown()

    turtle.fillcolor('blue')
    turtle.begin_fill()
    circle(15)
    turtle.end_fill()

# Нос
turtle.penup()
turtle.goto(0, 15)
turtle.setheading(270)
turtle.pendown()
turtle.width(8)
turtle.forward(30)

# Улыбка
turtle.penup()
turtle.goto(-50, -35)
turtle.setheading(270)
turtle.pendown()

turtle.color('red')
turtle.width(8)
arc(50, 180)

turtle.done()
