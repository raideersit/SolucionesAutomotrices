"""Clase Recepcionista: atiende al cliente, agenda citas y emite cotizaciones."""

from __future__ import annotations

from datetime import date, time
from typing import TYPE_CHECKING, Optional

from .cita import Cita
from .cotizacion import Cotizacion
from .estado_cita import EstadoCita
from .usuario import Usuario

if TYPE_CHECKING:  # solo para las anotaciones de tipo
    from .cliente import Cliente
    from .vehiculo import Vehiculo


class Recepcionista(Usuario):
    """Recepcionista del taller. Hereda de Usuario y gestiona 0..* citas."""

    def __init__(self, idUsuario: int, nombre: str, apellido: str, rut: str,
                 correo: str, telefono: str, contrasena: str, turno: str) -> None:
        """Crea un recepcionista con sus datos personales y su turno (mañana o tarde)."""
        super().__init__(idUsuario, nombre, apellido, rut, correo, telefono, contrasena)
        self.__turno: str = turno
        # Asociación "gestiona" (Recepcionista 1 --> 0..* Cita).
        # Es la agenda que revisa Cita.validarDisponibilidad().
        self._citas: list[Cita] = []

    def registrarCliente(self, cliente: Cliente) -> bool:
        """Registra a un cliente nuevo en el taller. Devuelve True si se registró."""
        return cliente.registrar()

    def agendarCita(self, idCita: int, vehiculo: Vehiculo, fecha: date, hora: time,
                    motivo: str, tipoCita: str, duracionEstimada: int,
                    canalReserva: str) -> Optional[Cita]:
        """Crea una cita para un vehículo y la agenda si el horario está libre.
        Devuelve la cita agendada o None si el horario no está disponible."""
        cita = Cita(idCita, fecha, hora, motivo, tipoCita, duracionEstimada,
                    canalReserva, vehiculo, self)
        if cita.agendar():
            return cita
        return None

    def emitirCotizacion(self, cita: Cita, idCotizacion: int, codigo: str,
                         vigencia: date) -> Optional[Cotizacion]:
        """Emite una cotización a partir de una cita agendada o confirmada.
        Cada cita genera como máximo una cotización (0..1).
        Devuelve None si la cita no permite cotizar."""
        if cita.estado not in (EstadoCita.AGENDADA, EstadoCita.CONFIRMADA):
            return None
        if cita._cotizacion is not None:
            return None  # la cita ya generó su cotización
        cotizacion = Cotizacion(idCotizacion, codigo, vigencia, cita)
        cita._cotizacion = cotizacion   # asociación "genera" (Cita 1 --> 0..1 Cotizacion)
        return cotizacion
