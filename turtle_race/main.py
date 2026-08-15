from turtle import Turtle , Screen
from ballboy import make_finish
from turtles import Racers
from time import sleep

screen = Screen()
screen.setup(600, 600)
screen.title("'99%' of gambles quit before winning something big")

ball_boy = Turtle(visible=False)
make_finish(ball_boy=ball_boy)

writer = Turtle(visible=False)

screen.tracer(0)

purple = Racers("purple", position_given=(-270, -249))
black = Racers("black", position_given=(-270, -178))
blue = Racers("blue", position_given=(-270, -107))
green  = Racers("green", position_given= (-270,-36))
yellow = Racers("yellow", position_given= (-270,35))
orange = Racers("orange", position_given= (-270,106))
red  = Racers("red", position_given= (-270,177))
screen.update()
turtles = [purple, black, blue, green, yellow, orange, red]
turtle_names = ["purple, black, blue, green, yellow, orange, red"]
bet = screen.textinput("BET", f"Who will win ? {turtle_names}")


gameon = True
while gameon:
    for i in turtles:
        i.movement()
        screen.update()
        if i.xcor() >= 280:
            writer.penup()
            writer.teleport(0, 260)
            writer.write(f"{i.name} won", False, "center", ("courier", 20, "normal"))

            if bet == i.name:
                writer.teleport(0, 240)
                writer.write("congrats", False, "center", ("courier", 20, "normal"))

                
            else:
                writer.teleport(0, 240)
                writer.write("your bet was lost",False,  "center", ("courier", 20, "normal"))


            command = screen.textinput("command", f"{i.name} won\nq-quit / r-retry")
            if command == "q":
                gameon = False
                break

            if command == "r":
                bet = screen.textinput("BET", f"Who will win ? {turtle_names}")
                for i in turtles:
                    writer.reset()
                    writer.ht()
                    i.setpos(i.position_given)

    
    sleep(0.1)

