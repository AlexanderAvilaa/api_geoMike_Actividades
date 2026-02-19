import requests
from requests.auth import HTTPBasicAuth

BASE_URL = "http://127.0.0.1:8000/api-mike/empleados/"

# ⚠️ CAMBIA ESTO POR TU USUARIO REAL
USERNAME = "ale"
PASSWORD = "Alex+2712"

auth = HTTPBasicAuth(USERNAME, PASSWORD)

# 1️⃣ GET
print("----- GET -----")
response = requests.get(BASE_URL)
print("Status Code:", response.status_code)
print("JSON:", response.json())

# 2️⃣ POST
print("\n----- POST -----")
nuevo_empleado = {
    "nombre_completo": "Empleado Actividad",
    "puesto": "Tester"
}

response = requests.post(BASE_URL, json=nuevo_empleado, auth=auth)
print("Status Code:", response.status_code)
print("JSON:", response.json())

empleado_id = response.json().get("id")

# 3️⃣ PATCH
print("\n----- PATCH -----")
actualizacion = {
    "puesto": "Tester Senior"
}

response = requests.patch(f"{BASE_URL}{empleado_id}/", json=actualizacion, auth=auth)
print("Status Code:", response.status_code)
print("JSON:", response.json())

# 4️⃣ DELETE
print("\n----- DELETE -----")
response = requests.delete(f"{BASE_URL}{empleado_id}/", auth=auth)
print("Status Code:", response.status_code)

if response.status_code in [200, 204]:
    print("Registro eliminado correctamente")
else:
    print("Error al eliminar")
