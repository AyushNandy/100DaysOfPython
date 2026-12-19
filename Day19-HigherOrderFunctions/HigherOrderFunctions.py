from turtle import Turtle, Screen

tim = Turtle()
screen = Screen()

def move_forwards():
    tim.forward(10)

def move_backwards():
    tim.backward(10)

def turn_left():
    tim.left(10)

def turn_right():
    tim.right(10)

def clear():
    tim.clear()
    tim.penup()
    tim.goto(0,0)
    tim.pendown()

# screen.listen()
# #Allows us to "listen" to the keys on the keypad.
# screen.onkey(key="space", fun=move_forwards)
# This is the concept of a higher order function where a function is calling another function

# Project 1: Build a sketching app
# W and S are forwards and backwards. A and D are to turn the turtle left and right.
# The C function will place the mouse in the center

screen.listen()

screen.onkey(key="w", fun=move_forwards)
screen.onkey(key="s", fun=move_backwards)
screen.onkey(key="a", fun=turn_left)
screen.onkey(key="d", fun=turn_right)
screen.onkey(key="c", fun=clear)

screen.exitonclick()
