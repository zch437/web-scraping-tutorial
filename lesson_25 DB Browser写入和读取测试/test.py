import sqlite3

# 1. 连接数据库（如果没有 test.db 会自动创建！）
conn = sqlite3.connect("test.db")
cursor = conn.cursor()

# 2. 创建表（如果不存在就创建）
cursor.execute('''
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT,
    password TEXT
)
''')

# 3. 写入一条测试数据（注册功能的本质就是这个）
cursor.execute("INSERT INTO users (username, password) VALUES (?, ?)", ("测试用户1", "123456"))
conn.commit()  # 保存！

# 4. 读取数据（登录功能的本质就是这个）
cursor.execute("SELECT * FROM users")
all_users = cursor.fetchall()

print("📊 数据库里的所有数据：")
for user in all_users:
    print(user)

# 关闭连接
conn.close()