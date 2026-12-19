from turtle import Screen, Turtle
import time

screen = Screen()
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.title("Snake Game")
screen.tracer(0)

turtle_list = []

# Task 1: Create 3 segments that make our snake
for turtle in range(3):
    block = Turtle()
    block.shape('square')
    block.color("white")
    block.penup()
    #Allows us to shift the blocks horizontally and appends the blank list
    block.goto(0-20*turtle,0)
    turtle_list.append(block)

game_on = True
# Task 2: We need to be able to move the snake.
while game_on:
    screen.update()
    time.sleep(0.1)
    for turtle in turtle_list:
        turtle.forward(20)


screen.exitonclick()