from collections import Counter, OrderedDict

def obtener_clientes_nuevos(compras, registrados):
    nuevos = list(set(compras) - set(registrados))
    return nuevos


def eliminar_duplicados_orden(compras):
    unicos = list(OrderedDict.fromkeys(compras))
    return unicos


def contar_compras(compras):
    return Counter(compras)
