from flask import Flask, render_template, request
import mysql.connector
def get_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Daze@1986",
        database="studentdb"
    )

app = Flask(__name__)

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/submit', methods=['POST'])
def submit():
    name = request.form['name']
    roll = request.form['roll_no']
    email = request.form['email']

    conn = get_db()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO students (name, roll_no, email) VALUES (%s, %s, %s)",
        (name, roll, email)
    )
@app.route('/view')
def view():
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students")
    data = cursor.fetchall()

    conn.close()

    return render_template('view.html', students=data)

    conn.commit()
    conn.close()

    return render_template('success.html')

if __name__ == '__main__':
    app.run(debug=True)