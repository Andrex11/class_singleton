import sqlite3

from .singleton_db import cerrar_db, obtener_db


def get_db_connection(db_path: str = "app_data.sqlite3"):
    return obtener_db(db_path)


def init_db(db_path: str = "app_data.sqlite3") -> None:
    
   # Inicializa la base de datos creando las tablas necesarias    
    conn = get_db_connection(db_path)
    conn.executescript(
        """
        CREATE TABLE IF NOT EXISTS items (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT NOT NULL,
            descripcion TEXT,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        );

        CREATE TABLE IF NOT EXISTS crud_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            operacion TEXT NOT NULL,
            item_id INTEGER,
            detalle TEXT,
            created_at TEXT DEFAULT CURRENT_TIMESTAMP
        );
        """
    )
    conn.commit()
    print("Tablas creadas/verificadas correctamente")


def log_crud(db_path: str, operacion: str, item_id: int, detalle: str) -> None:
    """
    Registra una operación CRUD en el log.
    Usa la conexión singleton.
    """
    conn = get_db_connection(db_path)
    conn.execute(
        "INSERT INTO crud_logs (operacion, item_id, detalle) VALUES (?, ?, ?)",
        (operacion, item_id, detalle),
    )
    conn.commit()


def list_items(db_path: str = "app_data.sqlite3") -> list:
    """
    Lista todos los items.
    Usa la conexión singleton.
    """
    conn = get_db_connection(db_path)
    rows = conn.execute(
        "SELECT id, nombre, descripcion, created_at FROM items ORDER BY id DESC"
    ).fetchall()
    return [dict(row) for row in rows]


def get_item(db_path: str, item_id: int) -> dict | None:
    """
    Obtiene un item por su ID.
    Usa la conexión singleton.
    """
    conn = get_db_connection(db_path)
    row = conn.execute(
        "SELECT id, nombre, descripcion, created_at FROM items WHERE id = ?",
        (item_id,),
    ).fetchone()
    if row is None:
        return None
    return dict(row)


def create_item(db_path: str, nombre: str, descripcion: str) -> int:
    """
    Crea un nuevo item.
    Usa la conexión singleton.
    """
    conn = get_db_connection(db_path)
    cursor = conn.execute(
        "INSERT INTO items (nombre, descripcion) VALUES (?, ?)",
        (nombre, descripcion),
    )
    conn.commit()
    new_id = cursor.lastrowid
    log_crud(db_path, "CREATE", new_id, "Se creó un item")
    return new_id


def update_item(db_path: str, item_id: int, nombre: str, descripcion: str) -> bool:
    """
    Actualiza un item existente.
    Usa la conexión singleton.
    """
    conn = get_db_connection(db_path)
    cursor = conn.execute(
        "UPDATE items SET nombre = ?, descripcion = ? WHERE id = ?",
        (nombre, descripcion, item_id),
    )
    conn.commit()
    updated = cursor.rowcount > 0
    if updated:
        log_crud(db_path, "UPDATE", item_id, "Se actualizó un item")
    return updated


def delete_item(db_path: str, item_id: int) -> bool:
    """
    Elimina un item.
    Usa la conexión singleton.
    """
    conn = get_db_connection(db_path)
    cursor = conn.execute("DELETE FROM items WHERE id = ?", (item_id,))
    conn.commit()
    deleted = cursor.rowcount > 0
    if deleted:
        log_crud(db_path, "DELETE", item_id, "Se eliminó un item")
    return deleted


def cerrar_db() -> None:
    """
    Cierra la conexión singleton.
    Debe llamarse al finalizar la aplicación.
    """
    from .singleton_db import cerrar_db as cerrar_singleton

    cerrar_singleton()
    print("Base de datos cerrada correctamente")
