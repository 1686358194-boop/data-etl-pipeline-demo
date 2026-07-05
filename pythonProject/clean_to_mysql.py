import pandas as pd
import pymysql

# 1. 读取CSV
df = pd.read_csv("data/raw_data.csv")

print("原始数据：")
print(df)

# 2. 数据清洗
df = df.drop_duplicates()
df["age"] = df["age"].fillna(df["age"].mean())
df["city"] = df["city"].fillna("Unknown")
df["age"] = df["age"].astype(int)

print("\n清洗后数据：")
print(df)

# 3. 连接MySQL
conn = pymysql.connect(
    host="localhost",
    user="root",
    password="root",   # XAMPP一般为空
    database="data_project"
)

cursor = conn.cursor()

# 4. 写入数据库
for _, row in df.iterrows():
    sql = """
    INSERT INTO users (id, name, age, city, salary)
    VALUES (%s, %s, %s, %s, %s)
    """
    cursor.execute(sql, (
        row["id"],
        row["name"],
        row["age"],
        row["city"],
        row["salary"]
    ))

conn.commit()
conn.close()

print("\n🎉 数据已成功写入MySQL！")