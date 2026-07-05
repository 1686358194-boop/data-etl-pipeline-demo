import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("data/raw_data.csv")

city_salary = df.groupby("city")["salary"].mean()

plt.figure()
city_salary.plot(kind="bar")

plt.title("City Average Salary")
plt.xlabel("City")
plt.ylabel("Salary")

# ⭐关键：只保存，不弹窗
plt.savefig("output/city_salary.png")

print("图表已保存到 output/city_salary.png")