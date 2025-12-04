from flask import Flask, jsonify, request, render_template
from app.models import ItemStore

app = Flask(__name__)
store = ItemStore()

@app.route("/")
def index():
    items = store.all()
    return render_template("index.html", items=items)

@app.route("/api/items", methods=["GET"])
def get_items():
    return jsonify(store.all())

@app.route("/api/items", methods=["POST"])
def create_item():
    data = request.get_json()
    if not data or "name" not in data:
        return jsonify({"error":"name required"}), 400
    item = store.add(data["name"])
    return jsonify(item), 201

if __name__ == "__main__":
    app.run(port=5000)
