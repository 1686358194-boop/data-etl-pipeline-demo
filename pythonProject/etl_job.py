import pandas as pd
import pymysql
import schedule
import time

def run_etl():
    print("\n🚀 ETL任务开始执行")

    # 1. 读取数据
    df = pd.read_csv("data/raw_data.csv")

    # 2. 数据清洗
    df = df.drop_duplicates()
    df["age"] = df["age"].fillna(df["age"].mean())
    df["city"] = df["city"].fillna("Unknown")
    df["age"] = df["age"].astype(int)

    print("✅ 数据清洗完成")

    # 3. 写入MySQL
    conn = pymysql.connect(
        host="localhost",
        user="root",
        password="root",
        database="data_project"
    )

    cursor = conn.cursor()

    cursor.execute("DELETE FROM users")  # 每次覆盖数据

    for _, row in df.iterrows():
        sql = """
        INSERT INTO users (id, name, age, city, salary)
        VALUES (%s, %s, %s, %s, %s)
        """
        cursor.execute(sql, (
            row["id"], row["name"], row["age"], row["city"], row["salary"]
        ))

    conn.commit()
    conn.close()

    print("🎉 ETL执行完成，数据已更新")


# =========================
# ⏰ 定时任务设置
# =========================

# 每10秒执行一次（测试用）
schedule.every(10).seconds.do(run_etl)

print("⏳ 定时ETL任务已启动...")

while True:
    schedule.run_pending()
    time.sleep(1)