#python Scope
name = "Michael" #global scope

def myFirstFunction():
    age = "19"
    username = input("Enter username: ")
    if len(username.strip()) > 0:
        global name
        name =  username #local variable
    # print(name)
    def subFunction():
        nonlocal age
        age = "27 yrs old"
        print(f"Welcome to the nested function. I am {age}")
        subFunction()
    print(f"The nonlocal variable age: {age}")


myFirstFunction()
print(name)
#print(age)
# subFunction()