import sqlite3


class Food:
    def __init__(self, food_id, name, protein, fat, carbs, calories):

        self.food_id = food_id
        self.name = name
        self.protein = protein
        self.fat = fat
        self.carbs = carbs
        self.calories = calories

    @classmethod
    def add_food(cls, name, protein, fat, carbs, calories):

        try:
            connect = sqlite3.connect("database/macro_tracker.db")
            cr = connect.cursor()

            cr.execute('''
                INSERT INTO foods (name, protein, fat, carbs, calories)
                VALUES (?, ?, ?, ?, ?)
            ''',(name, protein, fat, carbs, calories))

            connect.commit()
            connect.close()
            return True

        except sqlite3.IntegrityError:
            return False

    @classmethod
    def get_all_food(cls):
        connect = sqlite3.connect("database/macro_tracker.db")
        cr = connect.cursor()

        cr.execute("SELECT id, name, protein, fat, carbs, calories FROM foods")
        foods_data = cr.fetchall()
        connect.close()

        foods_list = []

        for row in foods_data:
            foods_list.append({

                "id" : row[0],
                "name" : row[1],
                "protein" : row[2],
                "fat" : row[3],
                "carbs" : row[4],
                "calories" : row[5]

            })

            return foods_list