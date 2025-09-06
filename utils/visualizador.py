from graphviz import Digraph

class VisualizadorCola:
    @staticmethod
    def generar_grafico(cola_pacientes, nombre_archivo="cola_turnos"):
        dot = Digraph(comment='Cola de Pacientes', format='png')
        dot.attr(rankdir='LR') 

        pacientes = cola_pacientes.obtener_todos()
        if not pacientes:
            dot.node('empty', 'Cola Vacía', shape='ellipse', style='filled', fillcolor='lightgrey')
        else:
            nodos = []
            for i, paciente in enumerate(pacientes):
                node_id = f"p{i}"
                label = f"{paciente['nombre']}\n{paciente['edad']} años\n{paciente['especialidad']}"
                dot.node(node_id, label, shape='box', style='filled', fillcolor='lightblue')
                nodos.append(node_id)

            for i in range(len(nodos) - 1):
                dot.edge(nodos[i], nodos[i + 1], label='siguiente')

            if nodos:
                dot.node(nodos[0], color='green', style='filled', fillcolor='lightgreen')

        dot.render(f'./{nombre_archivo}', cleanup=True)
        print(f"Gráfico de la cola generado como '{nombre_archivo}.png'")