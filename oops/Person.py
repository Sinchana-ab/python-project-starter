class Person:
    def __init__(self, name, age):
        self.name = name
        self.age  = age
    def greet(self):
        print(f'the name is {self.name} and age is {self.age}')

class persons:
    # p = Person()
    p = Person("sinchana", 13)
    print(p)