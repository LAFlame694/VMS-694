import sqlite3
from datetime import datetime

DB_NAME = "database/visitors.db"

def connect():
    return sqlite3.connect(DB_NAME)

def init_db():
    conn = connect()
    cur  = conn.cursor()
    cur.execute('''
        CREATE TABLE IF NOT EXISTS visitors (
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

def insert_visitor(name, phone, id_number, person_to_visit, reason, time_in, time_out=None):
    """
    Adds a new visitor record.
    time_out can be None at the time of entry.
    """
    conn = connect()
    cur  = conn.cursor()
    cur.execute('''
        INSERT INTO visitors (full_name, id_number, phone, person_to_visit, reason, time_in, time_out)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    ''', (name, phone, id_number, person_to_visit, reason, time_in, time_out))
    
    conn.commit()
    conn.close()

#------------------ fetch all visitors ------------------#
def fetch_visitors():
    conn = connect()
    cur  = conn.cursor()
    cur.execute('SELECT * FROM visitors')
    rows = cur.fetchall()
    conn.close()
    return rows

#------------------ update visitor time out ------------------#
def update_time_out(visitor_id, time_out):
    conn = connect()
    cur  = conn.cursor()
    cur.execute('''
        UPDATE visitors
        SET time_out = ?
        WHERE id = ?
    ''', (time_out, visitor_id))
    conn.commit()
    conn.close()

#------------------ delete visitor record ------------------#
def delete_visitor(visitor_id):
    conn = connect()
    cur = conn.cursor()
    cur.execute("DELETE FROM visitors WHERE id = ?", (visitor_id,))
    conn.commit()
    conn.close()
