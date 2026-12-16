"""Estilo visual clásico de Windows 9x para las dos ventanas.

Paleta de 16 colores de Windows 95/98: fondo gris plata, bordes en relieve
(blanco arriba, gris oscuro abajo), selección azul marino y fuente
MS Sans Serif 8-9 pt. Sin animaciones, degradados ni transparencias.
"""

import tkinter as tk
import tkinter.font as tkfont
from tkinter import ttk

GRIS = "#C0C0C0"          # gris plata: fondo de ventanas y botones
GRIS_OSCURO = "#808080"   # sombra de los bordes en relieve
BLANCO = "#FFFFFF"        # fondo de campos de texto y tablas
NEGRO = "#000000"
AZUL_MARINO = "#000080"   # selección y barras de título de Windows 9x
AMARILLO_AVISO = "#FFFFE1"  # fondo de las filas con stock bajo (como un tooltip de Windows)

# Fuentes preferidas, en orden: la original de Windows 9x y sus reemplazos.
_FUENTES = ("MS Sans Serif", "Microsoft Sans Serif", "Tahoma",
            "Liberation Sans", "Arial", "DejaVu Sans")


def _elegirFuente(raiz: tk.Tk) -> str:
    """Devuelve la primera fuente de la lista que está instalada en el equipo."""
    instaladas = set(tkfont.families(raiz))
    return next((f for f in _FUENTES if f in instaladas), "TkDefaultFont")


def aplicarEstilos(raiz: tk.Tk) -> None:
    """Aplica el aspecto Windows 9x: tema "alt" de ttk (bordes en relieve),
    paleta gris, fuente clásica y selección azul marino."""
    familia = _elegirFuente(raiz)
    for nombre in ("TkDefaultFont", "TkTextFont", "TkMenuFont", "TkHeadingFont"):
        tkfont.nametofont(nombre).configure(family=familia, size=9)
    raiz.configure(background=GRIS)

    # Menús y ventanas tk clásicas (no ttk).
    raiz.option_add("*Background", GRIS)
    raiz.option_add("*Menu.background", GRIS)
    raiz.option_add("*Menu.activeBackground", AZUL_MARINO)
    raiz.option_add("*Menu.activeForeground", BLANCO)
    raiz.option_add("*Menu.relief", "raised")
    raiz.option_add("*Menu.activeBorderWidth", 0)
    raiz.option_add("*Menu.tearOff", False)

    estilo = ttk.Style(raiz)
    estilo.theme_use("alt")  # el tema de ttk que imita los controles de Windows 95
    estilo.configure(".", background=GRIS, foreground=NEGRO, font=(familia, 9),
                     selectbackground=AZUL_MARINO, selectforeground=BLANCO)
    estilo.configure("TButton", padding=(10, 3), relief="raised", borderwidth=2)
    estilo.map("TButton", relief=[("pressed", "sunken")])
    estilo.configure("TEntry", fieldbackground=BLANCO)
    estilo.configure("TCombobox", fieldbackground=BLANCO)
    estilo.map("TCombobox", fieldbackground=[("readonly", BLANCO)],
               selectbackground=[("readonly", BLANCO)], selectforeground=[("readonly", NEGRO)])
    estilo.configure("TSpinbox", fieldbackground=BLANCO)
    estilo.configure("TNotebook", background=GRIS, tabmargins=(2, 2, 2, 0))
    estilo.configure("TNotebook.Tab", background=GRIS, padding=(10, 3))
    estilo.configure("TLabelframe", background=GRIS, relief="groove", borderwidth=2)
    estilo.configure("TLabelframe.Label", background=GRIS)
    estilo.configure("Treeview", background=BLANCO, fieldbackground=BLANCO,
                     rowheight=20, relief="sunken", borderwidth=2)
    estilo.map("Treeview", background=[("selected", AZUL_MARINO)],
               foreground=[("selected", BLANCO)])
    estilo.configure("Treeview.Heading", background=GRIS, relief="raised",
                     borderwidth=2, font=(familia, 9))
    estilo.configure("Nota.TLabel", foreground=NEGRO)
    estilo.configure("Titulo.TLabel", font=(familia, 12, "bold"))
    # Barra de estado: texto en un panel hundido, como en las ventanas de Windows 9x.
    estilo.configure("Estado.TLabel", relief="sunken", borderwidth=1, padding=(4, 1))
