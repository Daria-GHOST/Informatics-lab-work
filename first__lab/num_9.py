import turtle
import math

turtle.shape('turtle')
turtle.speed(5)

def polygon(n, a):
    R = a / (2 * math.sin(math.pi / n))

    turtle.penup()
    turtle.goto(R, 0)
    turtle.setheading(90 + 180 / n)
    turtle.pendown()

    for i in range(n):
        turtle.forward(a)
        turtle.left(360 / n)

for n in range(3, 13):
    polygon(n, 8 * n)

turtle.done()
