import sqlite3

conn = sqlite3.connect("data/bluestock_mf.db")

with open("sql/analytical_queries.sql", "r") as file:
    queries = file.read().split(";")

for i, query in enumerate(queries, start=1):

    if query.strip():
        print(f"\nQUERY {i}")
        print("-" * 50)

        cursor = conn.execute(query)
        rows = cursor.fetchall()

        for row in rows[:10]:
            print(row)

        print("Total rows:", len(rows))

conn.close()