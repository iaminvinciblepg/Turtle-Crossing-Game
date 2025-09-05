COLORS = ["red", "orange", "yellow", "green", "blue", "purple"]
STARTING_MOVE_DISTANCE = 5
MOVE_INCREMENT = 10
make=True
from turtle import Turtle
from random import *

class CarManager(Turtle):
    def __init__(self):
        super().__init__()
        self.hideturtle()
        self.vehicles=[]
        self.speed = STARTING_MOVE_DISTANCE
    def make_car(self):
        chance=randint(1,4)
        if chance==1:
            colour=choice(COLORS)
            car=Turtle(shape="square")
            car.shapesize(stretch_len=2,stretch_wid=1)
            car.color(colour)
            car.penup()
            x = randint(300, 390)
            y = randint(-230, 230)
            car.setposition(x,y)
            self.vehicles.append(car)
    def drive(self):
        for cars in self.vehicles:
            cars.backward(self.speed)
    def increase_speed(self):
        self.speed+=MOVE_INCREMENT

