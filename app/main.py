import os
import time

from .database import (
    cerrar_db,
    create_item,
    delete_item,
    get_item,
    init_db,
    list_items,
    update_item,
)


class AppCRUD:
    def __init__(self, db_path: str = "app_data.sqlite3"):
        self.db_path = db_path
        self.init_app()

    def init_app(self):
        """Inicializa la aplicación y la base de datos"""
        self.limpiar_pantalla()
        print("=" * 60)
        print(" INICIALIZANDO APLICACIÓN")
        print("=" * 60)
        print("\nCreando tablas...")
        init_db(self.db_path)
        print("\nAplicación lista para usar!")
        time.sleep(1)

    def limpiar_pantalla(self):
        """Limpia la consola"""
        os.system("cls" if os.name == "nt" else "clear")

    def mostrar_encabezado(self, titulo):
        """Muestra un encabezado con formato"""
        print("\n" + "=" * 60)
        print(f"  {titulo}")
        print("=" * 60)

    def mostrar_menu_principal(self):
        """Muestra el menú principal"""
        self.limpiar_pantalla()
        self.mostrar_encabezado("SISTEMA CRUD - PATRÓN SINGLETON")
        print("\nOPCIONES:")
        print("   1.  Crear nuevo item")
        print("   2.  Listar todos los items")
        print("   3.  Ver un item por ID")
        print("   4.  Actualizar un item")
        print("   5.  Eliminar un item")
        print("   6.  Salir")
        print("\n" + "=" * 60)

    def crear_item(self):
        """Crea un nuevo item"""
        self.limpiar_pantalla()
        self.mostrar_encabezado("CREAR NUEVO ITEM")

        nombre = input("\nNombre del item: ").strip()
        if not nombre:
            print("El nombre no puede estar vacío")
            input("\nPresiona Enter para continuar...")
            return

        descripcion = input("Descripción: ").strip()

        try:
            print("\nGuardando en la base de datos...")
            time.sleep(1)

            new_id = create_item(self.db_path, nombre, descripcion)

            print("\n" + "=" * 60)
            print("¡ITEM CREADO EXITOSAMENTE!")
            print("=" * 60)
            print(f"\nID: {new_id}")
            print(f"Nombre: {nombre}")
            print(f"Descripción: {descripcion}")
            print(f"\nVerifica que la conexión es única (Singleton)")

        except Exception as e:
            print(f"\n❌ Error al crear el item: {str(e)}")

        input("\n\nPresiona Enter para continuar...")

    def listar_items(self):
        """Lista todos los items"""
        self.limpiar_pantalla()
        self.mostrar_encabezado("LISTA DE ITEMS")

        try:
            items = list_items(self.db_path)

            if not items:
                print("\nNo hay items registrados aún.")
            else:
                print(f"\nTotal de items: {len(items)}")
                print("-" * 60)
                for item in items:
                    print(f"\nID: {item['id']}")
                    print(f"   Nombre: {item['nombre']}")
                    print(f"   Descripción: {item['descripcion']}")
                    print(f"   Creado: {item['created_at']}")
                    print("-" * 60)

            # Mostrar información del Singleton
            from .singleton_db import get_singleton_instance

            instancia = get_singleton_instance()
            if instancia:
                print(f"\nConexión Singleton: {instancia}")
                print(f"   Base de datos: {instancia._db_path}")

        except Exception as e:
            print(f"\nError al listar items: {str(e)}")

        input("\nPresiona Enter para continuar...")

    def ver_item(self):
        """Ver un item por ID"""
        self.limpiar_pantalla()
        self.mostrar_encabezado("VER ITEM POR ID")

        try:
            item_id = int(input("\nIngresa el ID del item: "))
        except ValueError:
            print("❌ ID inválido. Debe ser un número.")
            input("\nPresiona Enter para continuar...")
            return

        try:
            item = get_item(self.db_path, item_id)

            if item:
                print("\n" + "=" * 60)
                print("DETALLES DEL ITEM")
                print("=" * 60)
                print(f"\nID: {item['id']}")
                print(f"Nombre: {item['nombre']}")
                print(f"Descripción: {item['descripcion']}")
                print(f"Creado: {item['created_at']}")
            else:
                print(f"\nItem con ID {item_id} no encontrado.")

        except Exception as e:
            print(f"\nError al obtener el item: {str(e)}")

        input("\nPresiona Enter para continuar...")

    def actualizar_item(self):
        """Actualiza un item existente"""
        self.limpiar_pantalla()
        self.mostrar_encabezado("ACTUALIZAR ITEM")

        try:
            item_id = int(input("\nIngresa el ID del item a actualizar: "))
        except ValueError:
            print("ID inválido. Debe ser un número.")
            input("\nPresiona Enter para continuar...")
            return

        # Verificar si existe
        item = get_item(self.db_path, item_id)
        if not item:
            print(f"\nItem con ID {item_id} no encontrado.")
            input("\nPresiona Enter para continuar...")
            return

        print(f"\nDatos actuales:")
        print(f"   Nombre: {item['nombre']}")
        print(f"   Descripción: {item['descripcion']}")
        print("\nIngresa los nuevos datos:")

        nombre = input("   Nuevo nombre: ").strip()
        descripcion = input("   Nueva descripción: ").strip()

        if not nombre:
            print("El nombre no puede estar vacío")
            input("\nPresiona Enter para continuar...")
            return

        try:
            print("\nActualizando en la base de datos...")
            time.sleep(1)

            updated = update_item(self.db_path, item_id, nombre, descripcion)

            if updated:
                print("\n" + "=" * 60)
                print("¡ITEM ACTUALIZADO EXITOSAMENTE!")
                print("=" * 60)
                print(f"\nID: {item_id}")
                print(f"Nuevo nombre: {nombre}")
                print(f"Nueva descripción: {descripcion}")
            else:
                print("\n❌ No se pudo actualizar el item.")

        except Exception as e:
            print(f"\n❌ Error al actualizar el item: {str(e)}")

        input("\n\nPresiona Enter para continuar...")

    def eliminar_item(self):
        """Elimina un item"""
        self.limpiar_pantalla()
        self.mostrar_encabezado("ELIMINAR ITEM")

        try:
            item_id = int(input("\nIngresa el ID del item a eliminar: "))
        except ValueError:
            print("ID inválido. Debe ser un número.")
            input("\nPresiona Enter para continuar...")
            return

        # Verificar si existe
        item = get_item(self.db_path, item_id)
        if not item:
            print(f"\n Item con ID {item_id} no encontrado.")
            input("\nPresiona Enter para continuar...")
            return

        print(f"\n¿Estás seguro de eliminar el item?")
        print(f"    Nombre: {item['nombre']}")
        print(f"    Descripción: {item['descripcion']}")

        confirmacion = input("\n   ¿Confirmar eliminación? (s/n): ").lower()
        if confirmacion != "s":
            print("\nOperación cancelada.")
            input("\nPresiona Enter para continuar...")
            return

        try:
            print("\nEliminando de la base de datos...")
            time.sleep(1)

            deleted = delete_item(self.db_path, item_id)

            if deleted:
                print("\n" + "=" * 60)
                print("¡ITEM ELIMINADO EXITOSAMENTE!")
                print("=" * 60)
                print(f"\n  Item ID {item_id} eliminado.")
            else:
                print("\nNo se pudo eliminar el item.")

        except Exception as e:
            print(f"\n❌ Error al eliminar el item: {str(e)}")

        input("\n\nPresiona Enter para continuar...")

    def mostrar_info_conexion(self):
        """Muestra información sobre la conexión singleton"""
        from .singleton_db import get_singleton_instance

        instancia = get_singleton_instance()
        if instancia:
            print("\n" + "=" * 60)
            print("INFORMACIÓN DE CONEXIÓN (SINGLETON)")
            print("=" * 60)
            print(f"\nInstancia: {instancia}")
            print(f"Base de datos: {instancia._db_path}")
            print(f"Conexión activa: {instancia.obtener_conexion()}")
            print("\nVerificación: Solo existe UNA conexión en toda la app")
        else:
            print("\n❌ No hay conexión activa")

    def ejecutar(self):
        """Bucle principal de la aplicación"""
        while True:
            self.mostrar_menu_principal()

            opcion = input("\nSelecciona una opción: ").strip()

            if opcion == "1":
                self.crear_item()
            elif opcion == "2":
                self.listar_items()
            elif opcion == "3":
                self.ver_item()
            elif opcion == "4":
                self.actualizar_item()
            elif opcion == "5":
                self.eliminar_item()
            elif opcion == "6":
                print("\n¡Gracias por usar el sistema!")
                print("Cerrando conexión...")
                cerrar_db()
                break
            else:
                print("\n❌ Opción no válida. Por favor, selecciona 1-6.")
                input("\nPresiona Enter para continuar...")


from app.main import AppCRUD

if __name__ == "__main__":
    app = AppCRUD("app_data.sqlite3")
    app.ejecutar()
