#lambda function is a function without a name that takes 
# in just one expression and often used within a a function
# using the keyword lambda
add = lambda a,b: a + b
#print(add(3, 3))
def multiplier(number):
    return lambda a: number * a
y = multiplier(18)   
#print(y(3))
class MyFirstClass:
    def __init__(self, number, username):
        self.x = number
        self.name = username
    def method1(self):
        print("Welcome to OOP")
obj1 = MyFirstClass(98, "Mike")
print(obj1.x)
print(obj1.name)
print(obj1.method1())