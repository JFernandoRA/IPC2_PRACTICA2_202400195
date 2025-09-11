from graphviz import Digraph
from PIL import Image
import io

class VisualizadorCola:

    @staticmethod
    def obtener_imagen_grafico(cola_pacientes):
    
        dot = Digraph(comment='Cola de Pacientes')
        dot.attr(rankdir='LR') 
        dot.attr('node', shape='box', style='filled', fontname='Arial')
        dot.attr('edge', fontname='Arial')

        pacientes = cola_pacientes.obtener_todos()
        if not pacientes:
            dot.node('empty', 'Cola Vacía', shape='ellipse', fillcolor='lightgrey', fontname='Arial')
        else:
            nodos = []
            for i, paciente in enumerate(pacientes):
                node_id = f"p{i}"
                label = f"{paciente['nombre']}\n{paciente['edad']} años\n{paciente['especialidad']}"
                color = 'lightgreen' if i == 0 else 'lightblue'  
                dot.node(node_id, label, fillcolor=color)
                nodos.append(node_id)

            for i in range(len(nodos) - 1):
                dot.edge(nodos[i], nodos[i + 1], label='→', fontsize='10')

        png_data = dot.pipe(format='png')

        image = Image.open(io.BytesIO(png_data))
        return image