class Shape:
    def __init__(self, name, width, height):
        self.name = name
        self.width = width
        self.height = height
    def area(self):
        return self.width * self.height
    
class Square(Shape):
    def __init__(self, name, width, height, diameter):
        super().__init__(name, width, height)
        self.diameter=diameter
        
    def area(self):
        print(f"{self.width**2}")

# class for rectangle
class Rectangle(Shape):
    pass

#instantiating a square
# sqr1 = Square("Square", 45, 45)

# print(sqr1.name)
# print(sqr1.area())

#instantiating a rectangle object
rect1 = Rectangle("Rectangle", 34, 23)

class CoffeeMachine:
    def __init__(self, water_qnt, tea_qnt):
        self.water_qnt = water_qnt
        self.tea_qnt = tea_qnt
    def makeCoffee(self):
        self.__boilWater()
        self.__brewCoffee()
        #boil water

        #brew coffee
    # method to boil water
    def __boilWater(self):
        print("Water is boiling at 29 deg...")
    def __brewCoffee(self):
        print("I am brewing coffee...")

#instantiate coffee machine
machine1 = CoffeeMachine("23cm", "15cm")
machine1.makeCoffee()




