"""Interfaz gráfica de Soluciones Automotrices (2 ventanas).

Ejecutar desde esta carpeta con:  python app.py
  Ventana 1: inicio de sesión (Usuario.iniciarSesion).
  Ventana 2: panel del taller con pestañas según el rol del usuario.
"""

import tkinter as tk

from interfaz.datos_demo import crearDatosDemo
from interfaz.ventana_login import VentanaLogin


def main() -> None:
    """Crea los datos de demostración y abre la ventana de inicio de sesión."""
    raiz = tk.Tk()
    VentanaLogin(raiz, crearDatosDemo())
    raiz.mainloop()


if __name__ == "__main__":
    main()
