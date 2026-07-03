from flask import Flask, jsonify, request, render_template
from openfood import fetch_by_barcode, search_by_name

app = Flask(__name__, static_folder='static', template_folder='templates')

# Simulated in-memory database
inventory = [
    {
        "id": 1,
        "product_name": "Organic Almond Milk",
        "brands": "Silk",
        "ingredients_text": "Filtered water, almonds, cane sugar",
        "barcode": "0000000000001",
        "price": 3.99,
        "stock": 20,
        "extra": {"status": 1}
    }
]


def next_id():
    if not inventory:
        return 1
    return max(item["id"] for item in inventory) + 1


@app.route("/")
def index():
    return render_template('index.html', inventory=inventory)


@app.route('/inventory', methods=['GET'])
def get_inventory():
    return jsonify(inventory)


@app.route('/inventory/<int:item_id>', methods=['GET'])
def get_item(item_id):
    item = next((i for i in inventory if i['id'] == item_id), None)
    if not item:
        return jsonify({'error': 'Not found'}), 404
    return jsonify(item)


@app.route('/inventory', methods=['POST'])
def add_item():
    data = request.get_json() or {}
    new = {
        'id': next_id(),
        'product_name': data.get('product_name'),
        'brands': data.get('brands'),
        'ingredients_text': data.get('ingredients_text', ''),
        'barcode': data.get('barcode'),
        'price': float(data.get('price', 0)),
        'stock': int(data.get('stock', 0)),
        'extra': data.get('extra', {})
    }
    inventory.append(new)
    return jsonify(new), 201


@app.route('/inventory/<int:item_id>', methods=['PATCH'])
def update_item(item_id):
    data = request.get_json() or {}
    item = next((i for i in inventory if i['id'] == item_id), None)
    if not item:
        return jsonify({'error': 'Not found'}), 404
    # update allowed fields
    for k in ('product_name', 'brands', 'ingredients_text', 'barcode'):
        if k in data:
            item[k] = data[k]
    if 'price' in data:
        item['price'] = float(data['price'])
    if 'stock' in data:
        item['stock'] = int(data['stock'])
    if 'extra' in data:
        item['extra'].update(data['extra'])
    return jsonify(item)


@app.route('/inventory/<int:item_id>', methods=['DELETE'])
def delete_item(item_id):
    global inventory
    before = len(inventory)
    inventory = [i for i in inventory if i['id'] != item_id]
    if len(inventory) == before:
        return jsonify({'error': 'Not found'}), 404
    return jsonify({'result': 'deleted'})


@app.route('/inventory/find', methods=['GET'])
def find_and_add():
    barcode = request.args.get('barcode')
    name = request.args.get('name')
    if barcode:
        product = fetch_by_barcode(barcode)
    elif name:
        product = search_by_name(name)
    else:
        return jsonify({'error': 'provide barcode or name'}), 400

    if not product:
        return jsonify({'error': 'product not found'}), 404

    # enhance and add to inventory
    new = {
        'id': next_id(),
        'product_name': product.get('product_name') or product.get('name'),
        'brands': product.get('brands'),
        'ingredients_text': product.get('ingredients_text', ''),
        'barcode': product.get('code') or product.get('barcode'),
        'price': float(request.args.get('price', 0)),
        'stock': int(request.args.get('stock', 0)),
        'extra': {'source': 'openfood', 'status': product.get('status', 0), 'raw': product}
    }
    inventory.append(new)
    return jsonify(new), 201


if __name__ == '__main__':
    app.run(debug=True)
