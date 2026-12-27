import sqlite3

conn = sqlite3.connect("database.db")
cursor = conn.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT,
    password TEXT
)
''')

cursor.execute('''
CREATE TABLE IF NOT EXISTS questions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    question TEXT,
    option1 TEXT,
    option2 TEXT,
    option3 TEXT,
    option4 TEXT,
    answer TEXT
)
''')
cursor.execute("DELETE FROM questions")  

questions = [
    ("What is OS?", "Operating System", "Open Software", "Output System", "None", "Operating System"),

    ("Which is storage device?", "Hard Disk", "Keyboard", "Mouse", "CPU", "Hard Disk"),

    ("Which is programming language?", "Python", "HTML", "CSS", "HTTP", "Python"),

    ("What is Internet?", "Network", "Device", "Software", "App", "Network")
]

cursor.executemany(
    "INSERT INTO questions (question, option1, option2, option3, option4, answer) VALUES (?, ?, ?, ?, ?, ?)",
    questions
)

cursor.execute('''
CREATE TABLE IF NOT EXISTS results (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT,
    score INTEGER
)
''')


cursor.execute("SELECT * FROM users WHERE username='shweta wable'")
if not cursor.fetchone():
    cursor.execute("INSERT INTO users (username, password) VALUES (?, ?)", ("shweta wable", "1234"))

cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
print(cursor.fetchall())

conn.commit()
conn.close()

print("Database Ready!")