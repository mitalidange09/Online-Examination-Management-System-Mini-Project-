from flask import Flask, render_template, request, redirect, session
import os
import sqlite3
print("APP DB PATH:",os.path.abspath("database.db"))
app = Flask(__name__)
app.secret_key = "secret123"

def get_db():
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    db_path = os.path.join(BASE_DIR, "database.db")
    return sqlite3.connect(db_path)

@app.route('/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        print("INPUT:",username,password)
        print(username,password)
        conn = get_db()
        cursor = conn.cursor()

        cursor.execute("SELECT * FROM users WHERE username=? AND password=?", (username, password))
        user = cursor.fetchone()

        conn.close()

        if user:
            session['user'] = username
            return redirect('/dashboard')
        else:
            return "Invalid Login"

    return render_template('login.html')



@app.route('/exam', methods=['GET', 'POST'])
def exam():
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM questions")
    questions = cursor.fetchall()

    if request.method == 'POST':
        score = 0

        for q in questions:
            q_id = str(q[0])   # question id
            correct_answer = q[6]

            selected = request.form.get(q_id)

            if selected == correct_answer:
                score += 1

        session['score'] = score
        username = session.get('user') 
        conn=get_db()
        cursor=conn.cursor()
        cursor.execute("INSERT INTO results (username, score) VALUES (?, ?)", (username, score))     
        conn.commit()
        conn.close()
        return redirect('/result')  
    return render_template("exam.html", questions=questions)

@app.route('/view_questions')
def view_questions():
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM questions")
    data = cursor.fetchall()

    conn.close()

    return render_template("view_questions.html", questions=data)


@app.route('/result')
def result():
    username = session.get('user')

    conn = get_db()
    cursor = conn.cursor()

    #  latest score
    cursor.execute(
        "SELECT score FROM results WHERE username=? ORDER BY id DESC LIMIT 1",
        (username,)
    )
    data = cursor.fetchone()

    # total questions count
    cursor.execute("SELECT COUNT(*) FROM questions")
    total = cursor.fetchone()[0]

    conn.close()

    #  safety check
    if data:
        score = data[0]
    else:
        score = 0

    #  pass/fail (50%)
    status = "PASS" if score >= total / 2 else "FAIL"

    return render_template('result.html', score=score, total=total, status=status)

@app.route('/dashboard')
def dashboard():
    if 'user' in session:
        return render_template('dashboard.html')
    return redirect('/')

@app.route('/add_shweta')
def add_shweta():
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute("INSERT INTO users (username, password) VALUES (?, ?)", ("shweta wable", "1234"))

    conn.commit()
    conn.close()

    return "Shweta added!"

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        conn = get_db()
        cursor = conn.cursor()

        cursor.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, password))

        conn.commit()
        conn.close()

        return redirect('/')

    return render_template('signup.html')

if __name__ == "__main__":
    app.run(debug=True, port=5001)