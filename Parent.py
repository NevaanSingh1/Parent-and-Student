#Parent Class
class Dad:

    def __init__(self, eyes, agrressive):
        self.eyes = eyes
        self.aggressive = agrressive

    def display (self):
        print("Your eye colour is", self.eyes)
        print("You are aggressive", self.aggressive)

#Child Class
class Son(Dad):

    def __init__ (self, eyes, agressive, name, age):
        self.name = name
        self.age = age
        super().__init__(eyes, agressive)

#Object creation
obj = Son("Brown", "Yes", "John", 6)

obj.display()

  