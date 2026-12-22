import turtle

# Our first task is to make a ball and have it move diagonally up
class Ball:
    def __init__(self,x,y):
        self.x = x
        self.y = y
        self.ball = turtle.Turtle()
        self.ball.penup()
        self.ball.color("white")
        self.ball.speed(1)
        self.ball.shape("circle")

    def location(self):
        self.ball.goto(self.x,self.y)

    def move(self):
        self.x += 10
        self.y += 10
        self.ball.goto(self.x,self.y)


