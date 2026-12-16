"""Ventana 1: inicio de sesión del sistema (cuadro de diálogo estilo Windows 9x)."""

from __future__ import annotations

import tkinter as tk
from tkinter import ttk

from clases import Cliente

from .estilos import aplicarEstilos
from .ventana_principal import VentanaPrincipal


class VentanaLogin:
    """Pide correo y contraseña y valida el acceso con Usuario.iniciarSesion().
    Si el ingreso es correcto, oculta esta ventana y abre el panel del taller."""

    def __init__(self, raiz: tk.Tk, datos: dict) -> None:
        """Construye el cuadro de diálogo: título, campos, botones Aceptar y
        Cancelar, y el recuadro con las cuentas de prueba."""
        self.raiz = raiz
        self.datos = datos
        aplicarEstilos(raiz)
        raiz.title("Inicio de sesión - Soluciones Automotrices")
        raiz.geometry("430x330")
        raiz.resizable(False, False)

        cuerpo = ttk.Frame(raiz, padding=12)
        cuerpo.pack(fill="both", expand=True)

        # Título y separador en relieve.
        ttk.Label(cuerpo, text="Soluciones Automotrices", style="Titulo.TLabel").grid(
            row=0, column=0, columnspan=3, sticky="w")
        ttk.Label(cuerpo, text="Escriba su correo y contraseña para ingresar al sistema.").grid(
            row=1, column=0, columnspan=3, sticky="w", pady=(2, 8))
        ttk.Separator(cuerpo).grid(row=2, column=0, columnspan=3, sticky="ew", pady=(0, 10))

        # Campos: etiqueta a la izquierda y campo a la derecha, como en Windows 9x.
        ttk.Label(cuerpo, text="Correo:").grid(row=3, column=0, sticky="w", pady=3)
        self.correo = ttk.Entry(cuerpo, width=30)
        self.correo.grid(row=3, column=1, sticky="ew", pady=3, padx=(8, 8))
        ttk.Label(cuerpo, text="Contraseña:").grid(row=4, column=0, sticky="w", pady=3)
        self.contrasena = ttk.Entry(cuerpo, width=30, show="*")
        self.contrasena.grid(row=4, column=1, sticky="ew", pady=3, padx=(8, 8))

        # Botones a la derecha. default="active" dibuja el borde grueso del botón predeterminado.
        ttk.Button(cuerpo, text="Aceptar", default="active", width=10,
                   command=self.ingresar).grid(row=3, column=2, sticky="ew", pady=3)
        ttk.Button(cuerpo, text="Cancelar", width=10,
                   command=raiz.destroy).grid(row=4, column=2, sticky="ew", pady=3)

        self.mensaje = ttk.Label(cuerpo, text="", foreground="#C00000")
        self.mensaje.grid(row=5, column=0, columnspan=3, sticky="w", pady=(8, 4))

        # Recuadro con las cuentas de prueba para la demostración.
        cuentas = ttk.LabelFrame(cuerpo, text="Cuentas de prueba", padding=8)
        cuentas.grid(row=6, column=0, columnspan=3, sticky="ew")
        ttk.Label(cuentas, style="Nota.TLabel", justify="left",
                  text="admin@taller.cl / admin123  (Administrador)\n"
                       "recepcion@taller.cl / recep123  (Recepcionista)\n"
                       "mecanico@taller.cl / meca123  (Mecánico)").pack(anchor="w")
        cuerpo.columnconfigure(1, weight=1)

        # Función anónima (lambda): al presionar Enter se llama a ingresar().
        raiz.bind("<Return>", lambda _evento: self.ingresar())
        self.correo.focus_set()

    def ingresar(self) -> None:
        """Recorre los usuarios y llama a iniciarSesion() de cada uno. Si alguno
        acepta las credenciales, abre el panel; si no, muestra un mensaje de error."""
        correo = self.correo.get().strip()
        contrasena = self.contrasena.get()
        for usuario in self.datos["usuarios"]:
            if usuario.iniciarSesion(correo, contrasena):
                if isinstance(usuario, Cliente):
                    self.mensaje.config(text="El acceso de clientes llegará en la siguiente etapa.")
                    return
                self.abrirPanel(usuario)
                return
        self.mensaje.config(text="Correo o contraseña incorrectos.")

    def abrirPanel(self, usuario) -> None:
        """Oculta la ventana de inicio de sesión y abre la ventana principal."""
        self.mensaje.config(text="")
        self.raiz.withdraw()
        VentanaPrincipal(tk.Toplevel(self.raiz), usuario, self.datos, self.mostrar)

    def mostrar(self) -> None:
        """Vuelve a mostrar esta ventana (al cerrar sesión) con los campos vacíos."""
        self.correo.delete(0, "end")
        self.contrasena.delete(0, "end")
        self.raiz.deiconify()
        self.correo.focus_set()
