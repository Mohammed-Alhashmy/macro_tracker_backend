from flask import Flask, jsonify, request
from classes.user import User
from classes.food import Food
from classes.log import Log
import json


app = Flask(__name__)


@app.route('/', methods=['GET'])
def home():

    return jsonify({
            "status": "success",
            "message": "Welcome to  Macro Tracker API"

    }), 200


@app.route('/api/register', methods=['POST'])
def register():

    data = request.get_json()

    if not data or not all(key in data for key in ('user', 'password', 'daily_calories')):

        return jsonify({"error" : "Missing required fields (user, password, daily_calories)"}), 400

    new_user = User(
        user = data['user'],
        password = data['password'],
        daily_calories = data['daily_calories']
    )

    if new_user.register():

        return jsonify({"message": f"User '{data['user']}' registered successfully!"}), 201
    else:
        return jsonify({"error": "User already exists"}), 409

@app.route('/api/login', methods=['POST'])
def login():
    data = request.get_json()

    if not data or not all(key in data for key in ('user', 'password')):
        return jsonify({"error" : "Missing user or password"}), 400

    user = User.login(data['user'], data['password'])

    if user : 
        return jsonify({

            "message" : "Login successful",
            "user" : {
                "id" : user.user_id,
                "user" : user.user,
                "daily_calories" : user.daily_calories
            }
        }), 200
    else:
        return jsonify({"error": "Invalid username or password"}), 401

@app.route('/api/foods', methods=['GET'])
def get_foods():
    foods_list = Food.get_all_food()
    return jsonify({"foods": foods_list}),200

@app.route('/api/foods', methods=['POST'])
def add_food_route():
    data = request.get_json()

    required_keys = ('name', 'protein', 'fat', 'carbs', 'calories')
    if not data or not all (key in data for key in required_keys):
        return jsonify({"error": "Missing required fields (name, protein, fat, carbs, calories)"}), 400 

    success = Food.add_food(
        name = data['name'],
        protein = data['protein'],
        fat = data['fat'],
        carbs = data['carbs'],
        calories = data['calories']
    )

    if success:
        return jsonify({"message": f"Food '{data['name']}' added successfully!"}), 201
    else:
        return jsonify({"error": "Food already exists"}), 409

@app.route('/api/logs', methods=['POST'])
def log_meal():
    data = request.get_json()

    required_keys = ('user_id', 'food_id', 'grams', 'date')
    if not data or not all(key in data for key in required_keys):
        return jsonify({"error": "Missing fields (user_id, food_id, grams, date)"}), 400

    success = Log.add_log(
        user_id=data['user_id'],
        food_id=data['food_id'],
        grams=data['grams'],
        date=data['date']
    )

    if success:
        return jsonify({"message": "Meal logged successfully!"}), 201
    else:
        return jsonify({"error": "Database error: Invalid user_id or food_id"}), 400
<<<<<<< HEAD


@app.route('/api/logs/summary', methods=['GET'])
def get_summary():
    user_id = request.args.get('user_id')
    date = request.args.get('date')

    if not user_id or not date:
        return jsonify({"error" : "Missing user_id or date"}), 400 


    summary = Log.get_daily_summary(user_id, date)

    if summary :
        return jsonify(summary), 200
    else:
        return jsonify({"error": "Database error: Invalid user_id or date"}), 404

 
        
=======
>>>>>>> 1cb670804ed71dfc7c4001ff497381faecdf4db4


if __name__ == '__main__':  
    app.run(debug=True, port=5001)