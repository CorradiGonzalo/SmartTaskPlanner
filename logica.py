import database
from datetime import datetime

# Diccionario para traducir días de inglés (Python) a español (Tu App)
DIAS_TRADUCCION = {
    "Mon": "Lun", "Tue": "Mar", "Wed": "Mie", "Thu": "Jue",
    "Fri": "Vie", "Sat": "Sab", "Sun": "Dom"
}

def obtener_tareas_para_hoy():
    conn = database.get_db_connection()
    # Obtenemos todas las tareas que NO están completadas hoy
    # (Para simplificar, traemos todas las pendientes y filtramos en Python)
    tareas_db = conn.execute("SELECT * FROM tareas WHERE completada = 0").fetchall()
    conn.close()

    hoy_fecha = datetime.now().strftime("%Y-%m-%d") # Ej: 2026-01-07
    hoy_dia_ingles = datetime.now().strftime("%a")  # Ej: Mon
    hoy_dia_espanol = DIAS_TRADUCCION.get(hoy_dia_ingles) # Ej: Lun

    tareas_para_mostrar = []

    for tarea in tareas_db:
        # TAREA ÚNICA: Coincide la fecha exacta
        if tarea["tipo"] == "unica":
            if tarea["fecha"] == hoy_fecha:
                tareas_para_mostrar.append(dict(tarea))
        
        # TAREA RECURRENTE: Coincide el día de la semana
        elif tarea["tipo"] == "recurrente":
            if tarea["dias_recurrentes"] and hoy_dia_espanol in tarea["dias_recurrentes"]:
                tareas_para_mostrar.append(dict(tarea))

    return tareas_para_mostrar

def crear_tarea_unica(titulo, desc, fecha):
    conn = database.get_db_connection()
    conn.execute("INSERT INTO tareas (titulo, descripcion, tipo, fecha) VALUES (?, ?, ?, ?)",
                 (titulo, desc, "unica", fecha))
    conn.commit()
    conn.close()

def crear_tarea_semanal(titulo, desc, dias_str):
    conn = database.get_db_connection()
    conn.execute("INSERT INTO tareas (titulo, descripcion, tipo, dias_recurrentes) VALUES (?, ?, ?, ?)",
                 (titulo, desc, "recurrente", dias_str))
    conn.commit()
    conn.close()

def completar_tarea(id_tarea):
    conn = database.get_db_connection()
    hoy = datetime.now().strftime("%Y-%m-%d")
    # Marcamos como completada
    conn.execute("UPDATE tareas SET completada = 1, fecha_completada = ? WHERE id = ?", (hoy, id_tarea))
    conn.commit()
    conn.close()