"""
datos/almacenamiento.py
-----------------------
Capa de datos: guarda y carga el estado del programa en optimat_datos.json.

Es el unico archivo que lee o escribe ese archivo. Si mañana los datos
estuvieran en una base de datos, solo cambiaria este archivo.
"""

import copy
import json
import os

from datos import ejemplo

# Carpeta raiz del proyecto (donde esta main.py): ahi se guardan los datos
CARPETA = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ARCHIVO_DATOS = os.path.join(CARPETA, "optimat_datos.json")


def datos_de_ejemplo():
    """Devuelve una copia de los datos de ejemplo de datos/ejemplo.py."""
    return copy.deepcopy({
        "productos": ejemplo.PRODUCTOS,
        "clientes": ejemplo.CLIENTES,
        "clientes_corto": ejemplo.CLIENTES_CORTO,
        "pedidos": ejemplo.PEDIDOS,
        "entregado": ejemplo.ENTREGADO,
        "tarifas": ejemplo.TARIFAS,
        "stock": ejemplo.STOCK_BODEGA,
        "ventas": ejemplo.VENTAS,
        "umbral_verde": ejemplo.UMBRAL_VERDE,
        "umbral_amarillo": ejemplo.UMBRAL_AMARILLO,
        "unidad_umbral": "porcentaje",
    })


def cargar_datos():
    """
    Carga los datos guardados; si no hay, usa los datos de ejemplo.
    Devuelve (estado, aviso): el aviso es un texto para mostrar, o None.
    """
    if os.path.exists(ARCHIVO_DATOS):
        try:
            with open(ARCHIVO_DATOS, encoding="utf-8") as archivo:
                estado = json.load(archivo)
            aviso = f"Datos cargados desde {os.path.basename(ARCHIVO_DATOS)}."
            # Archivos de versiones anteriores tenian los umbrales en dias
            if estado.get("unidad_umbral") != "porcentaje":
                estado["umbral_verde"] = ejemplo.UMBRAL_VERDE
                estado["umbral_amarillo"] = ejemplo.UMBRAL_AMARILLO
                estado["unidad_umbral"] = "porcentaje"
            return estado, aviso
        except (OSError, json.JSONDecodeError):
            return datos_de_ejemplo(), "No se pudo leer el archivo de datos; se usan los datos de ejemplo."
    return datos_de_ejemplo(), None


def guardar_datos(estado):
    """Guarda los datos actuales en un archivo JSON."""
    with open(ARCHIVO_DATOS, "w", encoding="utf-8") as archivo:
        json.dump(estado, archivo, ensure_ascii=False, indent=2)
