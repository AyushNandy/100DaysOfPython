from turtle import Turtle, Screen
import time
from ball import Ball
from paddle import Paddle
# Objective 1: Create the rectangular sprites / space

# We can create the rectangular sprites by using the

screen = Screen()
screen.setup(800, 600)
screen.bgcolor("black")
screen.title("PongGame")
screen.tracer(0)

game_on = True

paddle1 = Paddle(-350,0)
paddle2 = Paddle(350,0)

screen.listen()
screen.onkey(paddle1.up, "w")
screen.onkey(paddle1.down, "s")
screen.onkey(paddle2.up, "Up")
screen.onkey(paddle2.down, "Down")

paddle_ball = Ball(0,0)
paddle_ball.location()

while game_on:
    screen.update()
    time.sleep(0.1)
    paddle_ball.move()

# Ok so now we need to model the ball logic >> Requirements
# Ball len * width is 20 x 20, starting from (0,0)
# The ball needs to constantly move. Maybee we can do this using the slope formula


screen.exitonclick()


