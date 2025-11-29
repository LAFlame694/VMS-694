import sqlite3
import os

db_path = "database/visitors.db"

# delete old db
if os.path.exists(db_path):
    os.remove(db_path)

# create new db
conn = sqlite3.connect(db_path)
cur = conn.cursor()

cur.execute('''
    CREATE TABLE visitors (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        full_name TEXT NOT NULL,
        id_number TEXT NOT NULL,
        phone TEXT NOT NULL,
        person_to_visit TEXT,
        reason TEXT,
        time_in TEXT,
        time_out TEXT
    )
''')

conn.commit()
conn.close()

print("Database RESET and new table created.")
