"""Ventana 2: panel del taller, con pestañas que dependen del rol del usuario."""

from __future__ import annotations

import tkinter as tk
from datetime import date, datetime, timedelta
from tkinter import messagebox, ttk
from typing import Callable, Optional

from clases import (Administrador, Cliente, EstadoCita, Mecanico, Recepcionista,
                    Usuario, Vehiculo)

from .datos_demo import formatoPesos
from .estilos import AMARILLO_AVISO, GRIS_OSCURO

NOMBRES_ROL = {"Administrador": "Administrador", "Recepcionista": "Recepcionista",
               "Mecanico": "Mecánico"}
COLOR_OK = "#008000"      # verde de la paleta de Windows 9x
COLOR_ERROR = "#C00000"   # rojo oscuro


class VentanaPrincipal:
    """Panel del taller. Pestañas según el rol (control de acceso):
    - Recepcionista: Clientes y vehículos, y Citas.
    - Administrador: Clientes y vehículos, Citas e Inventario (puede reponer stock).
    - Mecánico: Inventario en modo solo lectura."""

    def __init__(self, ventana: tk.Toplevel, usuario: Usuario, datos: dict,
                 alCerrarSesion: Callable[[], None]) -> None:
        """Construye la ventana al estilo Windows 9x: barra de menús, fila con el
        usuario conectado, pestañas según el rol y barra de estado inferior."""
        self.ventana = ventana
        self.usuario = usuario
        self.datos = datos
        self.alCerrarSesion = alCerrarSesion
        ventana.title("Panel del taller - Soluciones Automotrices")
        ventana.geometry("1020x640")
        ventana.minsize(960, 620)
        ventana.protocol("WM_DELETE_WINDOW", self.salir)  # la X cierra la aplicación
        rol = NOMBRES_ROL[type(usuario).__name__]

        # Barra de menús clásica: Archivo y Ayuda.
        menu = tk.Menu(ventana)
        archivo = tk.Menu(menu)
        archivo.add_command(label="Cerrar sesión", command=self.cerrarSesion)
        archivo.add_separator()
        archivo.add_command(label="Salir", command=self.salir)
        menu.add_cascade(label="Archivo", menu=archivo)
        ayuda = tk.Menu(menu)
        ayuda.add_command(label="Acerca de...", command=self.acercaDe)
        menu.add_cascade(label="Ayuda", menu=ayuda)
        ventana.configure(menu=menu)

        # Fila superior: usuario conectado y botón para cerrar sesión.
        superior = ttk.Frame(ventana, padding=(8, 6))
        superior.pack(fill="x")
        ttk.Label(superior, text=f"Usuario conectado: {usuario.nombreCompleto} ({rol})").pack(side="left")
        ttk.Button(superior, text="Cerrar sesión", command=self.cerrarSesion).pack(side="right")
        ttk.Separator(ventana).pack(fill="x")

        # Barra de estado inferior (panel hundido), como en las ventanas de Windows 9x.
        estado = ttk.Frame(ventana, padding=(2, 2))
        estado.pack(side="bottom", fill="x")
        ttk.Label(estado, text="Listo", style="Estado.TLabel").pack(side="left", fill="x", expand=True)
        ttk.Label(estado, text=f"{rol}: {usuario.nombreCompleto}", style="Estado.TLabel").pack(side="left", padx=(2, 0))
        ttk.Label(estado, text=date.today().strftime("%d-%m-%Y"), style="Estado.TLabel").pack(side="left", padx=(2, 0))

        # Pestañas según el rol del usuario.
        self.pestanas = ttk.Notebook(ventana)
        self.pestanas.pack(fill="both", expand=True, padx=8, pady=8)
        if isinstance(usuario, (Recepcionista, Administrador)):
            self.crearPestanaClientes(self.pestanas)
            self.crearPestanaCitas(self.pestanas)
        if isinstance(usuario, (Administrador, Mecanico)):
            self.crearPestanaInventario(self.pestanas, puedeReponer=isinstance(usuario, Administrador))

    # ------------------------------------------------------------------
    # Pestaña Clientes y vehículos
    # ------------------------------------------------------------------
    def crearPestanaClientes(self, pestanas: ttk.Notebook) -> None:
        """Crea la pestaña Clientes y vehículos: formulario de cliente nuevo,
        formulario de vehículo nuevo y tabla de vehículos registrados."""
        marco = ttk.Frame(pestanas, padding=10)
        pestanas.add(marco, text="Clientes y vehículos")
        formularios = ttk.Frame(marco)
        formularios.pack(fill="x")

        # Paso 1: cliente nuevo.
        cli = ttk.LabelFrame(formularios, text="1. Registrar cliente nuevo", padding=10)
        cli.pack(side="left", fill="both", expand=True, padx=(0, 8))
        self.cliNombre = self._campoGrid(cli, 0, "Nombre:")
        self.cliApellido = self._campoGrid(cli, 1, "Apellido:")
        self.cliRut = self._campoGrid(cli, 2, "RUT:")
        self.cliCorreo = self._campoGrid(cli, 3, "Correo:")
        self.cliTelefono = self._campoGrid(cli, 4, "Teléfono:")
        self.cliDireccion = self._campoGrid(cli, 5, "Dirección:")
        ttk.Button(cli, text="Registrar cliente", default="active",
                   command=self.registrarClienteNuevo).grid(row=6, column=1, sticky="e", pady=(8, 0))
        self.mensajeCliente = ttk.Label(cli, text="", wraplength=320)
        self.mensajeCliente.grid(row=7, column=0, columnspan=2, sticky="w", pady=(6, 0))
        cli.columnconfigure(1, weight=1)

        # Paso 2: vehículo nuevo de un cliente.
        veh = ttk.LabelFrame(formularios, text="2. Registrar vehículo del cliente", padding=10)
        veh.pack(side="left", fill="both", expand=True)
        ttk.Label(veh, text="Dueño:").grid(row=0, column=0, sticky="w", pady=2)
        self.vehDueno = ttk.Combobox(veh, state="readonly", width=34,
                                     values=[d for _c, d in self.datos["clientes"]])
        self.vehDueno.current(0)
        self.vehDueno.grid(row=0, column=1, columnspan=3, sticky="ew", pady=2, padx=(6, 0))
        self.vehPatente = self._campoGrid(veh, 1, "Patente:")
        self.vehMarca = self._campoGrid(veh, 2, "Marca:")
        self.vehModelo = self._campoGrid(veh, 3, "Modelo:")
        self.vehAnio = self._campoGrid(veh, 4, "Año:")
        self.vehColor = self._campoGrid(veh, 5, "Color:")
        self.vehTipo = self._campoGrid(veh, 1, "Tipo:", columna=2,
                                       opciones=["Sedán", "Hatchback", "SUV", "Camioneta", "Station wagon"])
        self.vehKm = self._campoGrid(veh, 2, "Kilometraje:", columna=2)
        self.vehMotor = self._campoGrid(veh, 3, "N° motor:", columna=2)
        self.vehChasis = self._campoGrid(veh, 4, "N° chasis:", columna=2)
        ttk.Button(veh, text="Registrar vehículo", default="active",
                   command=self.registrarVehiculoNuevo).grid(row=6, column=3, sticky="e", pady=(8, 0))
        self.mensajeVehiculo = ttk.Label(veh, text="", wraplength=440)
        self.mensajeVehiculo.grid(row=7, column=0, columnspan=4, sticky="w", pady=(6, 0))
        veh.columnconfigure(1, weight=1)
        veh.columnconfigure(3, weight=1)

        # Vehículos registrados (incluye los creados aquí).
        lista = ttk.LabelFrame(marco, text="Vehículos registrados", padding=8)
        lista.pack(fill="both", expand=True, pady=(8, 0))
        self.tablaVehiculos = self._crearTabla(lista, ("patente", "vehiculo", "dueno"),
                                               ("Patente", "Vehículo", "Dueño"), (100, 320, 260))
        self.refrescarVehiculos()

    def registrarClienteNuevo(self) -> None:
        """Valida el formulario, crea el Cliente y lo registra con
        Recepcionista.registrarCliente(). Lo agrega a la lista de dueños."""
        campos = [self.cliNombre, self.cliApellido, self.cliRut, self.cliCorreo,
                  self.cliTelefono, self.cliDireccion]
        nombre, apellido, rut, correo, telefono, direccion = [c.get().strip() for c in campos]
        if not all((nombre, apellido, rut, correo, telefono, direccion)):
            self._mensaje(self.mensajeCliente, "Completa todos los datos del cliente.", COLOR_ERROR)
            return
        if "@" not in correo:
            self._mensaje(self.mensajeCliente, "El correo no es válido.", COLOR_ERROR)
            return
        if any(texto.endswith(f"· {rut}") for _c, texto in self.datos["clientes"]):
            self._mensaje(self.mensajeCliente, f"Ya existe un cliente con el RUT {rut}.", COLOR_ERROR)
            return
        idUsuario = max(u.idUsuario for u in self.datos["usuarios"]) + 1
        # Contraseña temporal: el acceso de clientes se habilita en la siguiente etapa.
        cliente = Cliente(idUsuario, nombre, apellido, rut, correo, telefono, "temporal123", direccion)
        if not self._recepcionista().registrarCliente(cliente):
            self._mensaje(self.mensajeCliente, "No se pudo registrar el cliente.", COLOR_ERROR)
            return
        texto = f"{cliente.nombreCompleto} · {rut}"
        self.datos["usuarios"].append(cliente)
        self.datos["clientes"].append((cliente, texto))
        self.vehDueno["values"] = [d for _c, d in self.datos["clientes"]]
        self.vehDueno.current(len(self.datos["clientes"]) - 1)  # queda elegido como dueño
        for campo in campos:
            campo.delete(0, "end")
        self._mensaje(self.mensajeCliente, f"Cliente {cliente.nombreCompleto} registrado. "
                                           "Ahora registra su vehículo (paso 2).", COLOR_OK)

    def registrarVehiculoNuevo(self) -> None:
        """Valida el formulario, crea el Vehiculo del dueño elegido y lo registra
        con Vehiculo.registrar(). Queda disponible en la pestaña Citas."""
        patente = self.vehPatente.get().strip().upper()
        textos = [self.vehMarca.get().strip(), self.vehModelo.get().strip(), self.vehColor.get().strip(),
                  self.vehMotor.get().strip(), self.vehChasis.get().strip()]
        if not patente or not all(textos):
            self._mensaje(self.mensajeVehiculo, "Completa todos los datos del vehículo.", COLOR_ERROR)
            return
        try:
            anio = int(self.vehAnio.get())
            kilometraje = int(self.vehKm.get())
        except ValueError:
            self._mensaje(self.mensajeVehiculo, "El año y el kilometraje deben ser números enteros.", COLOR_ERROR)
            return
        if any(v.patente == patente for v, _d in self.datos["vehiculos"]):
            self._mensaje(self.mensajeVehiculo, f"La patente {patente} ya está registrada.", COLOR_ERROR)
            return
        marca, modelo, color, motor, chasis = textos
        dueno, _texto = self.datos["clientes"][self.vehDueno.current()]
        idVehiculo = len(self.datos["vehiculos"]) + 1
        vehiculo = Vehiculo(idVehiculo, patente, marca, modelo, anio, color, self.vehTipo.get(),
                            kilometraje, motor, chasis, dueno)
        if not vehiculo.registrar():  # valida patente y año (1900 hasta el próximo año)
            self._mensaje(self.mensajeVehiculo, "Año no válido: debe estar entre 1900 y el próximo año.",
                          COLOR_ERROR)
            return
        descripcion = f"{patente} · {marca} {modelo} {anio} · {dueno.nombreCompleto}"
        self.datos["vehiculos"].append((vehiculo, descripcion))
        for campo in (self.vehPatente, self.vehMarca, self.vehModelo, self.vehAnio,
                      self.vehColor, self.vehKm, self.vehMotor, self.vehChasis):
            campo.delete(0, "end")
        self.refrescarVehiculos()
        # El vehículo nuevo queda elegido en el formulario de la pestaña Citas.
        self.vehiculo["values"] = [d for _v, d in self.datos["vehiculos"]]
        self.vehiculo.current(len(self.datos["vehiculos"]) - 1)
        self._mensaje(self.mensajeVehiculo, f"Vehículo {patente} registrado. Ya puedes agendarle "
                                            "una cita en la pestaña Citas (paso 3).", COLOR_OK)

    def refrescarVehiculos(self) -> None:
        """Vuelve a llenar la tabla de vehículos registrados."""
        self.tablaVehiculos.delete(*self.tablaVehiculos.get_children())
        for _vehiculo, descripcion in self.datos["vehiculos"]:
            self.tablaVehiculos.insert("", "end", values=tuple(descripcion.split(" · ")))

    def _recepcionista(self) -> Recepcionista:
        """Devuelve el recepcionista que atiende: el usuario conectado si es
        recepcionista, o el de la agenda del taller si es el administrador."""
        if isinstance(self.usuario, Recepcionista):
            return self.usuario
        return self.datos["recepcionista"]

    # ------------------------------------------------------------------
    # Pestaña Citas
    # ------------------------------------------------------------------
    def crearPestanaCitas(self, pestanas: ttk.Notebook) -> None:
        """Crea la pestaña Citas: formulario para agendar a la izquierda y la
        agenda del taller (tabla) a la derecha."""
        marco = ttk.Frame(pestanas, padding=12)
        pestanas.add(marco, text="Citas")

        # Formulario para agendar.
        formulario = ttk.LabelFrame(marco, text="Agendar nueva cita", padding=12)
        formulario.pack(side="left", fill="y", padx=(0, 12))
        self.vehiculo = self._campoCombo(formulario, "Vehículo",
                                         [d for _v, d in self.datos["vehiculos"]], ancho=42)
        self.fecha = self._campoTexto(formulario, "Fecha (AAAA-MM-DD)",
                                      (date.today() + timedelta(days=1)).isoformat())
        self.hora = self._campoTexto(formulario, "Hora (HH:MM)", "11:00")
        ttk.Label(formulario, text="Duración (minutos)").pack(anchor="w")
        self.duracion = ttk.Spinbox(formulario, from_=15, to=480, increment=15, width=10)
        self.duracion.set("60")
        self.duracion.pack(anchor="w", pady=(2, 8))
        self.motivo = self._campoTexto(formulario, "Motivo", "")
        self.tipo = self._campoCombo(formulario, "Tipo de cita",
                                     ["Mantención", "Diagnóstico", "Reparación", "Revisión técnica"])
        self.canal = self._campoCombo(formulario, "Canal de reserva",
                                      ["Teléfono", "Presencial", "WhatsApp", "Web"])
        ttk.Button(formulario, text="Agendar cita", default="active",
                   command=self.agendar).pack(fill="x", pady=(6, 0))
        self.mensajeCitas = ttk.Label(formulario, text="", wraplength=260)
        self.mensajeCitas.pack(anchor="w", pady=(10, 0))

        # Agenda del taller.
        agenda = ttk.LabelFrame(marco, text="Agenda del taller", padding=12)
        agenda.pack(side="left", fill="both", expand=True)
        columnas = ("id", "patente", "fecha", "hora", "duracion", "motivo", "estado")
        titulos = ("ID", "Patente", "Fecha", "Hora", "Duración", "Motivo", "Estado")
        anchos = (35, 75, 90, 55, 75, 165, 105)
        self.tablaCitas = self._crearTabla(agenda, columnas, titulos, anchos)
        self.tablaCitas.tag_configure("cancelada", foreground=GRIS_OSCURO)
        botones = ttk.Frame(agenda)
        botones.pack(fill="x", pady=(8, 0))
        ttk.Button(botones, text="Confirmar cita", command=self.confirmarCita).pack(side="left")
        ttk.Button(botones, text="Cancelar cita", command=self.cancelarCita).pack(side="left", padx=8)
        self.refrescarCitas()

    def agendar(self) -> None:
        """Lee el formulario, valida los datos y agenda la cita con
        Recepcionista.agendarCita(). Muestra si se agendó o por qué no."""
        try:
            fecha = datetime.strptime(self.fecha.get().strip(), "%Y-%m-%d").date()
            hora = datetime.strptime(self.hora.get().strip(), "%H:%M").time()
            duracion = int(self.duracion.get())
        except ValueError:
            self._mensaje(self.mensajeCitas, "Revisa la fecha (AAAA-MM-DD), la hora (HH:MM) "
                                             "y la duración.", COLOR_ERROR)
            return
        motivo = self.motivo.get().strip()
        if not motivo:
            self._mensaje(self.mensajeCitas, "Escribe el motivo de la cita.", COLOR_ERROR)
            return
        vehiculo, _descripcion = self.datos["vehiculos"][self.vehiculo.current()]
        # El administrador agenda en la misma agenda de recepción.
        recepcionista = self._recepcionista()
        idCita = len(self.datos["citas"]) + 1
        cita = recepcionista.agendarCita(idCita, vehiculo, fecha, hora, motivo,
                                         self.tipo.get(), duracion, self.canal.get())
        if cita is None:
            self._mensaje(self.mensajeCitas, "Horario no disponible: está en el pasado o se "
                                             "cruza con otra cita activa.", COLOR_ERROR)
            return
        self.datos["citas"].append({"cita": cita, "patente": vehiculo.patente, "fecha": fecha,
                                    "hora": hora, "duracion": duracion, "motivo": motivo})
        self.motivo.delete(0, "end")
        self.refrescarCitas()
        self._mensaje(self.mensajeCitas, f"Cita {idCita} agendada para {vehiculo.patente}.", COLOR_OK)

    def confirmarCita(self) -> None:
        """Confirma la cita seleccionada: una segunda llamada a agendar() la
        deja CONFIRMADA. Solo funciona con citas AGENDADAS."""
        registro = self._citaSeleccionada()
        if registro is None:
            return
        if registro["cita"].agendar():
            self._mensaje(self.mensajeCitas, f"Cita {registro['cita'].idCita} confirmada.", COLOR_OK)
        else:
            self._mensaje(self.mensajeCitas, "Solo se pueden confirmar citas AGENDADAS.", COLOR_ERROR)
        self.refrescarCitas()

    def cancelarCita(self) -> None:
        """Cancela la cita seleccionada con Cita.cancelar() y libera su horario."""
        registro = self._citaSeleccionada()
        if registro is None:
            return
        if registro["cita"].cancelar("Cancelada desde el panel"):
            self._mensaje(self.mensajeCitas, f"Cita {registro['cita'].idCita} cancelada; "
                                             "el horario quedó libre.", COLOR_OK)
        else:
            self._mensaje(self.mensajeCitas, "Esa cita ya no se puede cancelar.", COLOR_ERROR)
        self.refrescarCitas()

    def refrescarCitas(self) -> None:
        """Vuelve a llenar la tabla de citas, ordenadas por fecha y hora."""
        self.tablaCitas.delete(*self.tablaCitas.get_children())
        # La función lambda indica que se ordena por la tupla (fecha, hora).
        for registro in sorted(self.datos["citas"], key=lambda r: (r["fecha"], r["hora"])):
            cita = registro["cita"]
            etiqueta = ("cancelada",) if cita.estado == EstadoCita.CANCELADA else ()
            self.tablaCitas.insert("", "end", iid=str(cita.idCita), tags=etiqueta, values=(
                cita.idCita, registro["patente"], registro["fecha"].strftime("%d-%m-%Y"),
                registro["hora"].strftime("%H:%M"), f"{registro['duracion']} min",
                registro["motivo"], cita.estado.value))

    def _citaSeleccionada(self) -> Optional[dict]:
        """Devuelve el registro de la cita marcada en la tabla, o None (con un
        aviso) si no hay ninguna seleccionada."""
        seleccion = self.tablaCitas.selection()
        if not seleccion:
            self._mensaje(self.mensajeCitas, "Selecciona una cita en la tabla.", COLOR_ERROR)
            return None
        idCita = int(seleccion[0])
        return next(r for r in self.datos["citas"] if r["cita"].idCita == idCita)

    # ------------------------------------------------------------------
    # Pestaña Inventario
    # ------------------------------------------------------------------
    def crearPestanaInventario(self, pestanas: ttk.Notebook, puedeReponer: bool) -> None:
        """Crea la pestaña Inventario: tabla de repuestos con alerta de stock
        bajo. Solo el administrador ve los controles para reponer stock."""
        marco = ttk.Frame(pestanas, padding=12)
        pestanas.add(marco, text="Inventario")
        columnas = ("codigo", "nombre", "precio", "stock", "estado")
        titulos = ("Código", "Nombre", "Precio", "Stock", "Estado")
        anchos = (80, 260, 110, 70, 120)
        self.tablaInventario = self._crearTabla(marco, columnas, titulos, anchos)
        self.tablaInventario.tag_configure("bajo", background=AMARILLO_AVISO, foreground=COLOR_ERROR)

        controles = ttk.Frame(marco)
        controles.pack(fill="x", pady=(10, 0))
        if puedeReponer:
            ttk.Label(controles, text="Cantidad a reponer:").pack(side="left")
            self.cantidad = ttk.Spinbox(controles, from_=1, to=100, width=6)
            self.cantidad.set("5")
            self.cantidad.pack(side="left", padx=6)
            ttk.Button(controles, text="Reponer stock del repuesto seleccionado",
                       default="active", command=self.reponer).pack(side="left")
        else:
            ttk.Label(controles, style="Nota.TLabel",
                      text="Solo lectura: el administrador es quien repone el stock.").pack(side="left")
        self.mensajeInventario = ttk.Label(marco, text="")
        self.mensajeInventario.pack(anchor="w", pady=(8, 0))
        self.refrescarInventario()

    def refrescarInventario(self) -> None:
        """Vuelve a llenar la tabla de repuestos. Usa Repuesto.alertarStockBajo()
        para marcar en rojo los que están en su stock mínimo o bajo él."""
        self.tablaInventario.delete(*self.tablaInventario.get_children())
        bajos = 0
        for indice, (repuesto, codigo) in enumerate(self.datos["repuestos"]):
            bajo = repuesto.alertarStockBajo()
            bajos += bajo
            self.tablaInventario.insert("", "end", iid=str(indice), tags=("bajo",) if bajo else (),
                                        values=(codigo, repuesto.nombre, formatoPesos(repuesto.precio),
                                                repuesto.stock, "Stock bajo" if bajo else "OK"))
        texto = f"{bajos} repuesto(s) con stock bajo." if bajos else "Todo el stock sobre el mínimo."
        self._mensaje(self.mensajeInventario, texto, COLOR_ERROR if bajos else COLOR_OK)

    def reponer(self) -> None:
        """Repone stock del repuesto seleccionado con
        Administrador.gestionarInventario() y actualiza la tabla."""
        seleccion = self.tablaInventario.selection()
        if not seleccion:
            self._mensaje(self.mensajeInventario, "Selecciona un repuesto en la tabla.", COLOR_ERROR)
            return
        repuesto, _codigo = self.datos["repuestos"][int(seleccion[0])]
        try:
            cantidad = int(self.cantidad.get())
            self.usuario.gestionarInventario(repuesto, cantidad)
        except ValueError:
            self._mensaje(self.mensajeInventario, "La cantidad debe ser un número mayor a 0.", COLOR_ERROR)
            return
        self.refrescarInventario()
        self.tablaInventario.selection_set(seleccion[0])
        self._mensaje(self.mensajeInventario,
                      f"Se repusieron {cantidad} unidades de {repuesto.nombre} "
                      f"(stock actual: {repuesto.stock}).", COLOR_OK)

    # ------------------------------------------------------------------
    # Sesión y utilidades
    # ------------------------------------------------------------------
    def cerrarSesion(self) -> None:
        """Llama a Usuario.cerrarSesion(), cierra el panel y vuelve a la
        ventana de inicio de sesión."""
        self.usuario.cerrarSesion()
        self.ventana.destroy()
        self.alCerrarSesion()

    def salir(self) -> None:
        """Cierra toda la aplicación (menú Archivo > Salir o la X de la ventana)."""
        self.ventana.master.destroy()

    def acercaDe(self) -> None:
        """Muestra el cuadro "Acerca de" (menú Ayuda) con el nombre del sistema."""
        messagebox.showinfo("Acerca de Soluciones Automotrices",
                            "Soluciones Automotrices\nSistema de gestión para taller automotriz\n\n"
                            "Programación Orientada a Objetos - Universidad de Los Lagos",
                            parent=self.ventana)

    def _campoTexto(self, padre: ttk.Frame, etiqueta: str, valor: str) -> ttk.Entry:
        """Crea una etiqueta y un campo de texto con un valor inicial; devuelve el campo."""
        ttk.Label(padre, text=etiqueta).pack(anchor="w")
        campo = ttk.Entry(padre, width=36)
        campo.insert(0, valor)
        campo.pack(fill="x", pady=(2, 6))
        return campo

    def _campoGrid(self, padre: ttk.Frame, fila: int, etiqueta: str, columna: int = 0,
                   opciones: Optional[list[str]] = None):
        """Crea en una grilla la etiqueta (en la columna indicada) y a su derecha
        un campo de texto, o una lista desplegable si se entregan opciones."""
        ttk.Label(padre, text=etiqueta).grid(row=fila, column=columna, sticky="w", pady=2,
                                             padx=(12 if columna else 0, 0))
        if opciones:
            campo = ttk.Combobox(padre, values=opciones, state="readonly", width=16)
            campo.current(0)
        else:
            campo = ttk.Entry(padre, width=18)
        campo.grid(row=fila, column=columna + 1, sticky="ew", pady=2, padx=(6, 0))
        return campo

    def _campoCombo(self, padre: ttk.Frame, etiqueta: str, opciones: list[str],
                    ancho: int = 20) -> ttk.Combobox:
        """Crea una etiqueta y una lista desplegable con la primera opción
        seleccionada; devuelve la lista."""
        ttk.Label(padre, text=etiqueta).pack(anchor="w")
        combo = ttk.Combobox(padre, values=opciones, state="readonly", width=ancho)
        combo.current(0)
        combo.pack(fill="x", pady=(2, 6))
        return combo

    def _crearTabla(self, padre: ttk.Frame, columnas: tuple, titulos: tuple,
                    anchos: tuple) -> ttk.Treeview:
        """Crea una tabla (Treeview) con sus columnas y una barra de desplazamiento."""
        contenedor = ttk.Frame(padre)
        contenedor.pack(fill="both", expand=True)
        tabla = ttk.Treeview(contenedor, columns=columnas, show="headings", selectmode="browse")
        for columna, titulo, ancho in zip(columnas, titulos, anchos):
            tabla.heading(columna, text=titulo)
            tabla.column(columna, width=ancho, anchor="w")
        barra = ttk.Scrollbar(contenedor, orient="vertical", command=tabla.yview)
        tabla.configure(yscrollcommand=barra.set)
        tabla.pack(side="left", fill="both", expand=True)
        barra.pack(side="right", fill="y")
        return tabla

    def _mensaje(self, etiqueta: ttk.Label, texto: str, color: str) -> None:
        """Muestra un mensaje en la etiqueta indicada con el color dado."""
        etiqueta.config(text=texto, foreground=color)
