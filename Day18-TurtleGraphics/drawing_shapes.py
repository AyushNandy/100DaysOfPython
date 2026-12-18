#Objective: We are going to be drawing shapes with a different amount of sides
# So there will be a triangle with 3 sides, a square with 4 sides, a pentagon with 5 sides, etc.

from turtle import Turtle, Screen
tim_the_turtle = Turtle()

#Logic > The amount of sides a turtle needs to move could be given by a number
#Logic > Furthermore, the angle would be determined by 360/number_of_sides

#Execution: We would ideally want a function to allow the turtle to rotate then move
#Execution: The number of sides would determine the amount of times it is executed
def draw_line(num_of_sides):
    tim_the_turtle.forward(100)
    tim_the_turtle.right(360/num_of_sides)

# Attempt 1: Did not work because it didn't repeat fully before moving to the next shape
# for number_of_sides in range(3,10):
#     draw_line(number_of_sides)

# Second attempt > Maybee I will define another function to make a shape
def draw_shape(num_of_sides):

    for i in range(num_of_sides):
        draw_line(num_of_sides)

for number_of_sides in range(3,10):
    draw_shape(number_of_sides)

# Part 2: We also need a random color so lets look into that.



screen = Screen()
screen.exitonclick()

