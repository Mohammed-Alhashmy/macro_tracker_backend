import sqlite3

class User:
    def __init__(self, user, d_calories, user_id=None):
        self.user_id = user_id

        self.user = user

        self.d_calories = d_calories

    def save_db(self, db_path="database/macro_tracker.db"):
        connect = sqlite3.connect(db_path)

        cr = connect.cursor()

        cr.execute('''
            INSERT INTO users (user, daily_calories)
            VALUES (?, ?)
        
        ''',(self.user, self.d_calories)
        )

        self.user_id = cr.lastrowid
        connect.commit()
        connect.close()

# تجربة إضافة مستخدم
test_user = User("Fahad", 2500)
test_user.save_db()





