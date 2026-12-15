"""Clase Cita: reserva de un horario del taller para un vehículo."""

from __future__ import annotations

from datetime import date, datetime, time, timedelta
from typing import TYPE_CHECKING, Optional

from .estado_cita import EstadoCita

if TYPE_CHECKING:  # solo para las anotaciones de tipo
    from .cotizacion import Cotizacion
    from .recepcionista import Recepcionista
    from .vehiculo import Vehiculo

# Estados en que una cita ocupa su horario en la agenda.
_ESTADOS_ACTIVOS = (EstadoCita.AGENDADA, EstadoCita.CONFIRMADA)


class Cita:
    """Cita de un vehículo. Pertenece a 1 Vehiculo, la gestiona 1 Recepcionista
    y genera 0..1 Cotizacion."""

    def __init__(self, idCita: int, fecha: date, hora: time, motivo: str,
                 tipoCita: str, duracionEstimada: int, canalReserva: str,
                 vehiculo: Vehiculo, recepcionista: Recepcionista,
                 observaciones: str = "") -> None:
        """Crea la cita. Todavía no ocupa la agenda: su estado es None
        hasta que se llama a agendar()."""
        self.__idCita: int = idCita
        self.__fecha: date = fecha
        self.__hora: time = hora
        self.__motivo: str = motivo
        self.__tipoCita: str = tipoCita                  # ej. "Mantención", "Diagnóstico"
        self.__duracionEstimada: int = duracionEstimada  # en minutos
        self.__canalReserva: str = canalReserva          # ej. "Teléfono", "Presencial"
        self.__fechaCreacion: date = date.today()
        self.__estado: Optional[EstadoCita] = None       # EstadoCita; None = aún sin agendar
        self.__observaciones: str = observaciones
        # Asociaciones (un guion bajo: las usan otras clases del paquete).
        self._vehiculo: Vehiculo = vehiculo                # Cita 0..* --> 1 Vehiculo
        self._recepcionista: Recepcionista = recepcionista # gestionada por 1 Recepcionista
        self._cotizacion: Optional[Cotizacion] = None      # "genera": 0..1 Cotizacion

    # Propiedades de solo lectura (getters), no son métodos del diagrama.
    @property
    def idCita(self) -> int:
        """Devuelve el identificador de la cita."""
        return self.__idCita

    @property
    def estado(self) -> Optional[EstadoCita]:
        """Devuelve el estado actual de la cita (None si aún no se agenda)."""
        return self.__estado

    def agendar(self) -> bool:
        """Agenda la cita si el horario está disponible y la agrega a la agenda
        del recepcionista y al vehículo. Si la cita ya estaba AGENDADA, una
        segunda llamada la deja CONFIRMADA. Devuelve True si tuvo éxito."""
        if self.__estado == EstadoCita.AGENDADA:
            self.__estado = EstadoCita.CONFIRMADA
            return True
        if self.__estado is not None:
            return False  # cancelada, confirmada o atendida: no se vuelve a agendar
        if not self.validarDisponibilidad():
            return False
        self.__estado = EstadoCita.AGENDADA
        self._recepcionista._citas.append(self)
        self._vehiculo._citas.append(self)
        return True

    def modificar(self, nuevaFecha: date, nuevaHora: time) -> bool:
        """Cambia la fecha y la hora de una cita activa. Si el nuevo horario
        está ocupado, restaura el anterior y devuelve False."""
        if self.__estado not in _ESTADOS_ACTIVOS:
            return False
        fechaAnterior, horaAnterior = self.__fecha, self.__hora
        self.__fecha, self.__hora = nuevaFecha, nuevaHora
        if not self.validarDisponibilidad():
            self.__fecha, self.__hora = fechaAnterior, horaAnterior
            return False
        return True

    def cancelar(self, motivo: str = "") -> bool:
        """Cancela una cita activa, lo que libera su horario. Guarda el motivo
        en las observaciones. Devuelve True si se canceló."""
        if self.__estado not in _ESTADOS_ACTIVOS:
            return False
        self.__estado = EstadoCita.CANCELADA
        if motivo:
            self.__observaciones += f" Cancelada: {motivo}"
        return True

    def validarDisponibilidad(self) -> bool:
        """Revisa que el horario no esté en el pasado y que no se cruce con
        otra cita activa de la agenda del recepcionista, considerando la
        duración estimada de cada cita. Devuelve True si el horario está libre."""
        inicio = datetime.combine(self.__fecha, self.__hora)
        fin = inicio + timedelta(minutes=self.__duracionEstimada)
        if inicio < datetime.now():
            return False
        for otra in self._recepcionista._citas:
            if otra is self or otra.__estado not in _ESTADOS_ACTIVOS:
                continue
            # Dentro de la clase Cita se pueden leer los atributos privados de otra Cita.
            otraInicio = datetime.combine(otra.__fecha, otra.__hora)
            otraFin = otraInicio + timedelta(minutes=otra.__duracionEstimada)
            if inicio < otraFin and otraInicio < fin:
                return False  # los dos intervalos se cruzan
        return True
