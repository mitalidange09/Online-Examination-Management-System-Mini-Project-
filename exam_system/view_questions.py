import sqlite3

conn = sqlite3.connect("database.db")
cursor = conn.cursor()

cursor.execute("SELECT * FROM questions")

questions = cursor.fetchall()

for q in questions:
    print(q)

conn.close()