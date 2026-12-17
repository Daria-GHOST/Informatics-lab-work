import turtle
import random

turtle.shape('turtle')
turtle.color('red')
turtle.speed(5)

for i in range(100):
    turtle.left(random.randint(0, 360))
    turtle.forward(random.randint(1, 20))

turtle.done()
