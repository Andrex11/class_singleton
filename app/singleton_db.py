import sqlite3
import threading
from typing import Optional


class DatabaseSingleton:
    _instancia: Optional["DatabaseSingleton"] = None
    _lock = threading.Lock()  # Para seguridad en hilos múltiples
    _conexion: Optional[sqlite3.Connection] = None
    _db_path: Optional[str] = None

    def __new__(cls, db_path: str = "app_data.sqlite3") -> "DatabaseSingleton":
        # Controla la creación de la instancia única, si ya existe, reutiliza la misma instancia.

        # Doble verificación con lock para thread-safety
        if cls._instancia is None:
            with cls._lock:
                if cls._instancia is None:
                    cls._instancia = super().__new__(cls)
                    # Guardar la ruta de la base de datos
                    cls._instancia._db_path = db_path
                    # Crear la conexión real
                    cls._instancia._conexion = sqlite3.connect(
                        db_path, check_same_thread=False
                    )
                    cls._instancia._conexion.row_factory = sqlite3.Row
                    print(f"Conexión creada a: {db_path}")
                else:
                    print(
                        f"Reutilizando conexión existente a: {cls._instancia._db_path}"
                    )
        else:
            print(f"Reutilizando conexión existente a: {cls._instancia._db_path}")

        return cls._instancia

    def obtener_conexion(self) -> sqlite3.Connection:

        if self._conexion is None:
            raise Exception("La conexión no está inicializada")
        return self._conexion

    def cerrar_conexion(self) -> None:

        if self._conexion:
            self._conexion.close()
            self._conexion = None
            DatabaseSingleton._instancia = None
            print("Conexión cerrada correctamente")

    def __del__(self):

        # Destructor: asegura que la conexión se cierre al eliminar la instancia.

        if hasattr(self, "_conexion") and self._conexion:
            self._conexion.close()


# FUNCIONES DE CONVENIENCIA PARA USO EXTERNO


def obtener_db(db_path: str = "app_data.sqlite3") -> sqlite3.Connection:

    instancia = DatabaseSingleton(db_path)
    return instancia.obtener_conexion()


def cerrar_db() -> None:
    # Función de conveniencia para cerrar la conexión singleton.

    if DatabaseSingleton._instancia:
        DatabaseSingleton._instancia.cerrar_conexion()


def get_singleton_instance() -> Optional[DatabaseSingleton]:

    return DatabaseSingleton._instancia
