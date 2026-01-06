import sqlite3
import os

DB_NAME = "redue.db"

def conectar():
    return sqlite3.connect(DB_NAME)

def crear_tablas():
    conn = conectar()
    cursor = conn.cursor()
    sql = '''
            CREATE TABLE IF NOT EXISTS tareas (id INTEGER PRIMARY KEY AUTOINCREMENT,
            titulo TEXT NOT NULL,
            descripcion TEXT,
            tipo TEXT,
            fecha_objetivo TEXT,
            dias_recurrencia TEXT,
            ultima_completada TEXT,
            pospuesta_hasta TEXT)'''
    
    cursor.execute(sql)
    conn.commit()
    conn.close()

#---CRUD BASICO---

def guardar_tarea(titulo, desc, tipo, fecha=None, dias=None):
    conn = conectar()
    conn.execute("INSERT INTO tareas (titulo, descripcion, tipo, fecha_objetivo," \
    "dias_recurrencia) VALUES (?,?,?,?,?)", (titulo, desc, tipo, fecha, dias))
    conn.commit()
    conn.close()

def leer_todas_las_tareas():
    "Trae sin filtro"
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM tareas")
    datos = cursor.fetchall()
    conn.close()
    return datos

def marcar_completada(id_tarea, fecha_hoy):
    conn = conectar()
    conn.execute("UPDATE tareas SET ultima_completada = ? WHERE id = ?", (fecha_hoy, id_tarea))
    conn.commit()
    conn.close()

if __name__ == "__main__":
    if not os.path.exists(DB_NAME):
        crear_tablas()
        print("BASE DE DATOS CREADA")

