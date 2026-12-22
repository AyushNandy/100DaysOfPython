from turtle import Turtle

class Scoreboard(Turtle):

    def __init__(self):
        super().__init__()
        self.color('white')
        self.penup()
        self.hideturtle()
        self.score_left = 0
        self.score_right = 0
        self.score_update()

    def score_update(self):
        self.goto(-100, 200)
        self.write(self.score_left, False, 'center', ('Courier', 80, 'normal'))
        self.goto(100, 200)
        self.write(self.score_right, False, 'center', ('Courier', 80, 'normal'))

    def increase_score_left(self):
        self.clear()
        self.score_left += 1
        self.score_update()

    def increase_score_right(self):
        self.clear()
        self.score_right += 1
        self.score_update()
