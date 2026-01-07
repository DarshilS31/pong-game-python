import turtle as t
class ScoreBoard(t.Turtle):
    def __init__(self,x,y):
        super().__init__()
        self.x=x
        self.y=y
        self.score=0
        self.ht()
        self.goto(x,y)
        self.color("white","white")
        self.write(self.score,font=("Arial",25,"bold"))
    def score_change(self):
        self.teleport(self.x,self.y)
        self.score+=1
        self.clear()
        self.write(self.score,font=("Arial",25,"bold"))
    
