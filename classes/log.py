import sqlite3
class Log:
    def __init__(self, user_id, food_id, grams, date, log_id=None):

        self.log_id = log_id
        self.user_id = user_id
        self.food_id = food_id
        self.grams = grams
        self.date = date

    @classmethod
    def add_log(cls, user_id, food_id, grams, date):
        try:
            connect = sqlite3.connect('database/macro_tracker.db')
            cr = connect.cursor()
            cr.execute('PRAGMA foreign_keys = ON')

            cr.execute('''
                INSERT INTO logs (user_id, food_id, grams, date)
                VALUES (?, ?, ?, ?)
            ''', (user_id, food_id, grams, date))

            connect.commit()
            connect.close()
            return True
        
        except sqlite3.Error as e:
            print(f"====== SQLITE ERROR: {e} ======")
            return False

    @classmethod
    def get_daily_summary(cls, user_id, date):

        connect = sqlite3.connect('database/macro_tracker.db')
        cr = connect.cursor()

        cr.execute('''
        SELECT foods.name, foods.calories, foods.protein, foods.carbs, foods.fat, logs.grams
        FROM logs
        JOIN foods ON logs.food_id = foods.id
        WHERE logs.user_id = ? AND logs.date = ?
        ''', (user_id, date))

        records = cr.fetchall()
        
        connect.close()

        return records
            
