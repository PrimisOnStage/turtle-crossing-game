COLORS = ["red", "orange", "yellow", "green", "blue", "purple"]
STARTING_MOVE_DISTANCE = 5
MOVE_INCREMENT = 10
from turtle import Turtle as t
from random import randint

class CarManager:

    def __init__(self):
        self.cars = []
        self.current_speed = STARTING_MOVE_DISTANCE
    def create_car(self):
        new_car = t("square")
        new_car.color(COLORS[randint(0, len(COLORS) - 1)])
        new_car.shapesize(stretch_wid=1, stretch_len=2)
        new_car.penup()
        new_car.goto(300, randint(-240, 240))
        self.cars.append(new_car)

    def car_move(self):
        for car in self.cars:
            car.backward(self.current_speed)

    def increase_speed(self):
        self.current_speed += MOVE_INCREMENT
