
def make_finish(ball_boy):
    ball_boy.penup()
    ball_boy.pensize(5)
    ball_boy.teleport(280,300)
    ball_boy.setheading(270)
    for i in range(20):
        ball_boy.pendown()
        ball_boy.fd(20)
        ball_boy.penup()
        ball_boy.fd(10)
    