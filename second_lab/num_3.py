import turtle

turtle.shape('turtle')
turtle.speed(0)

x = -200
y = 0

Vx = 60
Vy = 120
ay = -100
dt = 0.02

turtle.penup()
turtle.goto(x, y)
turtle.pendown()

while True:
    x += Vx * dt
    y += Vy * dt + ay * dt**2 / 2
    Vy += ay * dt

    if y <= 0:
        y = 0
        Vy = -Vy * 0.6

    turtle.goto(x, y)

    if y == 0 and Vy < 5:
        break

turtle.done()
