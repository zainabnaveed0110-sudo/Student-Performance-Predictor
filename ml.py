from sklearn.tree import DecisionTreeClassifier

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
    "A",
    "A",
    "B",
    "B",
    "C",
    "C",
    "D",
    "D",
    "F",
    "F"
]

model = DecisionTreeClassifier()

model.fit(X, y)

attendance = int(input("Enter Attendance: "))
quiz = int(input("Enter Quiz Marks: "))
assignment = int(input("Enter Assignment Marks: "))

prediction = model.predict([[attendance, quiz, assignment]])

print("Predicted Grade:", prediction[0])