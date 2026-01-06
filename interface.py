import tkinter as tk
from tkinter import ttk, messagebox
import logica

class TaskApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Gestor de Tareas Inteligente")
        self.root.geometry("600x450")

        #ESTILOS
        style = ttk.Style()
        style.theme.use('clam')

        #AREA SUPERIOR
        frame_header = tk.Frame(root, bg="#333", pady=10)
        frame_header.pack(fill="x")
        lbl_titulo = tk-Label(frame_header, text="Mis Tareas para hoy", font=("Arial", 16, "bold"), bg="#333", fg="white")
        