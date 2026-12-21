import time
from turtle import Turtle, Screen
from paddle import Paddle
# Objective 1: Create the rectangular sprites / space

# We can create the rectangular sprites by using the

screen = Screen()
screen.setup(800, 600)
screen.bgcolor("black")
screen.title("PongGame")
screen.tracer(0)

game_on = True

paddle1 = Paddle(-380,0)
paddle2 = Paddle(370,0)

while game_on:
    screen.update()
    time.sleep(0.1)
    screen.listen()
    screen.onkey(paddle1.up, "w")
    screen.onkey(paddle1.down, "s")
    screen.onkey(paddle2.up, "Up")
    screen.onkey(paddle2.down, "Down")

# Was finally able to get this code working. Will likely in between might need to do an OOP foundation review.


screen.exitonclick()


