import sqlite3, os

DB_DIR = os.path.join(os.getcwd(), "data")
DB_PATH = os.path.join(DB_DIR, "users.db")
os.makedirs(DB_DIR, exist_ok=True)

conn = sqlite3.connect(DB_PATH)
c = conn.cursor()
c.execute("""
CREATE TABLE IF NOT EXISTS users(
  username TEXT PRIMARY KEY,
  password TEXT NOT NULL
);
""")
c.execute("DELETE FROM users;")
c.executemany(
    "INSERT OR REPLACE INTO users(username,password) VALUES(?,?)",
    [("alice","alicepass"), ("bob","bobpass"), ("admin","supersecret")]
)
conn.commit()
conn.close()
print("Initialized DB at", DB_PATH)
