from turtle import Turtle
UP = 90
DOWN = 270

class Paddle:
    def __init__(self, x_coor,y_coor):
        self.x_coor = x_coor
        self.y_coor = y_coor
        self.paddle = Turtle()
        self.paddle.shape("square")
        self.paddle.shapesize(4, 1)
        self.paddle.color("white")
        self.paddle.speed('fastest')
        self.paddle.penup()
        self.paddle.goto(self.x_coor,self.y_coor)

    def up(self):
        self.paddle.sety(self.paddle.ycor()+10)

    def down(self):
        self.paddle.sety(self.paddle.ycor()-10)

