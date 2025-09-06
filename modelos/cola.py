from .nodo import Nodo 
class Cola:
    def __init__(self):
        self.frente = None
        self.final = None
        self.tamano = 0

    def esta_vacia(self):
        return self.frente is None

    def encolar(self, paciente):
        nuevo_nodo = Nodo(paciente)
        if self.esta_vacia():
            self.frente = nuevo_nodo
        else:
            self.final.siguiente = nuevo_nodo
        self.final = nuevo_nodo
        self.tamano += 1

    def desencolar(self):
        if self.esta_vacia():
            return None
        paciente_atendido = self.frente.paciente
        self.frente = self.frente.siguiente
        if self.frente is None:  
            self.final = None
        self.tamano -= 1
        return paciente_atendido

    def ver_primero(self):
        if self.esta_vacia():
            return None
        return self.frente.paciente

    def obtener_todos(self):
        pacientes = []
        nodo_actual = self.frente
        while nodo_actual:
            pacientes.append(nodo_actual.paciente)
            nodo_actual = nodo_actual.siguiente
        return pacientes