from turtle import Turtle

class Scoreboard(Turtle):

    def __init__(self):
        super().__init__()
        self.color('white')
        self.hideturtle()
        self.score = 0
        self.score_display()

    def score_display(self):
        self.penup()
        self.goto(0,250)
        self.write(f"Score = {self.score}", False, 'center',('Arial', 20, 'normal'))

    def you_lose(self):
        self.goto(0,0)
        self.write("You Lose", False, 'center',('Arial', 20, 'normal'))

    def score_update(self):
        self.clear()
        self.score += 1
        self.score_display()