import sqlite3

DB_NAME = "visitors.db"

conn = sqlite3.connect(DB_NAME)
cur = conn.cursor()

cur.execute("UPDATE visitors SET time_out = NULL WHERE time_out IN ('None', 'none', '', 'NULL', 'null')")
conn.commit()
conn.close()

print("Cleaned up visitors table — all 'None' strings replaced with real NULLs.")
