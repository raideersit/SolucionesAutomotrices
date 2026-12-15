"""Enumeración EstadoFactura: estados válidos de una factura."""

from enum import Enum


class EstadoFactura(Enum):
    """Valores posibles del estado de una Factura (<<enumeration>> en el diagrama)."""

    EMITIDA = "EMITIDA"          # La factura fue generada y está pendiente de pago.
    PAGADA = "PAGADA"            # El cliente pagó la factura.
    ANULADA = "ANULADA"          # La factura fue invalidada.
