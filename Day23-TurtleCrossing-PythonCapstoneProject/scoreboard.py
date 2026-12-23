from turtle import Turtle
FONT = ("Courier", 24, "normal")


class Scoreboard(Turtle):
    def __init__(self):
        super().__init__()
        self.penup()
        self.level = 0
        self.hideturtle()
        self.update()

    def update(self):
        self.clear()
        self.goto(-150,250)
        self.write(f"Score:{self.level}",False,'center',FONT)

    def level_up(self):
        self.level += 1
        self.update()

    def player_lose(self):
        self.clear()
        self.goto(0,0)
        self.write(f"You Lose", False, 'center', FONT)