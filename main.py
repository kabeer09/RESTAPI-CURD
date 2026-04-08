from flask import Flask, request

app = Flask(__name__)



products = [
    {"id": 1, "name": "Laptop", "price": 50000},
    {"id": 2, "name": "Phone", "price": 20000},
    {"id": 3, "name": "Headphones", "price": 2000}
]


def find_product(product_id):
    for product in products:
        if product["id"] == product_id:
            return product
    return None



@app.route("/products", methods=["POST"])
def create_product():
    data = request.json

    if not data:
        return {"error": "Invalid JSON"}, 400

    
    if find_product(data.get("id")):
        return {"error": "Product with this ID already exists"}, 400

    products.append(data)
    return {"message": "Product created", "data": data}, 201



@app.route("/products", methods=["GET"])
def get_products():
    return {"products": products}, 200



@app.route("/products/<int:product_id>", methods=["GET"])
def get_product(product_id):
    product = find_product(product_id)

    if not product:
        return {"error": "Product not found"}, 404

    return {"product": product}, 200



@app.route("/products/<int:product_id>", methods=["PUT"])
def update_product(product_id):
    product = find_product(product_id)

    if not product:
        return {"error": "Product not found"}, 404

    data = request.json
    if not data:
        return {"error": "Invalid JSON"}, 400

    product.update(data)
    return {"message": "Product updated", "data": product}, 200



@app.route("/products/<int:product_id>", methods=["DELETE"])
def delete_product(product_id):
    product = find_product(product_id)

    if not product:
        return {"error": "Product not found"}, 404

    products.remove(product)
    return {"message": "Product deleted", "data": product}, 200


if __name__ == "__main__":
    app.run(debug=True)
    
    
    
    

