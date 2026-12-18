#Objective: We are going to be drawing shapes with a different amount of sides
# So there will be a triangle with 3 sides, a square with 4 sides, a pentagon with 5 sides, etc.

from turtle import Turtle, Screen
tim_the_turtle = Turtle()

#Logic > The amount of sides a turtle needs to move could be given by a number
#Logic > Furthermore, the angle would be determined by 360/number_of_sides
#Execution: We would ideally want a function to allow the turtle to rotate then move
#Execution: The number of sides would determine the amount of times it is executed

for number_of_sides in range(3,10):



screen = Screen()

