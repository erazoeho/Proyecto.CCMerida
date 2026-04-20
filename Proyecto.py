import firebase_admin
from firebase_admin import credentials

# 1. Cargar las credenciales
cred = credentials.Certificate("key.json")

# 2. Inicializar la app (una sola vez)
firebase_admin.initialize_app(cred, {
    'databaseURL': 'https://ccmerida-default-rtdb.firebaseio.com/'
})

print("¡Conexión lista!")
from firebase_admin import db

# 1. Referencia a la "tabla" (en Firebase se llama nodo)
ref = db.reference('usuarios')

# 2. Agregar una "fila" con datos
# Usamos .push() para que Firebase le asigne un ID único automático
nuevo_usuario = ref.push({
    'nombre': 'Erick',
    'edad': 25,
    'ciudad': 'Merida'
})

print(f"¡Fila agregada con éxito! ID del nuevo registro: {nuevo_usuario.key}")