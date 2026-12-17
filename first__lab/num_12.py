import turtle

turtle.shape('turtle')
turtle.speed(5)

def star(n, a):
    for i in range(n):
        turtle.forward(a)
        turtle.left(180 - 180 / n)

star(5, 120)

turtle.penup()
turtle.goto(200, 0)
turtle.setheading(0)
turtle.pendown()

star(11, 120)

turtle.done()
