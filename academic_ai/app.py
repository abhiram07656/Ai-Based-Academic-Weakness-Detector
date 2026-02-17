from flask import Flask, render_template, request
import pickle
import numpy as np
import pymysql

app = Flask(__name__)

# Load trained model
model = pickle.load(open('model.pkl', 'rb'))

# MySQL connection
db = pymysql.connect(
    host="127.0.0.1",
    user="root",
    password="Abhi@123&",
    database="academic_ai"
)

cursor = db.cursor()

@app.route('/')
def home():
    return render_template("index.html")

@app.route('/predict', methods=['POST'])
def predict():
    math = int(request.form['math'])
    physics = int(request.form['physics'])
    chemistry = int(request.form['chemistry'])

    features = np.array([[math, physics, chemistry]])
    prediction = model.predict(features)[0]

    # Save to database
    sql = "INSERT INTO students (math, physics, chemistry, weak_subject) VALUES (%s, %s, %s, %s)"
    values = (math, physics, chemistry, prediction)
    cursor.execute(sql, values)
    db.commit()

    return render_template("dashboard.html",
                           math=math,
                           physics=physics,
                           chemistry=chemistry,
                           result=prediction)

if __name__ == "__main__":
    app.run(debug=True)
