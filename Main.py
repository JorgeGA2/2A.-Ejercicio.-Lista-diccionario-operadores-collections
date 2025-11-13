from Datos import cargar_datos
from Procesamiento import obtener_clientes_nuevos, eliminar_duplicados_orden, contar_compras
from Resumen import crear_resumen
from Salida import mostrar_resultados

def main():
    compras, registrados = cargar_datos()

    nuevos = obtener_clientes_nuevos(compras, registrados)
    unicos = eliminar_duplicados_orden(compras)
    frecuencia = contar_compras(compras)

    resumen = crear_resumen(frecuencia)

    mostrar_resultados(nuevos, unicos, resumen)

if __name__ == "__main__":
    main()
