from turtle import Turtle
STARTING_POSITIONS = [(0,0), (-20,0), (-40,0)]
MOVEMENT_SPEED = 20
UP = 90
DOWN = 270
LEFT = 180
RIGHT = 0

class Snake:
    def __init__(self):
        self.turtle_list = []
        self.create_snake()
        self.head = self.turtle_list[0]

    def create_snake(self):
        for position in STARTING_POSITIONS:
            self.add_block(position)

    #This code will now be usable again.
    def add_block(self, position):
        block = Turtle()
        block.shape('square')
        block.color("white")
        block.penup()
        block.goto(position)
        self.turtle_list.append(block)

    # Allows us to extend our snake in Python
    def extend_block(self):
        self.add_block(self.turtle_list[-1].position())

    def move(self):
        for segment_num in range(len(self.turtle_list) - 1, 0, -1):
            new_x = self.turtle_list[segment_num - 1].xcor()
            new_y = self.turtle_list[segment_num - 1].ycor()
            self.turtle_list[segment_num].goto(new_x, new_y)
        self.turtle_list[0].forward(MOVEMENT_SPEED)

    def up(self):
        if self.turtle_list[0].heading() != DOWN:
            self.turtle_list[0].setheading(UP)
    def down(self):
        if self.turtle_list[0].heading() != UP:
            self.turtle_list[0].setheading(DOWN)
    def left(self):
        if self.turtle_list[0].heading() != RIGHT:
            self.turtle_list[0].setheading(LEFT)
    def right(self):
        if self.turtle_list[0].heading() != LEFT:
            self.turtle_list[0].setheading(RIGHT)
