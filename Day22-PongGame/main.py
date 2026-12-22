from turtle import Turtle, Screen
import time
from scoreboard import Scoreboard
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

scoreboard = Scoreboard()

paddle_ball = Ball()

while game_on:
    screen.update()
    time.sleep(paddle_ball.ball_speed)
    paddle_ball.move()
    # Ball bounces if it touches the ceiling or floor
    if paddle_ball.ycor() > 280 or paddle_ball.ycor() < -280:
        paddle_ball.y_bounce()
    # See if the ball touches the paddle.
    # Check if the ball did not pass the goalpost.
    if paddle_ball.distance(paddle2.paddle) < 60 and paddle_ball.xcor() > 320 or paddle_ball.distance(paddle1.paddle) < 60 and paddle_ball.xcor() < -320:
        paddle_ball.x_bounce()

    #Check if the ball goes past the goalpost and update the score
    if paddle_ball.xcor() < -360:
        paddle_ball.reset()
        scoreboard.increase_score_right()
        if scoreboard.score_right == 11:
            game_on = False
            print("Paddle 2 was the winner!")
    if paddle_ball.xcor() > 360:
        paddle_ball.reset()
        scoreboard.increase_score_left()
        if scoreboard.score_left == 11:
            game_on = False
            print("Paddle 1 was the winner!")

screen.exitonclick()


