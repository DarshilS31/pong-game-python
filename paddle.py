import turtle as t
class Paddle(t.Turtle):
    def __init__(self):
        super().__init__()
        self.shape("square")
        self.resizemode("user")
        self.shapesize(2,5,2)
        self.penup()
        self.color("white","white")
        self.speed(0)
        self.setheading(90)
    def up_move(self):
        if(self.ycor()<330):
            self.fd(30)
    def down_move(self):
        if(self.ycor()>-330):
            self.bk(30)
        
    
