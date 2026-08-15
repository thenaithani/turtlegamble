from turtle import Turtle
from random import randint

class Racers(Turtle):
    def __init__(self, color, position_given):
        super().__init__()
        self.name = color
        self.shape("turtle")
        self.color(color)
        self.penup()
        self.setpos(position_given)
        self.position_given = position_given
    def movement(self):
        self.forward(randint(1,20))


