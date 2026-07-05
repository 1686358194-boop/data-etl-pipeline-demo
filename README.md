📊 Data ETL Pipeline Demo（Python + MySQL）

📌 项目简介

本项目基于 Python 构建了一个轻量级数据ETL流程，实现了从数据采集、清洗、存储到分析与可视化的完整数据处理链路。用于模拟企业数据开发中的基础数据处理流程。

🧱 项目架构

CSV数据源
   ↓
Python ETL处理
   ↓
数据清洗（去重/缺失值处理）
   ↓
MySQL数据存储
   ↓
SQL数据分析
   ↓
Matplotlib数据可视化


⚙️ 技术栈
Python 3.x
Pandas（数据处理）
MySQL（数据存储）
PyMySQL（数据库连接）
Matplotlib（数据可视化）
Schedule（定时任务）


🚀 核心功能

1️⃣ 数据ETL处理
CSV数据读取
数据清洗（去重、缺失值处理、类型转换）
数据标准化处理

2️⃣ 数据入库
Python → MySQL 自动写入
支持数据覆盖更新（DELETE + INSERT）


3️⃣ SQL数据分析
平均值统计
分组分析（GROUP BY）
数据筛选查询


4️⃣ 数据可视化
城市薪资分布柱状图
自动生成分析图表
5️⃣ 自动化调度（升级版）
使用 schedule 实现定时ETL任务
支持周期性自动运行


📊 示例结果
城市薪资分布
output/charts/city_salary.png
<img width="964" height="690" alt="image" src="https://github.com/user-attachments/assets/f068302f-23c9-4969-a520-74f176b55746" />

🧠 项目亮点
实现完整ETL数据处理链路
模拟企业数据开发基础流程
支持自动化任务调度
具备可扩展的数据处理结构设计


📂 如何运行
pip install -r requirements.txt

1️⃣ 创建数据库

CREATE DATABASE data_project;

2️⃣ 创建表

CREATE TABLE users (
    id INT,
    name VARCHAR(50),
    age INT,
    city VARCHAR(50),
    salary INT
);

3️⃣ 运行ETL

python etl_job.py

4️⃣ 数据分析

python analyze_sql.py

5️⃣ 生成图表

python visualize.py
