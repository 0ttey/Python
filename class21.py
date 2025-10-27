import json
student={
    "name":"value",
    "age":"15",
    "gender":"female",
    "skin_color":"blue"
}
#converting to json using json.load() methods
studentJSON=json.dumps(student)
print(type(studentJSON))

car= {"brand":"ford", "model":"mustang", "year":"1964"}
# convert to python using json.load() method gives us a dictionary
carDict = json.loads(car)
print(type(carDict))
print(carDict["brand"])