from turtle import Turtle
import random

# We are going to be using inheritance where our food class will get the traits from Turtle
# This will save us time by allowing us to just call the food class to make food instead of using brute force.

class Food(Turtle):

    def __init__(self):
        super().__init__()
        self.shape('circle')
        self.penup()
        self.shapesize(stretch_wid=0.5,stretch_len=0.5)
        self.color('blue')
        self.speed('fastest')
        random_x_cor = random.randint(-280,280)
        random_y_cor = random.randint(-280,280)
        self.goto(random_x_cor,random_y_cor)
        self.new_food()

    def new_food(self):
        random_x_cor = random.randint(-280, 280)
        random_y_cor = random.randint(-280, 280)
        self.goto(random_x_cor, random_y_cor)