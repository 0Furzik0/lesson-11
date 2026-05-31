import sqlite3

connection = sqlite3.connect('Steam.sq3', 3)
cur = connection.cursor()

#cur.execute("CREATE TABLE Steam (name TEXT, description TEXT, games number)")
cur.execute("INSERT INTO Steam (name, description, games) VALUES ('Player228', 'I like games',100);")
cur.execute("SELECT name, description FROM Steam WHERE name ==\"Player228\";")
print(cur.fetchall())
connection.commit()
connection.close()