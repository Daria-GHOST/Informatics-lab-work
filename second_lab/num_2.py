import turtle

turtle.shape('turtle')
turtle.color('blue')
turtle.width(3)

points = []

for y in range(3):
    for x in range(2):
        points.append((x, y))

one = [2, 5, 1]
four = [4, 2, 3, 5, 1]
seven = [4, 5, 2, 0]
zero = [0, 4, 5, 1, 0]

index = [one, four, one, seven] + [zero] * 2

shift = -140

for numbers in index:
    digit = []

    for i in numbers:
        digit.append(points[i])

    turtle.penup()

    for x, y in digit:
        turtle.goto(x * 30 + shift, y * 30)
        turtle.pendown()

    shift += 50

turtle.done()

