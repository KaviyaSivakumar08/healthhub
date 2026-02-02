import sqlite3

conn = sqlite3.connect('symptoms.db')

conn.execute("""
CREATE TABLE IF NOT EXISTS health_data (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    date TEXT,
    bp INTEGER,
    sugar INTEGER,
    notes TEXT
)
""")

conn.commit()
conn.close()
print("✅ Database created successfully")
