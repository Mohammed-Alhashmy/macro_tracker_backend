import sqlite3

def setup_database():
    con = sqlite3.connect("database/macro_tracker.db")
    cr = con.cursor()

    cr.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user TEXT UNIQUE NOT NULL,
            password_hash TEXT NOT NULL,
            daily_calories INTEGER NOT NULL
        )
    ''')

    cr.execute('DROP TABLE IF EXISTS foods')

    cr.execute('''
        CREATE TABLE foods (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT UNIQUE NOT NULL,
            protein REAL NOT NULL,
            fat REAL NOT NULL,
            carbs REAL NOT NULL,
            calories INTEGER NOT NULL
        )
    ''')

    con.commit()
    con.close()
    print("Database rules enforced successfully!")

if __name__ == "__main__":
    setup_database()
