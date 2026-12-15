"""Enumeración EstadoCotizacion: estados válidos de una cotización."""

from enum import Enum


class EstadoCotizacion(Enum):
    """Valores posibles del estado de una Cotizacion (<<enumeration>> en el diagrama)."""

    PENDIENTE = "PENDIENTE"      # Emitida, a la espera de la respuesta del cliente.
    APROBADA = "APROBADA"        # El cliente autorizó el trabajo.
    RECHAZADA = "RECHAZADA"      # El cliente no autorizó el trabajo.
