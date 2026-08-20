import sqlite3
from werkzeug.security import generate_password_hash, check_password_hash

class User:
    def __init__(self, user, daily_calories, password, user_id=None):

        self.password_hash = generate_password_hash(password)
        self.user_id = user_id
        self.user = user
        self.daily_calories = daily_calories





    # I need to review it later.
    def register(self, db_path='database/macro_tracker.db'):

        connect = sqlite3.connect(db_path)
        cr = connect.cursor()

        try:
            cr.execute('''
                INSERT INTO users (user, password_hash, daily_calories)
                VALUES (?, ?, ?)
                
            ''',(self.user, self.password_hash, self.daily_calories))
            self.user_id = cr.lastrowid

            connect.commit()

            print(f"Account for : {self.user} Created Successfully !")
            
            return True

        except sqlite3.IntegrityError:

            print("Error Username already Taken .")

            return False

        finally: 
            connect.close()

    @staticmethod
    def login (user, password, db_path='database/macro_tracker.db'):

        connect = sqlite3.connect(db_path)                                                         
        cr = connect.cursor()

        cr.execute('''
                SELECT id, user, password_hash, daily_calories FROM users WHERE user = ?

                ''',(user,))
        user_data = cr.fetchone()
        connect.close()


        
        if user_data:

            stored_hash = user_data[2]

            if check_password_hash(stored_hash, password):

                print(f"Welcome back, {user}")

                return User(
                    user=user_data[1],
                    password="DUMMY_PASS",
                    daily_calories=user_data[3],
                    user_id=user_data[0]
                    )

        print("Invalid username or password.")

        return None
            
















