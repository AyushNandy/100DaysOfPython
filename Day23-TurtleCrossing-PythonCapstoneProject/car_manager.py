from turtle import Turtle
import random
COLORS = ["red", "orange", "yellow", "green", "blue", "purple"]
STARTING_MOVE_DISTANCE = 5
MOVE_INCREMENT = 10


class CarManager:
    def __init__(self):
        self.speed = 10
        self.time = 1
        self.car_list = []
    # Allows us to generate a car.
    # We also have to append our list because we will be checking if the turtle's distance for every
    # Speaking of that, we could also delete the turtle from the list because
    def spawn_car(self):
        self.turtle = Turtle()
        self.turtle.color(random.choice(COLORS))
        self.turtle.penup()
        self.turtle.setheading(180)
        self.turtle.speed(1)
        self.turtle.shape("square")
        self.turtle.shapesize(2, 1)
        self.turtle.goto(270,random.randint(-230, 250))
        self.car_list.append(self.turtle)
        self.move()

    def move(self):
        self.turtle.forward(MOVE_INCREMENT)

    def speed_up(self):
        # For every level we advance we will decrease the time delay.
        self.time *= 0.9


