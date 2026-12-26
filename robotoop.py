class Robot:
    maker = "Mica bots"
    def __init__(self,name,model,battery):
        self.name= name
        self.model= model
        self.battery= max(0,min(battery,100))

    def introduction(self):
        return f"Hi i am {self.name}, a {self.model} robot made by {self.maker}. Battery: {self.battery}%"

    def charge(self,amount):
        if amount<=0:
            return"Charge amount must be positive"
        self.battery= min(self.battery + amount,100)
        return f"{self.name} charged to {self.battery}%"
tom= Robot("Tom", "T-100", 40)
jerry=Robot("Jerry", "J-200", 150)

print(tom.introduction())
print(jerry.introduction())
print(tom.charge(50))
print(tom.charge(30))
print(tom.charge(-5))

