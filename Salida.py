
def mostrar_resultados(nuevos, unicos, resumen):
    print("\n*** CLIENTES NUEVOS NO REGISTRADOS ***")
    if nuevos:
        for cliente in nuevos:
            print("-", cliente)
    else:
        print("No hay clientes nuevos no registrados.")

    print("\n*** LISTA DE CLIENTES ÚNICOS ***")
    for cliente in unicos:
        print("-", cliente)

    print("\n*** RESUMEN DE CLIENTES FRECUENTES ***")
    if resumen:
        for cliente, mensaje in resumen.items():
            print(f"{cliente}: {mensaje}")
    else:
        print("No hay clientes con más de una compra.")
