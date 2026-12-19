class Sport:
    def __init__(self,player,score):
        self.player= player
        self.__score=score

    def get_score(self):
        return self.__score
    
    def set_score(self,new_score):
        if type(new_score) == int and new_score >= 0:
            self.__score = new_score
            print("Score updated")
        else:
            print("Invalid score")

player1 = Sport("Ali", 10)
print("Original score:", player1.get_score())

player1.set_score(15)
print("New score:", player1.get_score())