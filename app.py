"""
edinautos-api
Author: DANIEL_DE_LA_HOZ
Evidencia: GA7-220501096-AA5-EV02
Descripción: API demo en Flask con autenticación (registro/login) y CRUD para "cars" (almacenamiento en memoria).
"""
from flask import Flask, request, jsonify, render_template, redirect, url_for, flash
from werkzeug.exceptions import BadRequest

app = Flask(__name__)
app.secret_key = "clave_secreta_demo"

# In-memory stores (demo only)
usuarios = {}   # username -> password
# cars: simple auto increment id -> car dict {id, make, model, year, price}
CARS = {}
NEXT_CAR_ID = 1

# ---------- Web pages (HTML forms) ----------
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        usuario = request.form.get('username','').strip()
        contrasena = request.form.get('password','').strip()
        if not usuario or not contrasena:
            flash('Ambos campos son requeridos', 'error')
            return redirect(url_for('register'))
        if usuario in usuarios:
            flash('El usuario ya está registrado.', 'error')
        else:
            usuarios[usuario] = contrasena
            flash('Registro exitoso. Ahora puede iniciar sesión.', 'success')
        return redirect(url_for('index'))
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        usuario = request.form.get('username','').strip()
        contrasena = request.form.get('password','').strip()
        if usuario in usuarios and usuarios[usuario] == contrasena:
            flash('Autenticación satisfactoria', 'success')
        else:
            flash('Error en autenticación', 'error')
        return redirect(url_for('index'))
    return render_template('login.html')

# ---------- API Endpoints (JSON) ----------
# Auth endpoints
@app.route('/api/register', methods=['POST'])
def api_register():
    try:
        data = request.get_json(force=True)
    except BadRequest:
        return jsonify(success=False, message='Request must be JSON'), 400
    username = (data.get('username') or '').strip()
    password = (data.get('password') or '').strip()
    if not username or not password:
        return jsonify(success=False, message='Both username and password are required'), 400
    if username in usuarios:
        return jsonify(success=False, message='Username already exists'), 409
    usuarios[username] = password
    return jsonify(success=True, message='Usuario registrado correctamente'), 201

@app.route('/api/login', methods=['POST'])
def api_login():
    try:
        data = request.get_json(force=True)
    except BadRequest:
        return jsonify(success=False, message='Request must be JSON'), 400
    username = (data.get('username') or '').strip()
    password = (data.get('password') or '').strip()
    if not username or not password:
        return jsonify(success=False, message='Both username and password are required'), 400
    if username in usuarios and usuarios[username] == password:
        return jsonify(success=True, message='Autenticación satisfactoria'), 200
    return jsonify(success=False, message='Error en autenticación'), 401

# ---------- Cars CRUD ----------
@app.route('/api/cars', methods=['POST'])
def create_car():
    global NEXT_CAR_ID
    try:
        data = request.get_json(force=True)
    except BadRequest:
        return jsonify(success=False, message='Request must be JSON'), 400
    make = (data.get('make') or '').strip()
    model = (data.get('model') or '').strip()
    year = data.get('year')
    price = data.get('price')
    if not make or not model or year is None or price is None:
        return jsonify(success=False, message='Missing car fields (make, model, year, price)'), 400
    try:
        year = int(year)
        price = float(price)
    except ValueError:
        return jsonify(success=False, message='Year must be int and price numeric'), 400
    car = {'id': NEXT_CAR_ID, 'make': make, 'model': model, 'year': year, 'price': price}
    CARS[NEXT_CAR_ID] = car
    NEXT_CAR_ID += 1
    return jsonify(success=True, car=car), 201

@app.route('/api/cars', methods=['GET'])
def list_cars():
    return jsonify(success=True, cars=list(CARS.values())), 200

@app.route('/api/cars/<int:car_id>', methods=['GET'])
def get_car(car_id):
    car = CARS.get(car_id)
    if not car:
        return jsonify(success=False, message='Car not found'), 404
    return jsonify(success=True, car=car), 200

@app.route('/api/cars/<int:car_id>', methods=['PUT'])
def update_car(car_id):
    car = CARS.get(car_id)
    if not car:
        return jsonify(success=False, message='Car not found'), 404
    try:
        data = request.get_json(force=True)
    except BadRequest:
        return jsonify(success=False, message='Request must be JSON'), 400
    for key in ('make','model','year','price'):
        if key in data:
            val = data[key]
            if key == 'year':
                try:
                    val = int(val)
                except ValueError:
                    return jsonify(success=False, message='Year must be int'), 400
            if key == 'price':
                try:
                    val = float(val)
                except ValueError:
                    return jsonify(success=False, message='Price must be numeric'), 400
            car[key] = val
    CARS[car_id] = car
    return jsonify(success=True, car=car), 200

@app.route('/api/cars/<int:car_id>', methods=['DELETE'])
def delete_car(car_id):
    if car_id not in CARS:
        return jsonify(success=False, message='Car not found'), 404
    del CARS[car_id]
    return jsonify(success=True, message='Car deleted'), 200

if __name__ == '__main__':
    app.run(debug=True)
