# import sqlite3
 
# conn = sqlite3.connect('instance/taskmanager.db')
# cursor = conn.cursor()
 
# cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
# tables = cursor.fetchall()
# print("Tables:", tables)
 
# if ('user',) in tables:
#     cursor.execute("SELECT * FROM user")
#     print("Users:", cursor.fetchall())
 
# conn.close()
 
import sqlite3
 
conn = sqlite3.connect('instance/taskmanager.db')
cursor = conn.cursor()
 
cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
tables = cursor.fetchall()
print("Tables:", tables)
 
if ('user',) in tables:
    cursor.execute("SELECT * FROM user")
    print("Users:", cursor.fetchall())
 
if ('task',) in tables:
    cursor.execute("SELECT * FROM task")
    print("Tasks:", cursor.fetchall())
 
conn.close()