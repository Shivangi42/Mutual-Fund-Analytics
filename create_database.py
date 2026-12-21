import sqlite3

conn = sqlite3.connect("data/bluestock_mf.db")

conn.executescript(
    open("sql/schema.sql").read()
)

tables = conn.execute("""
    SELECT name
    FROM sqlite_master
    WHERE type = 'table'
      AND name NOT LIKE 'sqlite_%'
""").fetchall()

print("Created tables:")
print(tables)

conn.close()