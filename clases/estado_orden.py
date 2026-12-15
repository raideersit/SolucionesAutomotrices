"""Enumeración EstadoOrden: estados válidos de una orden de trabajo."""

from enum import Enum


class EstadoOrden(Enum):
    """Valores posibles del estado de una OrdenTrabajo (<<enumeration>> en el diagrama)."""

    ABIERTA = "ABIERTA"          # El vehículo ingresó y la orden fue creada.
    EN_PROCESO = "EN_PROCESO"    # El mecánico asignado está trabajando.
    FINALIZADA = "FINALIZADA"    # El trabajo terminó; la orden puede facturarse.
    CERRADA = "CERRADA"          # La orden fue facturada y cerrada.
