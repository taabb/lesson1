from flask import Flask, render_template, redirect, url_for, request, jsonify
from flask_cors import CORS

import os

app = Flask(__name__)
CORS(app, origins=['http://127.0.0.1:5500', 'http://localhost:5500'])

data = []

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/get_data", methods=["POST", "GET"])
def get_data():
    return jsonify(data)

@app.route("/api/submit", methods=["POST", "GET"])
def submit_data():
    data_var = request.get_json()

    # Обрабатываем полученные данные
    user_name = data_var.get('name')
    user_email = data_var.get('email')

    new_entry = {"name": user_name, "email": user_email}
    data.append(new_entry)

    result = {
        "status": "success",
        "message": f"Привет, {user_name}!",
        "received_data": data_var
    }

    return jsonify(result), 200





if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
