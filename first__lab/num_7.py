import turtle

turtle.shape('turtle')
turtle.speed(5)

for i in range(200):
    turtle.forward(i / 10)
    turtle.left(10)

turtle.done()
