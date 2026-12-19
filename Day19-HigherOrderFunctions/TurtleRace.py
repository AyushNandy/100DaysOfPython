#Objective: Create a turtle race where turtles start from different blocks
#Turtles will be identified by color and the user will bet on the color
import turtle
from turtle import Turtle, Screen
screen = Screen()
screen.setup(width=500, height=400)
# Idea 1, maybe I can have a list of objects of in the turtles I will be creating
# This will allow me to give a random movement command to the turtle from different values

# First starting point: Generate 6 turtles and place them on the starting block
red = turtle.Turtle()
red.color("red")

yellow = turtle.Turtle()
red.color("yellow")

orange = turtle.Turtle()
orange.color("orange")

blue = turtle.Turtle()
blue.color("blue")

green = turtle.Turtle()
green.color("green")

purple = turtle.Turtle()
purple.color("purple")

# Next we will make these objects in a list. We will ask user to pick a turtle.
turtles = [red, yellow, orange, blue, green, purple]
colors = {
    "red": red,
    "yellow": yellow,
    "orange": orange,
    "blue": blue,
    "green": green,
    "purple": purple
}

user_bet = screen.textinput(title="Bet on a turtle", prompt="Which turtle do you think will win")
user_turtle = colors[user_bet]

# Thirdly, we will make a loop putting them at their starting locations.

for turtle in range(len(turtles)):
    turtles[turtle].penup()
    turtles[turtle].goto(-225,-50+20*turtle)

# Use a while loop so when the game is not over, turtles will continue moving.

screen.exitonclick()
