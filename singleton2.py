import sqlite3

class DatabaseConnection:
    _instance = None

    def __new__(cls, *args, **kwargs):
        if cls._instance is None:
            cls._instance = super(DatabaseConnection, cls).__new__(cls)
        return cls._instance

    def __init__(self, db_name):
        if not hasattr(self, 'connection'):
            self.connection = sqlite3.connect(db_name)
            self.cursor = self.connection.cursor()

    def query(self, sql, params=[]):
        self.cursor.execute(sql, params)
        self.connection.commit()

    def fetch(self):
        return self.cursor.fetchall()

    def close(self):
        self.connection.close()
        DatabaseConnection._instance = None

db1 = DatabaseConnection("database.db")

db1.query("""
CREATE TABLE IF NOT EXISTS users (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT
)
""")

db1.query("INSERT INTO users(name) VALUES(?)", ("Cristiano Ronaldo",))
db1.query("INSERT INTO users(name) VALUES(?)", ("Luke Hemmings",))

db2 = DatabaseConnection("database.db")
db2.query("INSERT INTO users(name) VALUES(?)", ("Harry Styles",))
db2.query("SELECT *FROM users")
print(db2.fetch()) 

db2.close()

