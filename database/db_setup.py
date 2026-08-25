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

    cr.execute('DROP TABLE IF EXISTS logs')
    cr.execute('''
        CREATE TABLE IF NOT EXISTS logs(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            food_id INTEGER NOT NULL,
            grams INTGER NOT NULL,
            date TEXT NOT NULL, 
            FOREIGN KEY (user_id) REFERENCES users (id),
            FOREIGN KEY (food_id) REFERENCES foods (id)
        )
    
    ''')

    con.commit()
    con.close()
    print("Database rules enforced successfully!")

if __name__ == "__main__":
    setup_database()
