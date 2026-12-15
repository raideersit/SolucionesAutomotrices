"""Ventana 1: inicio de sesión del sistema."""

from __future__ import annotations

import tkinter as tk
from tkinter import ttk

from clases import Cliente

from .estilos import AZUL, aplicarEstilos
from .ventana_principal import VentanaPrincipal


class VentanaLogin:
    """Pide correo y contraseña y valida el acceso con Usuario.iniciarSesion().
    Si el ingreso es correcto, oculta esta ventana y abre el panel del taller."""

    def __init__(self, raiz: tk.Tk, datos: dict) -> None:
        """Construye la ventana con los campos de correo y contraseña."""
        self.raiz = raiz
        self.datos = datos
        aplicarEstilos(raiz)
        raiz.title("Soluciones Automotrices · Inicio de sesión")
        raiz.geometry("440x480")
        raiz.resizable(False, False)

        # Encabezado azul con el nombre del sistema.
        encabezado = tk.Frame(raiz, bg=AZUL, height=90)
        encabezado.pack(fill="x")
        tk.Label(encabezado, text="Soluciones Automotrices", bg=AZUL, fg="white",
                 font=("TkDefaultFont", 16, "bold")).pack(pady=(18, 0))
        tk.Label(encabezado, text="Sistema de gestión para taller automotriz", bg=AZUL,
                 fg="white").pack(pady=(2, 16))

        # Formulario de acceso.
        cuerpo = ttk.Frame(raiz, padding=24)
        cuerpo.pack(fill="both", expand=True)
        ttk.Label(cuerpo, text="Correo").pack(anchor="w")
        self.correo = ttk.Entry(cuerpo, width=40)
        self.correo.pack(fill="x", pady=(2, 10))
        ttk.Label(cuerpo, text="Contraseña").pack(anchor="w")
        self.contrasena = ttk.Entry(cuerpo, width=40, show="•")
        self.contrasena.pack(fill="x", pady=(2, 14))
        ttk.Button(cuerpo, text="Ingresar", style="Primario.TButton",
                   command=self.ingresar).pack(fill="x")
        self.mensaje = ttk.Label(cuerpo, text="", foreground="#B3261E")
        self.mensaje.pack(pady=(10, 0))

        # Cuentas de prueba para la demostración.
        ttk.Label(cuerpo, style="Nota.TLabel", justify="left",
                  text="Cuentas de prueba:\n"
                       "admin@taller.cl / admin123  (Administrador)\n"
                       "recepcion@taller.cl / recep123  (Recepcionista)\n"
                       "mecanico@taller.cl / meca123  (Mecánico)").pack(anchor="w", pady=(10, 0))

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
