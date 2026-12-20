from turtle import Screen
from snake import Snake
from scoreboard import Scoreboard
from food import Food
import time

screen = Screen()
screen.setup(width=600, height=600)
screen.bgcolor("black")
screen.title("Snake Game")
screen.tracer(0)

snake = Snake()
food = Food()
scoreboard = Scoreboard()

screen.listen()
screen.onkey(snake.up, "Up")
screen.onkey(snake.down, "Down")
screen.onkey(snake.left, "Left")
screen.onkey(snake.right, "Right")

game_on = True
# Task 2: We need to be able to move the snake.
while game_on:
    screen.update()
    time.sleep(0.1)
    snake.move()
    # The next thing we need to do is detect collision with food.
    # We can do this by detecting the distance which should be about 15 pixels
    if snake.head.distance(food) < 15:
        # So the next thing needed is to make the food go to a random location
        food.new_food()
        # Will look into the tail increasing later
        scoreboard.score_update()
        #Increases snake length
        snake.extend_block()

    # Condition will detect collision with the wall.
    if snake.head.xcor() > 290 or snake.head.xcor() < -290 or snake.head.ycor() > 290 or snake.head.ycor() < -290:
        game_on = False
        scoreboard.you_lose()

    #Condition will detect collision with the tail.
    for block in snake.turtle_list[1:]:
        if snake.head.distance(block) < 10:
            game_on = False
            scoreboard.you_lose()

screen.exitonclick()