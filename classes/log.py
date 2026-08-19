from user import User
from food import Food

class MealLog:
    def __init__(self, user, food, servings, data):
        self.user = user
        self.food = food
        self.servings = servings
        self.data = data

    def calculate_total_calories(self):

        return self.food.calories * self.servings

    def get_result(self):

        total_calories = self.calculate_total_calories()

        #If Not work I WILL check User class and Food class

        return f"In :{self.data} {self.user.user} ate {self.servings} {self.food.name} and The calories is :({total_calories})"          
