from conocimiento import heuristica

def obtener_heuristica(nodo):
    return heuristica.get(nodo, float('inf'))