FONT = ("Courier", 24, "normal")
from turtle import Turtle

class Scoreboard(Turtle):

    def __init__(self):
        super().__init__()
        self.level = 0
        self.penup()
        self.hideturtle()
        self.color("black")
        self.goto(-280, 260)
        self.update_level()

    def update_level(self):
        self.clear()
        self.level += 1
        self.write(f"Level: {self.level}", align="left", font=("Courier", 24, "normal"))


    def game_over(self):
        self.goto(0,0)
        self.write("Game Over", align="center", font=("Courier", 24, "normal"))

