
def crear_resumen(frecuencia):
    resumen = {
        cliente: f"Ha comprado {veces} veces"
        for cliente, veces in frecuencia.items() if veces > 1
    }
    return resumen
