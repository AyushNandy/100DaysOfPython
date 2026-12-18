from turtle import Turtle, Screen

timmy_the_turtle = Turtle()
timmy_the_turtle.shape('turtle')
timmy_the_turtle.color('green')

for x in range(4):
    timmy_the_turtle.forward(100)
    timmy_the_turtle.right(90)

tommy_the_turtle = Turtle()
tommy_the_turtle.shape('turtle')
tommy_the_turtle.color('blue')

for x in range(50):
    tommy_the_turtle.forward(10)
    tommy_the_turtle.penup()
    tommy_the_turtle.forward(10)
    tommy_the_turtle.pendown()


screen = Screen()
screen.exitonclick()
