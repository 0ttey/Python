import datetime
from random import random, randint
datetime_object = datetime.datetime.now()
print(datetime_object.year) #return the current year
print(datetime_object.month) #return the current month
print(datetime_object.day) #return the current day
print(datetime_object.hour) #return the current hour
print(datetime_object.minute) #return the current minute
print(datetime_object.second) #return the current second
print(datetime_object.microsecond) #return the current microsecond
print(datetime_object.date()) #return the current date
print(datetime_object.time()) #return the current time
print(datetime_object.weekday) #return the current weekday
day = datetime_object.day
month = datetime_object.month
monthInWords = ""
# if day <= 7:
#     print("Welcome to the first week of the month")
# elif day > 7 and day < 15:
#     print("Welcome to the second week of the month")
# elif day > 15 and day < 22:
#     print("Welcome to the third week of the month")
# elif day > 22 and day < 29:
#     print("Welcome to the fourth week of the month")
# elif day > 29:
#     print("Welcome to the last week of the month")
if day > 15 and day < 22:
    print("Welcome to the third week of the month")
else:
    print("NOTHING")

#generating random numbers using the random module
print(random())
print(randint(1, 100))
one = randint(0, 9)
two= randint(0, 9)
three = randint(0, 9)
four = randint(0, 9)
five = randint(0, 9)
six = randint(0, 9)
seven = randint(0, 9)
print(f"313{one}{two}{three}{four}{five}{six}{seven}")

    
