class Person:
    def __init__(self, name):
        self.name = name


class Student(Person):
    def __init__(self, name, marks):
        super().__init__(name)
        self.__marks = marks

    def get_marks(self):
        return self.__marks


class ResultCalculator:
    def calculate_grade(self, marks):

        if marks >= 90:
            return "A"

        elif marks >= 80:
            return "B"

        elif marks >= 70:
            return "C"

        elif marks >= 60:
            return "D"

        else:
            return "F"


s1 = Student("Ali", 85)

r1 = ResultCalculator()

grade = r1.calculate_grade(s1.get_marks())

print("Name:", s1.name)
print("Marks:", s1.get_marks())
print("Grade:", grade)