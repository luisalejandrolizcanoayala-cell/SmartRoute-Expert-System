from conocimiento import reglas
from heuristica import obtener_heuristica
import heapq

def buscar_mejor_ruta(inicio, objetivo):

    cola = []

    heapq.heappush(
        cola,
        (0, inicio, [inicio], 0)
    )

    visitados = set()

    while cola:

        prioridad, actual, ruta, costo_actual = heapq.heappop(cola)

        if actual == objetivo:
            return ruta, costo_actual

        if actual in visitados:
            continue

        visitados.add(actual)

        conexiones = reglas[actual]["conexiones"]

        for vecino in conexiones:

            costo = reglas[actual]["costos"][vecino]

            nuevo_costo = costo_actual + costo

            prioridad_total = nuevo_costo + obtener_heuristica(vecino)

            heapq.heappush(
                cola,
                (
                    prioridad_total,
                    vecino,
                    ruta + [vecino],
                    nuevo_costo
                )
            )

    return None, None