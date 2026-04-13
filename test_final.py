import psycopg2

# Prueba con la contraseña que debería ser
try:
    conn = psycopg2.connect(
        host="localhost",
        port="5432",
        user="postgres",
        password="FoodStore_proyect1",  # La contraseña que queremos
        database="postgres"  # Conectamos a la BD por defecto
    )
    print("✅ ¡Conexión exitosa con 'FoodStore_proyect1'!")
    conn.close()
except Exception as e:
    print(f"❌ Falló con 'FoodStore_proyect1': {e}")
    
    # Si falla, intenta con otras comunes
    for pwd in ["postgres", "admin", ""]:
        try:
            conn = psycopg2.connect(
                host="localhost",
                port="5432",
                user="postgres",
                password=pwd,
                database="postgres"
            )
            print(f"✅ ¡Conexión exitosa con contraseña: '{pwd if pwd else '(vacía)'}'!")
            print(f"⚠️ Debes actualizar tu .env con esta contraseña")
            conn.close()
            break
        except:
            pass