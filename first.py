#creating tuples
fruits = ("Orange", "Mango", "Banana")
fruits1 =tuple(("Orange", "Mango", "Banana"))
range(0, 200)
cars1=["Toyota","Camry","Volvo","Venza","Lexus"]
cars2=("Toyota","Camry","Volvo","Venza","Lexus")
range1=range(10, 89)
# adding new item(s) to cars1 above
cars1.insert(-1, "Benz")
cars1.pop()
cars1.remove("Volvo")
cars1[2]="Another car"
print(type(cars1))
print(type(cars2))
print(type(range1))
print(cars1)
print(cars2[1])
print(range1[14])
#working with tuples
editableTuple= list(cars2)
print(editableTuple)
#dictionary exammple
student= {
    "name": "Michael",
    "age": 23,
    "gender": "Male",
    "dob": "00-00-0000",
    "nationality": "Nigerian",
    "email": "dydfdxddff@gmail.com",
    "phoneNumber": "07000000000"
}
print(student["name"])
print(student["email"])
student["address"] = "Abuja"
del student["email"]
student["nationality"] = "Canadian"
print(student)
student.clear()
print(student)
#set types: set, frozenset
fruit1 ={"Apple", "Orange"}
fruit2 = frozenset(("Apple", "Orange"))
print(fruit1)
for item in fruit1:
    print(item) 
#adding item(s) to sets
#1. using set.add() method
fruit1.add("Banana")
print(fruit1)
# 2. using set.update() method
fruit1.update({"Mango", "Pear", "Guava"})
print(fruit1)
newItems=[23, 56, "a", "b"]
fruit1.update(newItems)
print(fruit1)

#removing set item(s)
# 1. set.remove() method
fruit1.remove("Orange")
print(fruit1)
# 2. set.discard() method
fruit1.discard("Banana")
print(fruit1)

#Booleans
#True / False => 1 / 0

#length of an object
# 1. length of a str
text ="TTTTTTTTT  j  TTTTTTTT"
print(len(text))
print(len(fruit1))

# to check variable data type
print(type(fruit1))

#python operators
# 1. Arithemetic ""
# 2. Assignment ""
# 3. Comparism ""
# 4. Logical ""
# 5. Bitwise ""