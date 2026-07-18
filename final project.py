from abc import ABC, abstractmethod
from sklearn.tree import DecisionTreeClassifier

class Predictor(ABC):

    @abstractmethod
    def calculate_grade(self):
        pass
class Person:
    def __init__(self, name):
        self.name = name



class Student(Person):
    def __init__(self, name,attendance,study_hours,quiz_marks,assignment_marks):
        super().__init__(name)
        if attendance < 0 or attendance > 100:
            raise ValueError("Attendance must be between 0 and 100")

        if quiz_marks < 0 or quiz_marks > 100:
            raise ValueError("Quiz marks must be between 0 and 100")

        if assignment_marks < 0 or assignment_marks > 100:
            raise ValueError("Assignment marks must be between 0 and 100")
        self.__attendance = attendance
        self.__study_hours = study_hours
        self.__quiz_marks = quiz_marks
        self.__assignment_marks = assignment_marks

    def get_attendance(self):
        return self.__attendance

    def get_study_hours(self):
        return self.__study_hours

    def get_quiz_marks(self):
        return self.__quiz_marks

    def get_assignment_marks(self):
        return self.__assignment_marks


class ResultCalculator(Predictor):
    def calculate_grade(self, attendance, quiz_marks, assignment_marks):

        score = (attendance * 0.2) + (quiz_marks * 0.4) + (assignment_marks * 0.4)

        if score >= 90:
            return "A"
        elif score >= 80:
            return "B"
        elif score >= 70:
            return "C"
        elif score >= 60:
            return "D"
        else:
            return "F"
X = [
    [95, 90, 92],
    [90, 85, 80],
    [88, 82, 84],
    [80, 75, 70],
    [78, 72, 75],
    [70, 65, 60],
    [68, 62, 65],
    [60, 55, 50],
    [55, 50, 45],
    [50, 45, 40]
]

y = [
    "A", "A",
    "B", "B",
    "C", "C",
    "D", "D",
    "F", "F"
]

model = DecisionTreeClassifier()
model.fit(X, y)
try:
    name = input("Enter Name: ")
    attendance = int(input("Enter Attendance: "))
    study_hours = int(input("Enter Study Hours: "))
    quiz_marks = int(input("Enter Quiz Marks: "))
    assignment_marks = int(input("Enter Assignment Marks: "))

    s1 = Student(
        name,
        attendance,
        study_hours,
        quiz_marks,
        assignment_marks
    )
    predicted_grade = model.predict([[
        s1.get_attendance(),
        s1.get_quiz_marks(),
        s1.get_assignment_marks()
    ]])

    predicted_grade = predicted_grade[0]

    r1 = ResultCalculator()

    grade = r1.calculate_grade(
        s1.get_attendance(),
        s1.get_quiz_marks(),
        s1.get_assignment_marks()
    )
    print("Calculated Grade:", grade)
    print("ML Predicted Grade:", predicted_grade)


    with open("students.txt", "a") as file:
        file.write(
            f"{s1.name},"
            f"{s1.get_attendance()},"
            f"{s1.get_study_hours()},"
            f"{s1.get_quiz_marks()},"
            f"{s1.get_assignment_marks()},"
            f"{grade}\n"
        )

except ValueError as e:
    print("Error:", e)

except ValueError as e:
    print("Error:", e)



