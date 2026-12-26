class Sport:
    def __init__(self,player,score):
        self.player= player
        self.score=score
    def info(self):
             print(self.player, "scored", self.score, "points")
    def play(self):
          print(self.player, "is playing.")

class Baseball(Sport):
    def info(self):
        print("Baseball:", self.player,"has", self.score,"runs")
    def play(self):
        print(self.player, "hits a homerun")

class Football(Sport):
    def info(self):
        print("Football:", self.player, "has", self.score, "goals")
    def play(self):
        print(self.player, "score a goal")

class Basketball(Sport):
    def play(self):
        print(self.player, "shoots a three-pointer")  

sports= [
    Baseball("ali", 4),
    Football("Maria", 5),
    Basketball("alina", 12)
]
for sport in sports:
     sport.info()
     sport.play()
          