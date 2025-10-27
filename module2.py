# from class 19
from module1 import amount, myFirstModule
# from module1 import myFirstModule
from module3 import student

print(amount)
myFirstModule()
student1 = student("Jude", "Male", "Comp. Eng.")
print(student1)

#rename module 3, use new name to create student2 object
import module3 as m3
student2 = m3.student("Ainam", "Female", "Comp. Sc.")
print(student2)