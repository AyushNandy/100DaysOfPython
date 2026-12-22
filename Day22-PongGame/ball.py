from turtle import Turtle

# Our first task is to make a ball and have it move diagonally up
# Ok so I completely forgot that we could import the turtle inside the class

class Ball(Turtle):
    def __init__(self):
        # Initialize the turtle to the ball class
        super().__init__()
        self.penup()
        self.color("white")
        self.speed(1)
        self.shape("circle")
        self.x_increment = 10
        self.y_increment = -10
        self.ball_speed = 0.1

    def move(self):
        new_x = self.xcor() + self.x_increment
        new_y = self.ycor() + self.y_increment
        self.goto(new_x, new_y)

    # The logic when we are bouncing,
    # we are changing with respect to where we were originally going.
    def y_bounce(self):
        self.y_increment *= -1

    def x_bounce(self):
        self.x_increment *= -1
        self.ball_speed *= 0.9

    def reset(self):
        self.goto(0, 0)
        self.x_bounce()
        self.ball_speed = 0.1



