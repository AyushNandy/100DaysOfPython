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

#We need to change this as maybe there are a different amount of sides
def spirograph(gap_length):
    for repetitions in range(int(360/gap_length)):
        tim_the_turtle.pencolor(random_color())
        tim_the_turtle.circle(90)
        tim_the_turtle.setheading(tim_the_turtle.heading()+gap_length)

#Test vale
spirograph(5)

screen.exitonclick()


