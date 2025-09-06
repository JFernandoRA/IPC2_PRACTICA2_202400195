import tkinter as tk
from vistas.aplicacion_turnos import AplicacionTurnos

if __name__ == "__main__":
    root = tk.Tk()
    app = AplicacionTurnos(root)
    root.mainloop()