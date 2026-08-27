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

<<<<<<< HEAD
        total_calories = 0
        total_protein = 0
        total_carbs = 0
        total_fat = 0

        for row in records :
            total_calories += (row[1] / 100) * row[5] 
            total_protein += (row[2] / 100) * row[5] 
            total_carbs += (row[3] / 100) * row[5]
            total_fat += (row[4] / 100) * row[5]
        
        return {
                "total_calories": round(total_calories, 2),
                "total_protein": round(total_protein, 2),
                "total_carbs": round(total_carbs, 2),
                "total_fat": round(total_fat, 2)
                }
=======
        return records
>>>>>>> 1cb670804ed71dfc7c4001ff497381faecdf4db4
            
