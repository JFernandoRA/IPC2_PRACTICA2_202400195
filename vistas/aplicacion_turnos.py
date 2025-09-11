import tkinter as tk
from tkinter import messagebox, ttk
from PIL import ImageTk, Image
from modelos.cola import Cola
from controllers.gestor_turnos import GestorTurnos
from utils.visualizador import VisualizadorCola

class AplicacionTurnos:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistema de Turnos Médicos")
        self.root.geometry("1000x700")  
        self.cola_pacientes = Cola()
        self.crear_widgets()
        self.actualizar_grafico()

    def crear_widgets(self):
        tk.Label(self.root, text="Sistema de Turnos Médicos", font=("Arial", 18, "bold")).pack(pady=10)
        frame_izquierdo = tk.Frame(self.root)
        frame_izquierdo.pack(side="left", fill="y", padx=10, pady=10)

        frame_registro = tk.LabelFrame(frame_izquierdo, text="Registrar Nuevo Paciente", font=("Arial", 12))
        frame_registro.pack(fill="x", padx=5, pady=5)

        tk.Label(frame_registro, text="Nombre:", font=("Arial", 12)).grid(row=0, column=0, padx=5, pady=5, sticky="e")
        self.entry_nombre = tk.Entry(frame_registro, font=("Arial", 12), width=30)
        self.entry_nombre.grid(row=0, column=1, padx=5, pady=5)

        tk.Label(frame_registro, text="Edad:", font=("Arial", 12)).grid(row=1, column=0, padx=5, pady=5, sticky="e")
        self.entry_edad = tk.Entry(frame_registro, font=("Arial", 12), width=30)
        self.entry_edad.grid(row=1, column=1, padx=5, pady=5)

        tk.Label(frame_registro, text="Especialidad:", font=("Arial", 12)).grid(row=2, column=0, padx=5, pady=5, sticky="e")
        self.especialidades = ["Medicina General", "Pediatría", "Ginecología", "Dermatología"]
        self.combo_especialidad = ttk.Combobox(frame_registro, values=self.especialidades, state="readonly", font=("Arial", 12), width=28)
        self.combo_especialidad.set(self.especialidades[0])
        self.combo_especialidad.grid(row=2, column=1, padx=5, pady=5)

        tk.Button(frame_registro, text="Registrar Paciente", command=self.registrar_paciente, bg="lightblue", font=("Arial", 12)).grid(row=3, column=0, columnspan=2, pady=10)

        frame_acciones = tk.Frame(frame_izquierdo)
        frame_acciones.pack(pady=10)

        tk.Button(frame_acciones, text="Atender Siguiente", command=self.atender_paciente, bg="lightgreen", font=("Arial", 12)).pack(side="left", padx=5)
        tk.Button(frame_acciones, text="Actualizar Todo", command=self.actualizar_todo, bg="lightyellow", font=("Arial", 12)).pack(side="left", padx=5)

        tk.Label(frame_izquierdo, text="Cola de Pacientes en Espera:", font=("Arial", 14, "bold")).pack(pady=(20, 5))
        self.texto_cola = tk.Text(frame_izquierdo, height=12, width=55, font=("Courier", 10))
        self.texto_cola.pack(padx=5, pady=5)
        self.texto_cola.config(state=tk.DISABLED)
        self.label_tiempo_espera = tk.Label(frame_izquierdo, text="Tiempo total estimado en cola: 0 minutos", font=("Arial", 12), fg="blue")
        self.label_tiempo_espera.pack(pady=5)

        frame_derecho = tk.Frame(self.root)
        frame_derecho.pack(side="right", fill="both", expand=True, padx=10, pady=10)

        tk.Label(frame_derecho, text="Visualización Gráfica de la Cola (Graphviz)", font=("Arial", 14, "bold")).pack(pady=(0, 10))

        self.label_grafico = tk.Label(frame_derecho, text="Cargando gráfico...", bg="white", relief="sunken")
        self.label_grafico.pack(fill="both", expand=True, padx=10, pady=10)

    def registrar_paciente(self):
        nombre = self.entry_nombre.get().strip()
        edad = self.entry_edad.get().strip()
        especialidad = self.combo_especialidad.get()

        if not nombre or not edad:
            messagebox.showwarning("Advertencia", "Por favor, ingrese nombre y edad.")
            return

        try:
            edad = int(edad)
        except ValueError:
            messagebox.showwarning("Advertencia", "La edad debe ser un número.")
            return

        if especialidad not in GestorTurnos.TIEMPOS_ATENCION:
            messagebox.showwarning("Advertencia", "Especialidad no válida.")
            return

        paciente = {
            "nombre": nombre,
            "edad": edad,
            "especialidad": especialidad
        }

        self.cola_pacientes.encolar(paciente)
        messagebox.showinfo("Éxito", f"Paciente '{nombre}' registrado.\nSerá atendido en su turno.")
        tiempo_para_este = GestorTurnos.obtener_tiempo_paciente_especifico(self.cola_pacientes, self.cola_pacientes.tamano - 1)
        messagebox.showinfo("Tiempo Estimado", f"Tu tiempo estimado (incluyendo tu atención): {tiempo_para_este} minutos.")

        self.limpiar_campos()
        self.actualizar_todo()

    def atender_paciente(self):
        paciente = self.cola_pacientes.desencolar()
        if paciente:
            mensaje = f"Atendiendo a: {paciente['nombre']}\nEdad: {paciente['edad']}\nEspecialidad: {paciente['especialidad']}"
            messagebox.showinfo("Paciente Atendido", mensaje)
        else:
            messagebox.showinfo("Información", "No hay pacientes en espera.")
        self.actualizar_todo()

    def actualizar_todo(self):
        self.actualizar_vista_cola()
        self.actualizar_tiempo_espera()
        self.actualizar_grafico() 

    def actualizar_vista_cola(self):
        self.texto_cola.config(state=tk.NORMAL)
        self.texto_cola.delete(1.0, tk.END)
        pacientes = self.cola_pacientes.obtener_todos()
        if not pacientes:
            self.texto_cola.insert(tk.END, "La cola está vacía. No hay pacientes en espera.")
        else:
            self.texto_cola.insert(tk.END, f"{'POS':<4} {'NOMBRE':<20} {'EDAD':<5} {'ESPECIALIDAD':<20} {'TIEMPO ESPERA (min)':<20}\n")
            self.texto_cola.insert(tk.END, "-" * 80 + "\n")
            for i, paciente in enumerate(pacientes):
                tiempo_parcial = GestorTurnos.obtener_tiempo_paciente_especifico(self.cola_pacientes, i)
                self.texto_cola.insert(tk.END, f"{i+1:<4} {paciente['nombre']:<20} {paciente['edad']:<5} {paciente['especialidad']:<20} {tiempo_parcial:<20}\n")
        self.texto_cola.config(state=tk.DISABLED)

    def actualizar_tiempo_espera(self):
        tiempo_total = GestorTurnos.calcular_tiempo_espera(self.cola_pacientes)
        self.label_tiempo_espera.config(text=f"Tiempo total estimado en cola: {tiempo_total} minutos")

    def actualizar_grafico(self):
        try:
            imagen_pil = VisualizadorCola.obtener_imagen_grafico(self.cola_pacientes)
            max_width = 600
            max_height = 500
            imagen_pil.thumbnail((max_width, max_height), Image.LANCZOS)
            imagen_tk = ImageTk.PhotoImage(imagen_pil)

            # Actualizar el label con la nueva imagen
            self.label_grafico.config(image=imagen_tk, text="")
            self.label_grafico.image = imagen_tk  

        except Exception as e:
            self.label_grafico.config(text=f"Error al generar el gráfico: {str(e)}", image="", fg="red")

    def limpiar_campos(self):
        self.entry_nombre.delete(0, tk.END)
        self.entry_edad.delete(0, tk.END)
        self.combo_especialidad.set(self.especialidades[0])