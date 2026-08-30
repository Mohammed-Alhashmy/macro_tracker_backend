# Macro Tracker API

A robust back-end system designed to log daily nutritional intake, track macronutrients, and manage user dietary records efficiently.

## Core Features
* **User Management:** Secure registration and authentication system.
* **Food Database:** Store and retrieve food items with detailed nutritional values.
* **Daily Logging:** Record meals and portion sizes tied to specific users and dates.
* **Nutritional Summary:** Automated calculation of daily total calories, protein, carbohydrates, and fats.

## Tech Stack
* **Language:** Python 3
* **Framework:** Flask
* **Database:** SQLite

## API Endpoints

| Endpoint | Method | Description |
| :--- | :--- | :--- |
| `/api/register` | POST | Register a new user |
| `/api/login` | POST | Authenticate user and initiate session |
| `/api/foods` | GET/POST | Retrieve food list or add a new food item |
| `/api/logs` | POST | Log a new meal for a specific date |
| `/api/logs/summary` | GET | Retrieve calculated daily macros summary |

## Local Setup & Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/Mohammed-Alhashmy/macro_tracker_backend.git
   ```

2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   
   python app.py