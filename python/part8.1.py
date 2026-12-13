#object oriented programming (OOP)

#class

class Person:
#class attributes
    address = "no information"
    # constructor
    def __init__(self, name, year):     #self keywordu parametre değil objecterden gelenler classa ekler
        # object attributes
        self.name = name
        self.year = year
        print("successful")
    #methods
    #pass #pass keywordu yazınca boş class hata vermez

    def intor(self):
        print("hello world " + self.name)
    def calculateage(self):
        return 2019 - self.year



#object(instance)
p1 = Person("zeri", 2006)   #p1 objecti declare ettim  p1 üzerinden person classındaki attributelere ve methodlara ulaşabilirim


#updatings
p1.name = "can"
p1.address = "istanbul"

print(p1)
print(f" name: {p1.name} year: {p1.year} adress {p1.address}")
print(f"my name : {p1.name} my age : {p1.calculateage()}")

class Circle:
    pi = 3.14

    def __init__(self2, circuit = 1):
        self2.circuit = circuit

    def circum(self2):
        return 2 * self2.pi * self2.circuit

    def area(self2):
        return self2.pi * self2.circuit ** 2

c1 = Circle()
c2 = Circle(2)

print(f"c1: area = {c1.area()} c2: area = {c2.area()} c1: circumference = {c1.circum()} c2: circumference = {c2.circum()}")