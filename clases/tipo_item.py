"""Enumeración TipoItem: tipos de ítem que puede tener una cotización."""

from enum import Enum


class TipoItem(Enum):
    """Valores posibles del tipo de un DetalleCotizacion (<<enumeration>> en el diagrama)."""

    SERVICIO = "SERVICIO"        # Mano de obra (por ejemplo, cambio de aceite).
    REPUESTO = "REPUESTO"        # Pieza del inventario del taller.
