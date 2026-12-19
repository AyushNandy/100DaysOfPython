#Objective: Create a turtle race where turtles start from different blocks
#Turtles will be identified by color and the user will bet on the color
import random
import turtle
from turtle import Turtle, Screen
screen = Screen()
screen.setup(width=500, height=400)

race_on = False

# First starting point: Generate 6 turtles and place them on the starting block
# Change: We can actually use a loop for the same turtle
colors = ["red", "orange", "yellow", "green", "blue", "purple"]
turtle_objects = []
#Empty list which we can append on.
for turtle_color in range(0, 6):
    tim = Turtle(shape="turtle")
    tim.color(colors[turtle_color])
    tim.penup()
    tim.goto(-230, -100+30*turtle_color)
    turtle_objects.append(tim)

#Next we will ask the user to guess a color.
user_bet = screen.textinput(title="Bet on a turtle", prompt="Which turtle do you think will win")

if user_bet:
    race_on = True
# How can we have these turtles to move
# Use a while loop so when the game is not over, turtles will continue moving.

while race_on==True:
    #Loops through our turtle list
    for turtle_object in turtle_objects:
        random_move=random.randint(1,10)
        turtle_object.forward(random_move)

        #Creates our condition to end the code
        if turtle_object.xcor()>250:
            # Allows us to retrieve the winning turtle index to be used for colors
            turtle_index = turtle_objects.index(turtle_object)
            race_on = False
            break

# Our next step is to see if the index corresponds to the user's guess
if user_bet == colors[turtle_index]:
    print(f"You win! The correct color is {colors[turtle_index]}")
else:
    print(f"You lose! The correct color is {colors[turtle_index]}")

screen.exitonclick()
