import turtle as t
import paddle as p
import ball as b
import scoreboard as s
screen=t.Screen()
screen.bgcolor("black")
screen.setup(700,700)
line=t.Turtle()
line.color("white","white")
line.ht()
line.pensize(3)
line.teleport(0,-350)
line.setheading(90)
for i in range(18):
    line.pd()
    line.fd(20)
    line.pu()
    line.fd(20)
paddle_1=p.Paddle()
paddle_1.teleport(320,0)
paddle_2=p.Paddle()
paddle_2.teleport(-330,0)
score_2=s.ScoreBoard(50,300)
score_1=s.ScoreBoard(-50,300)
score_1.teleport(0,0)
score_2.teleport(0,0)
score_1.write("Player 1",align="right",font=("Arial",15,"bold"))
score_2.write("Player 2",align="left",font=("Arial",15,"bold"))
ball=b.Ball()
rounds=screen.numinput("PONG GAME","Enter no. of rounds:",5,1,10)
screen.listen()
screen.onkeypress(paddle_1.up_move,"Up")
screen.onkeypress(paddle_1.down_move,"Down")
screen.onkeypress(paddle_2.up_move,"w")
screen.onkeypress(paddle_2.down_move,"s")
while(rounds>0):
    ball.reset()
    step=4
    while((ball.rally_not_over)):
        step+=0.005
        ball.wall_reflect(step)        
        ball.fd(step)
        if(paddle_1.distance(ball.xcor(),ball.ycor())<100 and ball.xcor()>=290):
            ball.left(180-2*ball.heading())
        if(paddle_2.distance(ball.xcor(),ball.ycor())<100 and ball.xcor()<=-300):
            ball.left(180-2*ball.heading())
        if(ball.xcor()>320):
            score_1.score_change()
            ball.rally_not_over=False
            rounds-=1
        if(ball.xcor()<-330):
            ball.rally_not_over=False
            score_2.score_change()
            rounds-=1

score_1.teleport(0,0)
score_2.teleport(0,0)
if(score_1.score>score_2.score):
    score_1.write("Player 1 Wins!",align="center",font=("Arial",30,"bold"))
elif(score_2.score>score_1.score):
    score_2.write("Player 2 Wins!",align="center",font=("Arial",30,"bold")) 
else:
    score_1.write("It's a Tie!",align="center",font=("Arial",30,"bold"))
screen.onscreenclick(screen.bye)
screen.mainloop()