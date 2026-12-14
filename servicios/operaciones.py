"""
servicios/operaciones.py
------------------------
Capa de servicios: lo que se puede HACER con los datos de OptiMat.

Cada funcion recibe valores ya elegidos (indices, cantidades) y cambia el
estado o calcula resultados. No pregunta nada por teclado ni imprime:
eso lo hace el menu (capa de presentacion). Las formulas estan en
dominio/calculos.py.
"""

from datos.almacenamiento import datos_de_ejemplo
from dominio.calculos import (
    calcular_reposicion,
    calcular_costos,
    verificar_despacho,
    proyectar_demanda,
    detectar_riesgo_quiebre,
    resumir_ventas,
    calcular_cumplimiento,
    clasificar_alertas,
    calcular_pedido_sugerido,
)


def calcular_todo(estado):
    """Aplica todas las funciones matematicas y devuelve los resultados."""
    reposicion = calcular_reposicion(estado["pedidos"], estado["entregado"])
    costos, costo_total = calcular_costos(reposicion, estado["tarifas"])
    total_pendiente, faltantes = verificar_despacho(estado["stock"], reposicion)
    ventas_por_mes, ventas_por_cliente = resumir_ventas(estado["ventas"])
    demandas = proyectar_demanda(ventas_por_mes)
    riesgos = detectar_riesgo_quiebre(estado["stock"], demandas)
    cumplimientos = calcular_cumplimiento(estado["stock"], total_pendiente)
    niveles = clasificar_alertas(cumplimientos, estado["umbral_verde"], estado["umbral_amarillo"])
    sugeridos = calcular_pedido_sugerido(estado["stock"], total_pendiente, demandas)
    return {
        "reposicion": reposicion, "costos": costos, "costo_total": costo_total,
        "total_pendiente": total_pendiente, "faltantes": faltantes,
        "ventas_por_cliente": ventas_por_cliente, "demandas": demandas,
        "riesgos": riesgos, "cumplimientos": cumplimientos, "niveles": niveles,
        "sugeridos": sugeridos,
    }


def registrar_pedido(estado, i, j, cantidad):
    """Un cliente pide mas unidades: P[i][j] = P[i][j] + cantidad."""
    estado["pedidos"][i][j] += cantidad


def unidades_entregables(estado, i, j):
    """Devuelve (pendiente para ese cliente, maximo que se puede entregar hoy)."""
    reposicion = calcular_reposicion(estado["pedidos"], estado["entregado"])
    pendiente = int(reposicion[i][j])
    return pendiente, min(pendiente, estado["stock"][i])


def registrar_entrega(estado, i, j, cantidad):
    """
    Se despachan unidades a un cliente:
    E[i][j] = E[i][j] + cantidad   y   bodega[i] = bodega[i] - cantidad.
    Devuelve el costo del flete de esta entrega.
    """
    estado["entregado"][i][j] += cantidad
    estado["stock"][i] -= cantidad
    return cantidad * estado["tarifas"][j]


def recibir_mercaderia(estado, i, cantidad):
    """Llega mercaderia del proveedor: bodega[i] = bodega[i] + cantidad."""
    estado["stock"][i] += cantidad


def registrar_ventas_mes(estado, nuevas):
    """
    Agrega un mes nuevo de ventas (nuevas[i][j]) a cada producto y cliente.
    Se mantiene una ventana de los ultimos meses: el mes mas antiguo se
    descarta, asi el promedio (la demanda proyectada) se va actualizando
    (promedio movil).
    """
    for i, valores in enumerate(nuevas):
        for j, venta in enumerate(valores):
            serie = estado["ventas"][i][j]
            serie.append(venta)  # el mes nuevo entra al final
            serie.pop(0)         # el mes mas antiguo sale


def cambiar_tarifa(estado, j, tarifa):
    """Modifica la tarifa de flete por unidad de un cliente."""
    estado["tarifas"][j] = tarifa


def cambiar_umbrales(estado, verde, amarillo):
    """Modifica los porcentajes de cumplimiento que definen el semaforo."""
    estado["umbral_verde"], estado["umbral_amarillo"] = verde, amarillo


def restaurar_ejemplo(estado):
    """Vuelve a los datos de ejemplo."""
    estado.clear()
    estado.update(datos_de_ejemplo())
