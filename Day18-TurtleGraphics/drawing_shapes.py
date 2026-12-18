#Objective: We are going to be drawing shapes with a different amount of sides
# So there will be a triangle with 3 sides, a square with 4 sides, a pentagon with 5 sides, etc.
import random
from turtle import Turtle, Screen
screen = Screen()
screen.colormode(255)
tim_the_turtle = Turtle()

#Logic > The amount of sides a turtle needs to move could be given by a number
#Logic > Furthermore, the angle would be determined by 360/number_of_sides

#Execution: We would ideally want a function to allow the turtle to rotate then move
#Execution: The number of sides would determine the amount of times it is executed

#Third attempt: Cleaned up the code.
def draw_shape(num_of_sides):

    for i in range(num_of_sides):
        tim_the_turtle.forward(100)
        tim_the_turtle.right(360 / num_of_sides)

# Part 2: We also need a random color so lets look into that.
# We could use random RGB values, so a random integer for every single value which can then be used.
def random_color():
    r = random.randint(0,255)
    g = random.randint(0,255)
    b = random.randint(0,255)

    return (r,g,b)

for number_of_sides in range(3,10):
    tim_the_turtle.color(random_color())
    draw_shape(number_of_sides)

screen.exitonclick()

