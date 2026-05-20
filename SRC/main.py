from rutas import buscar_mejor_ruta

def mostrar_estaciones():

    estaciones = [
        "Portal Norte",
        "Calle 100",
        "Suba",
        "Portal Américas",
        "Museo Nacional",
        "Portal Sur"
    ]

    print("\nESTACIONES DISPONIBLES:\n")

    for estacion in estaciones:
        print("-", estacion)

def main():

    print("===================================")
    print(" SMARTROUTE EXPERT SYSTEM ")
    print("===================================")

    mostrar_estaciones()

    origen = input("\nIngrese estación origen: ")
    destino = input("Ingrese estación destino: ")

    ruta, costo = buscar_mejor_ruta(origen, destino)

    if ruta:

        print("\nMEJOR RUTA:\n")
        print(" -> ".join(ruta))

        print(f"\nTiempo estimado total: {costo} minutos")

    else:
        print("\nNo se encontró una ruta.")

if __name__ == "__main__":
    main()