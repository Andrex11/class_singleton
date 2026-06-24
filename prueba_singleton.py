import time
from app.database import init_db, create_item, list_items, get_db_connection
from app.singleton_bd import DatabaseSingleton

print("==================================================")
print("   SIMULADOR DE APLICACIÓN REAL (SINGLETON)   ")
print("==================================================")

# 1. Inicializamos la base de datos
print("\n[App] Inicializando la base de datos...")
init_db("app_data.sqlite3")

# 2. Simulamos acciones de usuarios en la app
print("\n[Usuario: Adela] Creando una nueva tarea de programación...")
id_adela = create_item("app_data.sqlite3", "Estudiar Patrones", "Repasar Singleton y Factory para el profe")
print(f"-> Tarea creada con ID: {id_adela}")

time.sleep(0.5)

print("\n[Usuario: Alejandro] Creando otra tarea...")
id_alejo = create_item("app_data.sqlite3", "Subir a GitHub", "Hacer git push del proyecto de la clase")
print(f"-> Tarea creada con ID: {id_alejo}")

# 3. Listamos los items guardados
print("\n[App] Cargando la lista de tareas en la consola...")
tareas = list_items("app_data.sqlite3")
for t in tareas:
    print(f"  [{t['id']}] {t['nombre']}: {t['descripcion']} ({t['created_at']})")

print("\n==================================================")
print("      VERIFICACIÓN DEL PATRÓN SINGLETON         ")
print("==================================================")

conn_vista_inicio = get_db_connection("app_data.sqlite3")
conn_vista_admin = get_db_connection("app_data.sqlite3")

son_la_misma = conn_vista_inicio is conn_vista_admin
print(f"¿La conexión de Inicio y la de Admin son la misma? {son_la_misma}")

if son_la_misma:
    print("\nExito total")
    print("La app guardo datos en tu SQLite real y uso el Singleton.")
else:
    print("\nHay un problema con las instancias.")
print("==================================================")