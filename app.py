from flask import Flask, render_template, jsonify, request

app = Flask(__name__)

# PRODUCTS DATABASE

products = [

    # MOBILES

    {
        "id": 1,
        "name": "iPhone 15 Pro",
        "price": "₹1,29,999",
        "category": "Mobile",
        "image": "https://images.unsplash.com/photo-1695048133142-1a20484d2569?q=80&w=1170&auto=format&fit=crop",
        "description": "Apple flagship smartphone with A17 Pro chip."
    },

    {
        "id": 2,
        "name": "Samsung Galaxy S24 Ultra",
        "price": "₹1,09,999",
        "category": "Mobile",
        "image": "https://images.unsplash.com/photo-1610945265064-0e34e5519bbf?q=80&w=1170&auto=format&fit=crop",
        "description": "Premium Samsung flagship with AI camera features."
    },

    {
        "id": 3,
        "name": "Redmi Note 13 Pro",
        "price": "₹24,999",
        "category": "Mobile",
        "image": "https://images.unsplash.com/photo-1511707171634-5f897ff02aa9?q=80&w=1170&auto=format&fit=crop",
        "description": "Powerful Redmi smartphone with AMOLED display."
    },

    {
        "id": 4,
        "name": "Vivo V30",
        "price": "₹32,999",
        "category": "Mobile",
        "image": "https://images.unsplash.com/photo-1512499617640-c74ae3a79d37?q=80&w=1170&auto=format&fit=crop",
        "description": "Slim Vivo smartphone with portrait camera."
    },

    {
        "id": 5,
        "name": "Realme GT Neo",
        "price": "₹29,999",
        "category": "Mobile",
        "image": "https://images.unsplash.com/photo-1580910051074-3eb694886505?q=80&w=1170&auto=format&fit=crop",
        "description": "Realme gaming smartphone with fast charging."
    },

    {
        "id": 6,
        "name": "OnePlus 12",
        "price": "₹64,999",
        "category": "Mobile",
        "image": "https://images.unsplash.com/photo-1598327105666-5b89351aff97?q=80&w=1170&auto=format&fit=crop",
        "description": "Flagship OnePlus mobile with Snapdragon processor."
    },

    # LAPTOPS

    {
        "id": 8,
        "name": "HP Victus Gaming",
        "price": "₹84,999",
        "category": "Laptop",
        "image": "https://images.unsplash.com/photo-1603302576837-37561b2e2302?q=80&w=1170&auto=format&fit=crop",
        "description": "HP gaming laptop with RTX graphics."
    },

    {
        "id": 9,
        "name": "Lenovo Legion 5",
        "price": "₹1,05,000",
        "category": "Laptop",
        "image": "https://images.unsplash.com/photo-1496181133206-80ce9b88a853?q=80&w=1170&auto=format&fit=crop",
        "description": "Lenovo gaming laptop with Ryzen processor."
    },

    {
        "id": 10,
        "name": "Dell XPS 15",
        "price": "₹1,45,999",
        "category": "Laptop",
        "image": "https://images.unsplash.com/photo-1498050108023-c5249f4df085?q=80&w=1170&auto=format&fit=crop",
        "description": "Premium Dell productivity laptop."
    },

    # AUDIO

    {
        "id": 11,
        "name": "Sony WH-1000XM5",
        "price": "₹29,999",
        "category": "Audio",
        "image": "https://images.unsplash.com/photo-1505740420928-5e560c06d30e?q=80&w=1170&auto=format&fit=crop",
        "description": "Noise cancelling premium headphones."
    },

    {
        "id": 12,
        "name": "JBL Flip 6",
        "price": "₹11,999",
        "category": "Speaker",
        "image": "https://images.unsplash.com/photo-1545454675-3531b543be5d?q=80&w=1170&auto=format&fit=crop",
        "description": "Portable waterproof Bluetooth speaker."
    },

    # SMARTWATCHES

    {
        "id": 13,
        "name": "Apple Watch Series 9",
        "price": "₹45,999",
        "category": "Smartwatch",
        "image": "https://images.unsplash.com/photo-1523275335684-37898b6baf30?q=80&w=1170&auto=format&fit=crop",
        "description": "Advanced Apple smartwatch with fitness tracking."
    },

    {
        "id": 14,
        "name": "Samsung Galaxy Watch 6",
        "price": "₹32,999",
        "category": "Smartwatch",
        "image": "https://images.unsplash.com/photo-1434493789847-2f02dc6ca35d?q=80&w=1170&auto=format&fit=crop",
        "description": "Samsung smartwatch with AMOLED display."
    },

    # DRONES

    {
        "id": 15,
        "name": "DJI Mini 4 Pro",
        "price": "₹89,999",
        "category": "Drone",
        "image": "https://images.unsplash.com/photo-1473968512647-3e447244af8f?q=80&w=1170&auto=format&fit=crop",
        "description": "Professional drone with 4K camera."
    },

    # MOUSE

    {
        "id": 16,
        "name": "Logitech MX Master 3S",
        "price": "₹9,999",
        "category": "Mouse",
        "image": "https://images.unsplash.com/photo-1527814050087-3793815479db?q=80&w=1170&auto=format&fit=crop",
        "description": "Premium wireless productivity mouse."
    },

    # DESKTOPS

    {
        "id": 17,
        "name": "HP OMEN Desktop",
        "price": "₹1,35,999",
        "category": "Desktop",
        "image": "https://images.unsplash.com/photo-1587202372775-e229f172b9d7?q=80&w=1170&auto=format&fit=crop",
        "description": "Gaming desktop with RTX graphics card."
    },

    # SHIRTS

    {
        "id": 19,
        "name": "Nike Sports T-Shirt",
        "price": "₹2,499",
        "category": "Shirt",
        "image": "https://images.unsplash.com/photo-1521572163474-6864f9cf17ab?q=80&w=1170&auto=format&fit=crop",
        "description": "Comfortable Nike sports wear."
    },

    {
        "id": 20,
        "name": "Puma Casual Shirt",
        "price": "₹1,999",
        "category": "Shirt",
        "image": "https://images.unsplash.com/photo-1602810318383-e386cc2a3ccf?q=80&w=1170&auto=format&fit=crop",
        "description": "Stylish Puma casual shirt."
    }

]

# ORDERS DATABASE

orders = []

# COMPLAINTS DATABASE

complaints = []


# HOME PAGE

@app.route("/")
def home():
    return render_template("index.html")


# GET PRODUCTS

@app.route("/products")
def get_products():
    return jsonify(products)


# SEARCH PRODUCTS

@app.route("/search")
def search_products():

    query = request.args.get("q", "").lower()

    filtered_products = []

    for product in products:

        if (
            query in product["name"].lower()
            or
            query in product["category"].lower()
            or
            query in product["description"].lower()
        ):
            filtered_products.append(product)

    return jsonify(filtered_products)


# PLACE ORDER

@app.route("/place-order", methods=["POST"])
def place_order():

    data = request.json

    product_id = data.get("product_id")

    selected_product = None

    for product in products:

        if product["id"] == product_id:
            selected_product = product

    if selected_product:

        orders.append(selected_product)

        return jsonify({
            "success": True,
            "message": "Order placed successfully"
        })

    return jsonify({
        "success": False
    })


# GET ORDERS

@app.route("/orders")
def get_orders():
    return jsonify(orders)


# SUBMIT COMPLAINT

@app.route("/submit-complaint", methods=["POST"])
def submit_complaint():

    data = request.json

    complaints.append(data)

    return jsonify({
        "message": "Complaint submitted successfully"
    })


# RUN APP

if __name__ == "__main__":
    app.run(debug=True)