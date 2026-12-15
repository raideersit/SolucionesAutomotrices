"""Colores y estilos compartidos por las dos ventanas."""

import tkinter as tk
from tkinter import ttk

AZUL = "#003DA6"         # azul institucional de la Universidad de Los Lagos
AMARILLO = "#FFB71B"     # amarillo institucional
FONDO_ALERTA = "#FDE2E1" # fondo de las filas con stock bajo


def aplicarEstilos(raiz: tk.Tk) -> None:
    """Configura el tema "clam" de ttk y los estilos de botones, notas y tablas."""
    estilo = ttk.Style(raiz)
    estilo.theme_use("clam")
    estilo.configure("Primario.TButton", background=AZUL, foreground="white", padding=8)
    estilo.map("Primario.TButton", background=[("active", "#002E7D")])
    estilo.configure("Nota.TLabel", foreground="#555555")
    estilo.configure("Treeview", rowheight=26)
    estilo.configure("Treeview.Heading", font=("TkDefaultFont", 10, "bold"))
