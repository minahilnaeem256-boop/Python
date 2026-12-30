class Student:
    school="Sunrise school"
def introduction(self):
     return "Hi i am a student at"+self.school
def details(self):
       return f"My name is {self.name} and I study in grade {self.grade}."

anna= Student()
anna.name= input("Student name?")
anna.grade= int(input("Grade?"))
print(anna.introduction())
print(anna.details())
