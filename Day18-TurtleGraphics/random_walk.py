# We are required to generate a random movement ranging from north, east, west, and south

#First idea have a random list where you have different directions.
import random
from turtle import Turtle, Screen
screen = Screen()
screen.colormode(255)
tim_the_turtle = Turtle()
tim_the_turtle.pensize(10)
tim_the_turtle.speed("fastest")

directions = [90,180,270,360]

def random_color():
    r = random.randint(0,255)
    g = random.randint(0,255)
    b = random.randint(0,255)

    return (r,g,b)

for run in range(200):
    tim_the_turtle.color(random_color())
    tim_the_turtle.forward(30)
    tim_the_turtle.setheading(random.choice(directions))

