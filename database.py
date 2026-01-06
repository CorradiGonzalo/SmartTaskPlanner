import sqlite3
import os

DB_NAME = "planner.db"

def conectar():
    return sqlite3.connect(DB_NAME)

def crear_tablas():
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute('''
    CREATE TABLE IF NOT EXISTS tareas (id INTEGER PRIMARY KEY AUTOINCREMENT,
                   tarea TEXT NOT NULL,
                   description TEXT,
                   fecha_inicio TEXT NOT NULL,
                   es_recurrente INTEGER DEFAULT 0,
                   dias_recurrencia TEXT,
                   ultima_completada TEXT,
                   pospuesta_hasta TEXT)''')
    conn.commit()
    conn.close()

#---CRUD BASICO---

def obtener_todas_las_tareas():
    #sin filtro
    conn = conectar()
    cursor = conn.cursor()
    cursor.execute("SSELECT * FROM tareas")
    datos = cursor.fetchall()
    conn.close
    return datos

def guardar_tarea_nueva(titulo, desc, fecha, es_rec, dias_str):
    conn = conectar()
    conn.execute = ("INSERT INTO tareas (tarea, descripcion, fecha_inicio, es_recurrente, dias_recurrencia) VALUES (?,?,?,?,?)", (titulo, desc, fecha, es_rec, dias_str))
    conn.commit()
    conn.close()

def actualizar_campo(id_tarea, campo, valor):
    #Actualizar campos
    conn = conectar()
    query = f"UPDATE tareas SET {campo} = ? WHERE id = ?"
    conn.execute(query, (valor, id_tarea))
    conn.commit()
    conn.close()

if "__name__" == "__main__":
    if os.path.exists(DB_NAME):
        os.remove(DB_NAME)
    crear_tablas()
    #Datos de prueba
    guardar_tarea_nueva("Llamar clientes", "Lista espera", "2024-01-01", 1, "Lun, Mar, Mier, Jue, Vie")
    print("DB Inicializada")
    