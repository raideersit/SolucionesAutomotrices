"""Enumeración EstadoCita: estados válidos de una cita del taller."""

from enum import Enum


class EstadoCita(Enum):
    """Valores posibles del estado de una Cita (<<enumeration>> en el diagrama)."""

    AGENDADA = "AGENDADA"        # La cita quedó reservada en la agenda.
    CONFIRMADA = "CONFIRMADA"    # El cliente confirmó que asistirá.
    CANCELADA = "CANCELADA"      # La cita se anuló y libera el horario.
    ATENDIDA = "ATENDIDA"        # El vehículo fue recibido y evaluado.
