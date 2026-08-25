import sqlite3

def add_user():
    con = sqlite3.connect("database/macro_tracker.db")
    cr = con.cursor()
    
    try:
        cr.execute('''
            INSERT INTO users (user, password_hash, daily_calories)
            VALUES (?, ?, ?)
        ''', ('Mohammed', 'hashed_password_123', 2000))
        con.commit()
        print("Test user added successfully with ID 1!")
    except sqlite3.IntegrityError:
        print("User already exists.")
        
    con.close()

if __name__ == "__main__":
    add_user()