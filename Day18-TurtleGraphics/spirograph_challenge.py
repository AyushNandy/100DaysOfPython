#Objective: Create a spirograph which involves having a circle which spins around.

from turtle import Turtle, Screen
import random

screen = Screen()
screen.colormode(255)
tim_the_turtle=Turtle()
tim_the_turtle.speed("fastest")

def random_color():
    r = random.randint(0,255)
    g = random.randint(0,255)
    b = random.randint(0,255)
    return (r,g,b)

#Ok Lets first draw a circle in python
for repetitions in range(36):
    tim_the_turtle.pencolor(random_color())
    tim_the_turtle.circle(90)
    tim_the_turtle.right(10)


screen.exitonclick()


