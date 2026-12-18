#Challenge: Use the colorgram package to get the colors of the refrence image

import colorgram
import random
from turtle import Turtle, Screen
screen = Screen()
screen.colormode(255)
tom = Turtle()

colors=colorgram.extract('ImageRefrence.jpg',20)
my_colors = []

# We need to have a loop which isolates the RGB values of the colors.
for color in colors:
    r=color.rgb.r
    g=color.rgb.g
    b=color.rgb.b
    rgb_tuple=(r,g,b)
    my_colors.append(rgb_tuple)

print(my_colors)
#Once we get our color list we need to delete the redundant values which will give us white.
color_list = [(208, 160, 81), (54, 89, 131), (144, 91, 40), (140, 26, 48), (222, 206, 108), (133, 177, 203), (46, 56, 103), (158, 45, 84), (167, 160, 38), (128, 189, 143), (83, 20, 44), (36, 42, 69), (187, 93, 106), (186, 140, 171), (84, 125, 181), (88, 157, 91)]

# Objective #2: Create a dot painting which involves 10 by 10 dots
# These dots are going to be 20 in length and 50 paces apart

tom.penup()
tom.goto(-200,-200)
tom.hideturtle()

#Logic: We have about 10 rows and columns so we will start with the height and move horizontally

#Repeats for the number of columns
for column in range(1,11):
    #Repeats for the number of rows
    for row in range(10):
        tom.dot(20,random.choice(color_list))
        tom.penup()
        tom.forward(50)
        tom.pendown()

    #Allows us to transition to the next column
    tom.penup()
    tom.goto(-200,50*column-200)
    tom.pendown()

screen.exitonclick()