from turtle import Screen, Turtle
import time

screen = Screen()
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.title("Snake Game")
screen.tracer(0)

turtle_list = []
starting_positions= [(0,0), (-20,0), (-40,0)]

# Task 1: Create 3 segments that make our snake
for position in starting_positions:
    block = Turtle()
    block.shape('square')
    block.color("white")
    block.penup()
    #Allows us to shift the blocks horizontally and appends the blank list
    block.goto(position)
    turtle_list.append(block)

game_on = True
# Task 2: We need to be able to move the snake.
while game_on:
    screen.update()
    time.sleep(0.1)
    # Will be looping through the segments where it will update every block based on the previous block's position
    # Logic: We will be going from 2, 1, 0.
    for segment_num in range(len(turtle_list)-1, 0, -1):
        new_x = turtle_list[segment_num - 1].xcor()
        new_y = turtle_list[segment_num - 1].ycor()
        turtle_list[segment_num].goto(new_x, new_y)
    block[0].forward(20)

# Concepts which I need to make clear.
# The coordinate system in python with its functions
# How the tracer and update modules work in python.

screen.exitonclick()