import time
from idlelib.editor import keynames
from turtle import Screen, Turtle
from zipapp import create_archive

from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard

screen = Screen()
screen.setup(width=600, height=600)
screen.tracer(0)

game_is_on = True
tim = Player()
tim.reset_position()

screen.listen()
screen.onkey(tim.move_up, "Up")

traffic = CarManager()
scoreboard = Scoreboard()

while game_is_on:
    time.sleep(traffic.time)
    screen.update()
    traffic.spawn_car()
    for car in traffic.car_list:
        car.forward(traffic.speed)
        if car.xcor() < -320:
            traffic.car_list.remove(car)
        if tim.distance(car) < 25:
            scoreboard.player_lose()
            game_is_on = False
    if tim.ycor() > 280:
        tim.reset_position()
        traffic.speed_up()
        scoreboard.level_up()

screen.exitonclick()
