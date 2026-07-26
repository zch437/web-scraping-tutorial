import sqlite3

# 连接数据库
conn = sqlite3.connect("test.db")
cursor = conn.cursor()

# 执行查询：读取 id + username + password
cursor.execute("SELECT id, username, password FROM users")

# 获取所有数据
all_data = cursor.fetchall()

# 打印每一行（包括 id）
print("✅ 数据库里的所有数据（含ID）：")
print("----------------------------------")

# 循环打印：编号、用户名、密码
for data in all_data:
    id = data[0]  # 第一个是 id
    username = data[1]  # 第二个是用户名
    password = data[2]  # 第三个是密码

    print(f"ID：{id}  |  用户名：{username}  |  密码：{password}")

print("----------------------------------")

# 关闭连接
conn.close()