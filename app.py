from flask import Flask,render_template,request,redirect,session
import mysql.connector
import pickle
import numpy as np

app = Flask(__name__)

app.secret_key="secret"

# Load AI Model
model = pickle.load(open("model.pkl","rb"))

# Database Connection
db = mysql.connector.connect(
host="localhost",
user="root",
password="Root@123",
database="student_ai"
)

# Home Page
@app.route('/')
def home():
    return render_template("login.html")


# Login
@app.route('/login',methods=['POST'])
def login():

    username=request.form['username']
    password=request.form['password']

    cursor=db.cursor()

    cursor.execute(
    "SELECT * FROM admin WHERE username=%s AND password=%s",
    (username,password)
    )

    user=cursor.fetchone()

    if user:
        session['user']=username
        return redirect('/dashboard')

    return "Invalid Login"


# Dashboard
@app.route('/dashboard')
def dashboard():

    cursor=db.cursor()

    cursor.execute("SELECT COUNT(*) FROM performance")
    total=cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM performance WHERE prediction='Pass'")
    pass_count=cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM performance WHERE prediction='Fail'")
    fail_count=cursor.fetchone()[0]

    return render_template(
    "dashboard.html",
    total=total,
    pass_count=pass_count,
    fail_count=fail_count
    )


# Prediction Page
@app.route('/prediction')
def prediction():
    return render_template("prediction.html")


# Predict
@app.route('/predict',methods=['POST'])
def predict():

    study=int(request.form['study_hours'])
    attendance=int(request.form['attendance'])
    internal=int(request.form['internal_marks'])
    assignment=int(request.form['assignment'])
    previous=int(request.form['previous_score'])
    quiz=int(request.form['quiz_marks'])
    practical=int(request.form['practical_marks'])
    sleep=int(request.form['sleep_hours'])
    stress=int(request.form['stress'])
    motivation=int(request.form['motivation'])
    health=int(request.form['health'])

    prediction=model.predict([[
    study,attendance,internal,assignment,
    previous,quiz,practical,sleep,
    stress,motivation,health
    ]])

    result="Pass" if prediction[0]==1 else "Fail"

    cursor=db.cursor()

    cursor.execute("""
    INSERT INTO performance
    (study_hours,attendance,internal_marks,assignment,
    previous_score,quiz_marks,practical_marks,
    sleep_hours,stress,motivation,health,prediction)

    VALUES(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)

    """,(study,attendance,internal,assignment,
    previous,quiz,practical,sleep,
    stress,motivation,health,result))

    db.commit()

    return redirect('/history')


# History Page
@app.route('/history')
def history():

    cursor=db.cursor()

    cursor.execute("SELECT * FROM performance")

    data=cursor.fetchall()

    return render_template("history.html",data=data)


# Risk Students
@app.route('/risk')
def risk():

    cursor=db.cursor()

    cursor.execute("SELECT * FROM performance WHERE prediction='Fail'")

    data=cursor.fetchall()

    return render_template("risk.html",data=data)


# Analytics
@app.route('/analytics')
def analytics():

    cursor=db.cursor()

    cursor.execute("SELECT COUNT(*) FROM performance WHERE prediction='Pass'")
    pass_count=cursor.fetchone()[0]

    cursor.execute("SELECT COUNT(*) FROM performance WHERE prediction='Fail'")
    fail_count=cursor.fetchone()[0]

    return render_template(
    "analytics.html",
    pass_count=pass_count,
    fail_count=fail_count
    )


# Logout
@app.route('/logout')
def logout():

    session.clear()

    return redirect('/')


if __name__=="__main__":
    app.run(debug=True)