class Animal:
    def __init__(self,name,habitat):
        self.name= name
        self.habitat= habitat

    def display(self):
        print("Name:", self.name)
        print("Habitat:", self.habitat)

    def speak(self):
        print("Animal makes a sound")

class Dog(Animal):
    def __init__(self, name, habitat, breed):
        super().__init__(name, habitat)
        self.breed= breed
    def speak(self):
        print(self.name, "says Woof! Woof!")

class Parrot(Animal):
    def __init__(self,name,habitat,phrase):
        super().__init__(name,habitat)
        self.phrase= phrase

    def speak(self):
        print(self.name, "says", self.phrase)

dog = Dog("Bruno", "Home", "Laborador")
parrot= Parrot("Polly", "jungle", "Hello")

dog.display()
dog.speak()
parrot.display()
parrot.speak()