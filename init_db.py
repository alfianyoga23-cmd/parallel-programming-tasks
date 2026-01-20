import sqlite3
import os

os.makedirs("data", exist_ok=True)  # bikin folder data kalau belum ada

conn = sqlite3.connect("data/data.db")
c = conn.cursor()

# buat tabel jika belum ada
c.execute('''
CREATE TABLE IF NOT EXISTS items (
    id INTEGER PRIMARY KEY,
    name TEXT,
    price REAL
)
''')

# insert contoh data
c.execute("INSERT INTO items (name, price) VALUES ('Item A', 100)")
c.execute("INSERT INTO items (name, price) VALUES ('Item B', 200)")

conn.commit()
conn.close()
