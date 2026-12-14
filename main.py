"""
main.py
-------
Punto de entrada de OptiMat. El programa esta ordenado en capas:

    presentacion/  menu de la consola, reporte y grafico (lo que ve el usuario)
    servicios/     operaciones: registrar pedidos, entregas, ventas... (que se puede hacer)
    dominio/       formulas matematicas (calculos.py)
    datos/         datos de ejemplo y guardado en optimat_datos.json

Ejecutar con:
    python main.py            -> menu interactivo
    python main.py --reporte  -> solo imprime el reporte (sin menu)
"""

from presentacion.menu import main

if __name__ == "__main__":
    main()
