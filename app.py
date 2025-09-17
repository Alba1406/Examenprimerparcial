from flask import Flask, jsonify, request
app = Flask(__name__)

productos = [
    {"id": 1, "nombre": "Laptop", "precio": 5500},
    {"id": 2, "nombre": "Mouse", "precio": 150},
    {"id": 3, "nombre": "Teclado", "precio": 250}
]

@app.route("/")
def index():
    return "Bienvenido al sistema de productos."

@app.route('/acerca')
def acerca():
    info = {
        "aplicacion": "Gestión de Productos",
        "version": 1.0,
        "autor": "Miriam"
    }
    return jsonify(info)

#ejercicio 2 parte 1
@app.route('/productos', methods=['GET'])
def get_productos():
    return jsonify(productos)

#ejercicio 2 parte 2
@app.route('/productos/<int:id>', methods=['GET'])
def get_producto(id):
    for producto in productos:
        if producto['id'] == id:
            return jsonify(producto)

    return jsonify({"error": "Producto no encontrado"}), 404

#ejercicio 2 parte 3
@app.route('/productos', methods=['POST'])
def add_producto():
    nuevo_producto = request.get_json()  
    
    nuevo_id = max([p['id'] for p in productos]) + 1 if productos else 1
    nuevo_producto['id'] = nuevo_id

    productos.append(nuevo_producto)

    return jsonify({"mensaje": "Producto agregado correctamente"}), 201

#ejercicio 2 parte 4
@app.route('/productos/<int:id>', methods=['DELETE'])
def delete_producto(id):
    for i, producto in enumerate(productos):
        if producto['id'] == id:
            productos.pop(i)  
            return jsonify({"mensaje": "Producto eliminado correctamente"})
    
    return jsonify({"error": "Producto no encontrado"}), 404

if __name__ == "__main__":
    app.run(debug=True)