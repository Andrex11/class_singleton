from app.main import AppCRUD

if __name__ == "__main__":
    print("=" * 60)
    print("🗄️  INICIANDO SISTEMA CRUD CON SINGLETON")
    print("=" * 60)
    print("\n La conexión a la base de datos será ÚNICA")
    print("   gracias al patrón Singleton.\n")
    
    app = AppCRUD("app_data.sqlite3")
    app.ejecutar()