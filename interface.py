import tkinter as tk
from tkinter import ttk, messagebox
import logica 
import database
from datetime import datetime

class TaskApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Gestor de Tareas Inteligente")
        self.root.geometry("600x500")

        # --- ESTILOS ---
        style = ttk.Style()
        # CORRECCIÓN 1: theme_use con guion bajo
        style.theme_use('clam')

        # --- AREA SUPERIOR ---
        frame_header = tk.Frame(root, bg="#333", pady=10)
        frame_header.pack(fill="x")
        
        # CORRECCIÓN 2: Eliminado el 'bg' repetido
        lbl_titulo = tk.Label(frame_header, text=f"Tareas para hoy ({datetime.now().strftime('%Y-%m-%d')})", 
                              font=("Arial", 16, "bold"), 
                              bg="#333", 
                              fg="white")
        lbl_titulo.pack()

        # --- CENTRO ---
        columns = ("id", "titulo", "tipo", "desc")
        self.tree = ttk.Treeview(root, columns=columns, show="headings", height=10)

        self.tree.heading("id", text="ID")
        self.tree.heading("titulo", text="Tarea")
        self.tree.heading("tipo", text="Tipo")
        self.tree.heading("desc", text="Detalle")

        self.tree.column("id", width=30)
        self.tree.column("titulo", width=200)
        self.tree.column("tipo", width=80)
        self.tree.column("desc", width=250)

        self.tree.pack(pady=20, padx=20, fill="both", expand=True)

        # --- BOTONES ---
        frame_botones = tk.Frame(root, pady=10)
        frame_botones.pack(fill="x")

        btn_agregar = tk.Button(frame_botones, text="+ Nueva Tarea", bg="#4CAF50", fg="white",
                                font=("Arial", 10, "bold"), command=self.abrir_ventana_agregar)
        btn_agregar.pack(side="left", padx=20)

        btn_completar = tk.Button(frame_botones, text="✓ Marcar Completada", bg="#2196F3", fg="white",
                                  font=("Arial", 10, "bold"),
                                  command=self.completar_tarea_seleccionada)
        btn_completar.pack(side="left")

        btn_salir = tk.Button(frame_botones, text="Salir", command=root.quit)
        btn_salir.pack(side="right", padx=20)

        self.cargar_tareas()

    def cargar_tareas(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        
        # Ahora llamamos a la lógica corregida
        tareas = logica.obtener_tareas_para_hoy()
        for t in tareas:
            self.tree.insert("", "end", values=(t["id"], t["titulo"], t["tipo"], t["descripcion"]))

    def completar_tarea_seleccionada(self):
        selected_item = self.tree.selection()
        if not selected_item:
            messagebox.showwarning("Atención", "Selecciona una tarea primero")
            return
        
        item_data = self.tree.item(selected_item)
        task_id = item_data['values'][0]

        logica.completar_tarea(task_id)
        self.cargar_tareas()
        messagebox.showinfo("¡Hecho!", "Tarea completada.")

    def abrir_ventana_agregar(self):
        self.ventana_nueva = tk.Toplevel(self.root)
        self.ventana_nueva.title("Agregar Tarea")
        self.ventana_nueva.geometry("400x450")

        tabControl = ttk.Notebook(self.ventana_nueva)
        tab_unica = ttk.Frame(tabControl)
        tab_recurrente = ttk.Frame(tabControl)
        tabControl.add(tab_unica, text='Fecha Única')
        tabControl.add(tab_recurrente, text='Recurrente (Semanal)')
        tabControl.pack(expand=1, fill="both")

        # Formulario Única
        tk.Label(tab_unica, text="Título:").pack(pady=5)
        e_tit_u = tk.Entry(tab_unica, width=30)
        e_tit_u.pack()
        tk.Label(tab_unica, text="Fecha (YYYY-MM-DD):").pack(pady=5)
        e_fec_u = tk.Entry(tab_unica, width=30)
        e_fec_u.pack()
        e_fec_u.insert(0, datetime.now().strftime("%Y-%m-%d"))
        tk.Label(tab_unica, text="Descripción:").pack(pady=5)
        e_des_u = tk.Entry(tab_unica, width=30)
        e_des_u.pack()
        tk.Button(tab_unica, text="Guardar", bg="#4CAF50", fg="white",
                  command=lambda: self.guardar_unica(e_tit_u.get(), e_des_u.get(), e_fec_u.get())).pack(pady=20)

        # Formulario Recurrente
        tk.Label(tab_recurrente, text="Título:").pack(pady=5)
        e_tit_r = tk.Entry(tab_recurrente, width=30)
        e_tit_r.pack()
        tk.Label(tab_recurrente, text="Días:").pack(pady=5)
        dias_frame = tk.Frame(tab_recurrente)
        dias_frame.pack()
        dias = ["Lun", "Mar", "Mie", "Jue", "Vie", "Sab", "Dom"]
        self.vars_dias = []
        for dia in dias:
            var = tk.IntVar()
            tk.Checkbutton(dias_frame, text=dia, variable=var).pack(anchor="w")
            self.vars_dias.append((dia, var))
        tk.Label(tab_recurrente, text="Descripción:").pack(pady=5)
        e_des_r = tk.Entry(tab_recurrente, width=30)
        e_des_r.pack()
        tk.Button(tab_recurrente, text="Guardar", bg="#2196F3", fg="white",
                  command=lambda: self.guardar_recurrente(e_tit_r.get(), e_des_r.get())).pack(pady=10)

    def guardar_unica(self, t, d, f):
        if t and f:
            logica.crear_tarea_unica(t, d, f)
            self.ventana_nueva.destroy()
            self.cargar_tareas()

    def guardar_recurrente(self, t, d):
        sel = [dia for dia, var in self.vars_dias if var.get() == 1]
        if t and sel:
            logica.crear_tarea_semanal(t, d, ",".join(sel))
            self.ventana_nueva.destroy()
            self.cargar_tareas()

if __name__ == "__main__":
    database.crear_tablas()
    root = tk.Tk()
    app = TaskApp(root)
    root.mainloop()



