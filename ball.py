import random
import turtle as t
class Ball(t.Turtle):
    def __init__(self):
        super().__init__()
        self.rally_not_over=True
        self.shape("circle")
        self.color("white","white")
        self.penup()
        self.teleport(0,0)
        self.seth(random.randint(0,360))
        self.speed(0)
    def wall_reflect(self,step):
        if(self.ycor()>=330 or self.ycor()<=-330):
            self.right(2*self.heading())
            self.fd(step)
        
    def reset(self):
        self.rally_not_over=True
        self.seth(random.randint(0,360))
        self.teleport(0,0)
        self.speed(0)
        
            

                
