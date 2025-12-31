print("Starting script...")
from flask import Flask, render_template, request, redirect, url_for
import mysql.connector
import random
from datetime import datetime

app = Flask(__name__)

# DB Connection -
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="Abhijeet@2915",  # root password
    database="hospital_db1" 
)
cursor = db.cursor(dictionary=True)

# Ensure doctors table exists
cursor.execute("""
CREATE TABLE IF NOT EXISTS doctors(
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    specialty VARCHAR(100) NOT NULL, 
    room_no VARCHAR(20) NOT NULL
)
""")
db.commit()

@app.route('/')
def home():
    return render_template('home.html', title="Home", active_page="home")

@app.route('/register')
def index():
    return render_template('index.html', title="Patient Registration", active_page="register")

@app.route('/recommend', methods=['POST'])
def recommend():
    name = request.form['name']
    age = request.form['age']
    disease = request.form['disease'].strip().lower()
    appt_date = request.form['date']

    # Fetch all matching doctors
    cursor.execute("SELECT * FROM doctors WHERE LOWER(specialty)=%s", (disease,))
    doctors = cursor.fetchall()
    if not doctors:
        return render_template('result.html', 
                               title="No Doctor Found",
                               active_page="register",
                               error="No doctor found for this specialty.")

    # Pick one random doctor from list
    doctor = random.choice(doctors)

    return render_template('result.html',
                           title="Appointment Receipt",
                           active_page="register",
                           name=name,
                           age=age,
                           disease=disease,
                           doctor=doctor,
                           date=appt_date,
                           fee=100,
                           now=datetime.now().strftime("%d-%m-%Y %H:%M"),
                           error=None)


@app.route('/add_doctor', methods=['GET', 'POST'])
def add_doctor():
    if request.method == 'POST':
        name = request.form['name']
        specialty = request.form['specialty']
        room_no = request.form['room']
        cursor.execute("INSERT INTO doctors (name, specialty, room_no) VALUES (%s, %s, %s)",
                       (name, specialty, room_no))
        db.commit()
        return redirect(url_for('index'))
    return render_template('add_doctor.html',
                           title="Add Doctor",
                           active_page="register")


if __name__ == '__main__':
    print("Starting Flask server...")
    app.run(debug=True, host='0.0.0.0')

