import sqlite3
conn = sqlite3.connect("school.db")
cursor = conn.cursor()
cursor.execute("""
CREATE TABLE IF NOT EXISTS students(
    id INTEGER PRIMARY KEY,
    name TEXT,
    score INTEGER,
    city TEXT    
)
""")
data = [
    (1,"张三",85,"广州"),
    (2,"李四",58,"深圳"),
    (3,"王五",92,"广州"),
    (4,"赵六",77,"上海"),
    (5,"钱七",66,"深圳"),
]
cursor.execute("DELETE FROM students")
cursor.executemany(
    "INSERT INTO students(id,name,score,city) VALUES (?,?,?,?)",
    data
)
conn.commit()
cursor.execute("SELECT name,score FROM students WHERE score >= ?",(60,))
rows = cursor.fetchall()
print("及格学生:",rows)
cursor.execute("SELECT city, COUNT(*), AVG(score) FROM students GROUP BY city")
city_rows = cursor.fetchall()
print("按城市统计:", city_rows)
conn.close()
