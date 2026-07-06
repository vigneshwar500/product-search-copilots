from flask import Flask, render_template, jsonify, request
import json
import webbrowser
from threading import Timer

from ai_search import ai_search

app = Flask(__name__)

# ==========================
# LOAD PRODUCTS
# ==========================

with open("products.json", "r", encoding="utf-8") as file:
    products = json.load(file)

# ==========================
# TEMP DATABASES
# ==========================

orders = []
complaints = []

# ==========================
# AUTO OPEN BROWSER
# ==========================

def open_browser():
    webbrowser.open_new("http://127.0.0.1:5000")

# ==========================
# HOME PAGE
# ==========================

@app.route("/")
def home():
    return render_template("index.html")

# ==========================
# LOGIN PAGE
# ==========================

@app.route("/login")
def login():
    return render_template("login.html")

# ==========================
# GET PRODUCTS
# ==========================

@app.route("/products")
def get_products():
    return jsonify(products)

# ==========================
# AI SEARCH
# ==========================

@app.route("/search")
def search_products():

    query = request.args.get("q", "")

    print("\n=========================")
    print("User Query:", query)

    if query == "":
        return jsonify(products)

    results = ai_search(query)

    print("Results Returned:")
    print(results)
    print("=========================\n")

    return jsonify(results)

# ==========================
# PLACE ORDER
# ==========================

@app.route("/place-order", methods=["POST"])
def place_order():

    data = request.json

    product_id = data.get("product_id")

    selected_product = None

    for product in products:
        if product["id"] == product_id:
            selected_product = product
            break

    if selected_product:

        orders.append(selected_product)

        return jsonify({
            "success": True,
            "message": "Order placed successfully"
        })

    return jsonify({
        "success": False
    })

# ==========================
# GET ORDERS
# ==========================

@app.route("/orders")
def get_orders():
    return jsonify(orders)

# ==========================
# SUBMIT COMPLAINT
# ==========================

@app.route("/submit-complaint", methods=["POST"])
def submit_complaint():

    data = request.json

    complaints.append(data)

    return jsonify({
        "message": "Complaint submitted successfully"
    })

# ==========================
# RUN FLASK
# ==========================

if __name__ == "__main__":
    Timer(1, open_browser).start()
    app.run(debug=True)