import pymysql

conn = pymysql.connect(
    host="localhost",
    user="root",
    password="root",
    database="data_project"
)

cursor = conn.cursor()

# 1. 平均薪资
cursor.execute("SELECT AVG(salary) FROM users")
print("平均薪资：", cursor.fetchone()[0])

# 2. 按城市统计
cursor.execute("""
SELECT city, AVG(salary)
FROM users
GROUP BY city
""")

print("\n城市薪资统计：")
for row in cursor.fetchall():
    print(row)

conn.close()