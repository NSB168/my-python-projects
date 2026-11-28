import sqlite3

conn = sqlite3.connect('game.db')
cursor = conn.cursor()

cursor.execute("DROP TABLE IF EXISTS players")
cursor.execute("DROP TABLE IF EXISTS stats")

cursor.execute("CREATE TABLE players (id INTEGER PRIMARY KEY, name TEXT, golda INTEGER)")
cursor.execute("CREATE TABLE stats (player_id INTEGER, zombies_killed INTEGER)")

# Добавляем игроков
cursor.execute("INSERT INTO players (name, golda) VALUES ('Киря', 500)")
cursor.execute("INSERT INTO players (name, golda) VALUES ('Вова', 100)")
cursor.execute("INSERT INTO players (name, golda) VALUES ('Лёха', 0)") # У Лёхи нет статы!

# Добавляем статистику
cursor.execute("INSERT INTO stats (player_id, zombies_killed) VALUES (1, 10)") # Киря убил 10
cursor.execute("INSERT INTO stats (player_id, zombies_killed) VALUES (2, 2)")  # Вова убил 2
conn.commit()

print("--- Обычный JOIN ---")
cursor.execute(''' 
    SELECT players.name, stats.zombies_killed
    FROM players
    JOIN stats ON players.id = stats.player_id
''')
print(cursor.fetchall())

print("--- left JOIN ---")
cursor.execute(''' 
    SELECT players.name, stats.zombies_killed
    FROM players
    LEFT JOIN stats ON players.id = stats.player_id
''')
print(cursor.fetchall())
cursor.execute("UPDATE shop SET price = 50 WHERE item_name = 'Меч паладина'")
cursor.execute("SELECT item_name, price FROM shop")
print("Проверка цен в базе:", cursor.fetchall())
conn.commit()
conn.close()