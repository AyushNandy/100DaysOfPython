import time
from idlelib.editor import keynames
from turtle import Screen, Turtle
from zipapp import create_archive

from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard

screen = Screen()
screen.setup(width=600, height=600)
screen.tracer(0)

game_is_on = True
tim = Player()
tim.reset_position()

screen.listen()
screen.onkey(tim.move_up, "Up")

while game_is_on:
    time.sleep(0.1)
    screen.update()

# Pseudocode Logic
# Initialization phase
# Generate a random amount of cars objects with speed X and random color created
#     E.g. Class car
#           speed is the time which will be held by constant
#           the class will be a random color
# Create the Player Turtle
# Make it in the shape of a turtle
# Generate the background screen which is white
# The gamescore will be on the top left and will be a separate class

# Player controls
# Make the turtle move forward by listening to forward key

# Game Loop Conditions
# Check if turtle hit a car
#     Display you lose screen by calling the scoreboard class method.
# Check if the turtle crossed the finish line
#     Have a method called reset to finish line
#     Then make the level go up 1 by with the code
#     Then modify the constant time my 0.9 to make the cars slightly faster.
