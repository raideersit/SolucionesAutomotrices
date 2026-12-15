"""Paquete "clases" del sistema Soluciones Automotrices.

Cada clase del diagrama UML está en su propio archivo .py. Este archivo solo
reúne las importaciones para poder escribir, por ejemplo:
    from clases import Cliente, Vehiculo
"""

from .administrador import Administrador
from .cita import Cita
from .cliente import Cliente
from .cotizacion import Cotizacion
from .detalle_cotizacion import DetalleCotizacion
from .detalle_repuesto import DetalleRepuesto
from .estado_cita import EstadoCita
from .estado_cotizacion import EstadoCotizacion
from .estado_factura import EstadoFactura
from .estado_orden import EstadoOrden
from .factura import Factura
from .mecanico import Mecanico
from .orden_trabajo import OrdenTrabajo
from .recepcionista import Recepcionista
from .repuesto import Repuesto
from .tipo_item import TipoItem
from .usuario import Usuario
from .vehiculo import Vehiculo

__all__ = [
    "Usuario", "Cliente", "Administrador", "Recepcionista", "Mecanico",
    "Vehiculo", "Cita", "Cotizacion", "DetalleCotizacion", "OrdenTrabajo",
    "DetalleRepuesto", "Repuesto", "Factura",
    "EstadoCita", "EstadoCotizacion", "EstadoOrden", "EstadoFactura", "TipoItem",
]
