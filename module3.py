# from class 19
class student:
    def __init__(self, name, gender, course):
        self.name = name
        self.gender = gender
        self.course = course

    def __str__(self):
        return f"The student name is {self.name}, studying {self.course}"