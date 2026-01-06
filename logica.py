from datetime import datetime
import database

DIAS_SEMANA = {0: "Lun", 1: "Mar", 2: "Mie", 3: "Jue", 4: "Vie", 5: "Sab", 6: "Dom"}

def obtener_tareas_para_hoy():
    #analiza las tareas y filtra las que son para hoy
    todas = database.leer_todas_las_tareas()
    tareas_hoy = []

    ahora = datetime.now()
    fecha_hoy = ahora.strftime("%Y-%m-%d")
    dia_nombre_hoy = DIAS_SEMANA[ahora.weekday()]

    for tarea in todas:
        (id_t, titulo, desc, tipo, f_obj, dias_rec, ult_comp, pospuesta) = tarea
        #snooze
        if pospuesta:
            dt_pospuesta = datetime.strptime(pospuesta, "%Y-%m-%d %H:%M:%S")

            if dt_pospuesta > ahora:
                continue #salta la tarea

        if ult_comp == fecha_hoy:
            continue #Hoy ya se hizo, no mostrar

        if tipo == 'unica':
            if f_obj == fecha_hoy:
                mostrar = True
        elif tipo =='recurrente':
            #controlamos los dias permitidos
            if dias_rec and dia_nombre_hoy in dias_rec:
                mostrar = True
        
        if mostrar:
            tareas_hoy.append({
                "id": id_t,
                "titulo": titulo,
                "descripcion": desc,
                "tipo": tipo
            })

    return tareas_hoy

def crear_tarea_unica(titulo, desc, fecha_str):
    """YYYY-MM-DD"""
    database.guardar_tarea(titulo, desc, 'unica', fecha=fecha_str)

def crear_tarea_semanal(titulo, desc, lista_dias):
    """Lun, Mar, etc"""
    database.guardar_tarea(titulo, desc, 'recurrente', dias=lista_dias)

def completar_tarea(id_tarea):
    hoy = datetime.now().strftime("%Y-%m-%d")
    database.marcar_completada(id_tarea, hoy)

#PRUEBA DE LOGICA

if __name__ == "__main__":
    #DATOS DE PRUEBA
    database.crear_tablas()

    #NO RECURRENTE, POR FECHA
    hoy_str = datetime.now().strftime("%Y-%m-%d")
    crear_tarea_unica("Cumpleaños Facundo", "Comprar Regalo", hoy_str)

    #RECURRENTE
    crear_tarea_semanal("Llamar Clientes", "Ventas", "Lun, Mie, Vie, Mar")

    print("---Tareas que deberian aparecer hoy---")
    lista = obtener_tareas_para_hoy()
    for t in lista:
        print(f"[{t[tipo].upper()}] {t['titulo']} - {t['descripcion']}")