from turtle import Turtle
import random
COLORS = ["red", "orange", "yellow", "green", "blue", "purple"]
STARTING_MOVE_DISTANCE = 5
MOVE_INCREMENT = 5


class CarManager:
    def __init__(self):
        self.speed = 10
        # Ok so something interesting that the solution did was that it used a random chance algorithm.
        self.time = 0.1
        self.car_list = []
    # Allows us to generate a car.
    # We also have to append our list because we will be checking if the turtle's distance for every
    # Speaking of that, we could also delete the turtle from the list because
    def spawn_car(self):
        self.random_num = random.randint(1, 5)
        if self.random_num == 1:
            self.turtle = Turtle()
            self.turtle.color(random.choice(COLORS))
            self.turtle.penup()
            self.turtle.setheading(180)
            self.turtle.speed(1)
            self.turtle.shape("square")
            self.turtle.shapesize(1, 2)
            self.turtle.goto(270, random.randint(-200, 230))
            self.car_list.append(self.turtle)
            self.move()

    def move(self):
        self.turtle.forward(STARTING_MOVE_DISTANCE)

    def speed_up(self):
        self.speed += MOVE_INCREMENT




