import turtle

turtle.shape('turtle')
turtle.speed(5)

for i in range(1, 11):
    a = 20 * i

    turtle.penup()
    turtle.goto(-a / 2, -a / 2)
    turtle.pendown()

    for j in range(4):
        turtle.forward(a)
        turtle.left(90)

turtle.done()
