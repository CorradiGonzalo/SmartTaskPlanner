from datetime import datetime, timedelta
import database #Importamos la DB

def obtener_tareas_para_hoy():
    #Pide las tareas y aplica las reglas
    todas = database.obtener_todas_las_tareas()
    lista_filtrada = []

    ahora = datetime.now()
    fecha_hoy = ahora.strftime("%Y-%m-%d")
    dias_semana = ["Lun", "Mar", "Mier", "Jue", "Vie", "Sab", "Dom"]
    dia_actual = dias_semana[ahora.weekday()]

    for t in todas:
        id_t, titulo, desc, f_inicio, es_rec, dias_rec, ult_comp, pospuesta_hasta = t
        mostrar = False

        #POSPONER
        if pospuesta_hasta():
            dt_pospuesta = datetime.strptime(pospuesta_hasta, "%Y-%m-%d %H:%M:%S")
            if dt_pospuesta > ahora:
                continue

        #logica de fechas
        
        if es_rec == 0: #Recordatorio unico
            if f_inicio == fecha_hoy and ult_comp != fecha_hoy:
                mostrar = True
        elif es_rec == 1: #Recurrente
            if fecha_hoy >= f_inicio:
                if dia_actual in dias_rec:
                    if ult_comp != fecha_hoy:
                        mostrar = True
        if mostrar:
            lista_filtrada.append(t)
    return lista_filtrada

def posponer_tarea(id_tarea, minutos=15):
    #calculo de nueva hora de recordatorio
    futuro = datetime.now() + timedelta(minutes=minutos)
    futuro_str = futuro.strftime("%Y-%m-%d %H:%M:%S")
    database.actualizar_campo(id_tarea, "pospuesta_gasta", futuro_str)

def completar_tarea_hoy(id_tarea):
    #Tarea hecha por hoy
    hoy = datetime.now().strftime("%Y*%m-%d")
    database.actualizar_campo(id_tarea, "ultima_completada", hoy)