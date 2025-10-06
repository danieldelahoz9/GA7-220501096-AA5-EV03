# Documentación de servicios - edinautos-api (DANIEL_DE_LA_HOZ)
Evidencia: GA7-220501096-AA5-EV02

## Autenticación
### POST /api/register
Body JSON:
{ "username": "string", "password": "string" }
Responses:
- 201: { "success": true, "message": "Usuario registrado correctamente" }
- 400: datos incompletos
- 409: usuario ya existe

### POST /api/login
Body JSON:
{ "username": "string", "password": "string" }
Responses:
- 200: { "success": true, "message": "Autenticación satisfactoria" }
- 400: datos incompletos
- 401: credenciales inválidas

## Gestión de vehículos (cars)
### POST /api/cars
Body JSON:
{ "make":"string", "model":"string", "year":2020, "price":12000.5 }
Responses:
- 201: { "success": true, "car": { ... } }
- 400: campos faltantes o tipos incorrectos

### GET /api/cars
Responses:
- 200: { "success": true, "cars": [...] }

### GET /api/cars/<id>
Responses:
- 200: { "success": true, "car": {...} }
- 404: carro no encontrado

### PUT /api/cars/<id>
Body JSON: sólo campos a actualizar
Responses:
- 200: { "success": true, "car": {...} }
- 400: datos inválidos
- 404: carro no encontrado

### DELETE /api/cars/<id>
Responses:
- 200: { "success": true, "message": "Car deleted" }
- 404: carro no encontrado

Notas:
- Almacenamiento en memoria (demo). Reiniciar la app borra datos.
- Para producción: usar DB (SQLite/MySQL), autenticación por token (JWT), validaciones y manejo de errores más robustos.
