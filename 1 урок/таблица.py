import sqlite3

db = sqlite3.connect("user.db")
sql = db.cursor()

sql.execute("""
CREATE TABLE IF NOT EXISTS friend(
    user_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name STRING,
    age INTEGER
)
""")

db.commit()

def add_friend(name, age):
    sql.execute("""
    INSERT INTO friend(
        name,
        age 
    ) VALUES (?, ?)
    """, (name, age))

    db.commit()

def tatata():
    sql.execute("""SELECT * FROM friend""")
    friends = sql.fetchall()
    print(friends)


add_friend("slon", 7)
add_friend("chai", 1)
tatata()