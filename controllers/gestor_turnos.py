class GestorTurnos:

    TIEMPOS_ATENCION = {
        "Medicina General": 10,
        "Pediatría": 15,
        "Ginecología": 20,
        "Dermatología": 25
    }

    @staticmethod
    def calcular_tiempo_espera(cola_pacientes, especialidad_nuevo_paciente=None):

        tiempo_total = 0
        pacientes = cola_pacientes.obtener_todos()

        for paciente in pacientes:
            tiempo_total += GestorTurnos.TIEMPOS_ATENCION.get(paciente['especialidad'], 0)

        if especialidad_nuevo_paciente:
            tiempo_total += GestorTurnos.TIEMPOS_ATENCION.get(especialidad_nuevo_paciente, 0)

        return tiempo_total

    @staticmethod
    def obtener_tiempo_paciente_especifico(cola_pacientes, indice_paciente):
        tiempo_acumulado = 0
        pacientes = cola_pacientes.obtener_todos()

        if indice_paciente < 0 or indice_paciente >= len(pacientes):
            return 0

        for i in range(indice_paciente + 1):  
            tiempo_acumulado += GestorTurnos.TIEMPOS_ATENCION.get(pacientes[i]['especialidad'], 0)

        return tiempo_acumulado