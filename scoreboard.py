FONT = ("Courier", 24, "normal")
from turtle import Turtle
class Scoreboard:
    def __init__(self):
        self.message = Turtle()
        self.message.hideturtle()
        self.message.color("black")
        self.message.penup()
        self.level=1
        self.level_display()
    def level_display(self):
        self.message.clear()
        self.message.goto(-280,240)
        self.message.write(arg=f"Level:{self.level}",align="left",font=FONT)
    def update_level(self):
        self.level+=1
        self.level_display()
    def game_over(self):
        self.message.goto(0, 0)
        self.message.write(arg="GAME OVER", align="center", font=("Arial", 30, "bold"))




