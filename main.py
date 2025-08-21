import time
from turtle import Screen
from player import Player
from car_manager import CarManager
from scoreboard import Scoreboard
import random

screen = Screen()
screen.setup(width=600, height=600)
screen.tracer(0)
screen.listen()


player = Player()
cars = CarManager()
scoreboard = Scoreboard()

screen.onkey(player.move, "Up")

game_is_on = True
while game_is_on:
    time.sleep(0.1)
    screen.update()

    if player.ycor() > 280:
        player.reset_position()
        scoreboard.update_level()
        cars.increase_speed()


    if random.random() < 0.2:  # 20% chance each loop
        cars.create_car()

    for car in cars.cars:
        if (player.distance(car) < 30 and player.ycor() < car.ycor() + 20) and player.ycor() > car.ycor() - 20 :
            game_is_on = False
            scoreboard.game_over()



    cars.car_move()


screen.exitonclick()