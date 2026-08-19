class Food:
    def __init__(self, name, protein, fat, carbs, calories):

        self.name = name
        self.protein = protein
        self.fat = fat
        self.carbs = carbs
        self.calories = calories

    def get_macros(self):

        return f"{self.name} Contain : {self.calorise}, {self.protein}, {self.carbs}, {self.fat}"