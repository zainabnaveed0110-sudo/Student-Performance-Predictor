from flask import Flask, render_template, request
from sklearn.tree import DecisionTreeClassifier

app = Flask(__name__)

X = [
    [95, 90, 92],
    [90, 85, 80],
    [80, 75, 70],
    [70, 65, 60],
    [60, 55, 50]
]

y = ["A", "A", "B", "C", "D"]

model = DecisionTreeClassifier()
model.fit(X, y)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict', methods=['POST'])
def predict():
    name = request.form['name']
    attendance = int(request.form['attendance'])
    quiz = int(request.form['quiz'])
    assignment = int(request.form['assignment'])

    prediction = model.predict([[attendance, quiz, assignment]])

    return f"{name}, your predicted grade is: {prediction[0]}"

if __name__ == '__main__':
    app.run(debug=True)