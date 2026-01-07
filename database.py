import sqlite3

def get_db_connection():
    conn = sqlite3.connect('tareas.db')
    conn.row_factory = sqlite3.Row  # Esto permite acceder a las columnas por nombre
    return conn

def crear_tablas():
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Creamos la tabla si no existe
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS tareas (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            titulo TEXT NOT NULL,
            descripcion TEXT,
            tipo TEXT NOT NULL, -- 'unica' o 'recurrente'
            fecha TEXT, -- Para tareas de fecha única (YYYY-MM-DD)
            dias_recurrentes TEXT, -- Para recurrentes (ej: "Lun,Mie")
            completada INTEGER DEFAULT 0,
            fecha_completada TEXT -- Para saber cuándo se completó
        )
    ''')
    conn.commit()
    conn.close()

