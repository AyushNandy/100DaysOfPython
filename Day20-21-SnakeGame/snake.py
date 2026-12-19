from turtle import Turtle
STARTING_POSITIONS = [(0,0), (-20,0), (-40,0)]
MOVEMENT_SPEED = 20

class Snake:
    def __init__(self):
        self.turtle_list = []
        self.create_snake()

    def create_snake(self):
        for position in STARTING_POSITIONS:
            block = Turtle()
            block.shape('square')
            block.color("white")
            block.penup()
            block.goto(position)
            self.turtle_list.append(block)

    def move(self):
        for segment_num in range(len(self.turtle_list) - 1, 0, -1):
            new_x = self.turtle_list[segment_num - 1].xcor()
            new_y = self.turtle_list[segment_num - 1].ycor()
            self.turtle_list[segment_num].goto(new_x, new_y)
        self.turtle_list[0].forward(MOVEMENT_SPEED)
