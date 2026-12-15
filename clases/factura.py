"""Clase Factura: documento de cobro de una orden de trabajo finalizada."""

from __future__ import annotations

from datetime import date, timedelta
from typing import TYPE_CHECKING, Optional

from .estado_factura import EstadoFactura
from .estado_orden import EstadoOrden

if TYPE_CHECKING:  # solo para las anotaciones de tipo
    from .orden_trabajo import OrdenTrabajo

TASA_IVA: float = 0.19  # IVA en Chile


class Factura:
    """Factura generada desde 1 OrdenTrabajo finalizada. Cada orden se
    factura en 0..1 Factura."""

    def __init__(self, idFactura: int, numeroFactura: str, orden: OrdenTrabajo,
                 diasPlazo: int = 30, observaciones: str = "") -> None:
        """Prepara la factura de una orden. Su estado es None hasta llamar a
        generar(). El vencimiento es la fecha del día más el plazo en días."""
        self.__idFactura: int = idFactura
        self.__numeroFactura: str = numeroFactura
        self.__fecha: date = date.today()
        self.__subtotal: float = 0.0
        self.__iva: float = 0.0
        self.__total: float = 0.0
        self.__metodoPago: str = ""                       # se define al pagar
        self.__estado: Optional[EstadoFactura] = None     # EstadoFactura; None = sin generar
        self.__fechaVencimiento: date = self.__fecha + timedelta(days=diasPlazo)
        self.__observaciones: str = observaciones
        # Asociación "se factura en" (OrdenTrabajo 1 --> 0..1 Factura).
        self._orden: OrdenTrabajo = orden

    # Propiedades de solo lectura (getters), no son métodos del diagrama.
    @property
    def numeroFactura(self) -> str:
        """Devuelve el número de la factura."""
        return self.__numeroFactura

    @property
    def estado(self) -> Optional[EstadoFactura]:
        """Devuelve el estado actual de la factura."""
        return self.__estado

    @property
    def total(self) -> float:
        """Devuelve el total a pagar."""
        return self.__total

    def generar(self) -> bool:
        """Emite la factura si la orden está FINALIZADA y aún no tiene factura.
        La vincula a la orden, calcula los montos y la deja EMITIDA."""
        if self.__estado is not None:
            return False
        if self._orden.estado != EstadoOrden.FINALIZADA or self._orden._factura is not None:
            return False
        self._orden._factura = self
        self.calcularTotal()
        self.__estado = EstadoFactura.EMITIDA
        return True

    def calcularTotal(self) -> float:
        """Calcula el subtotal (mano de obra + repuestos de la orden), el IVA
        y el total. Devuelve el total."""
        self.__subtotal = self._orden.costoManoObra + self._orden.costoRepuestos
        self.__iva = round(self.__subtotal * TASA_IVA, 2)
        self.__total = round(self.__subtotal + self.__iva, 2)
        return self.__total

    def registrarPago(self, metodoPago: str) -> bool:
        """Registra el pago de una factura EMITIDA con el método indicado
        (efectivo, débito, crédito o transferencia) y la deja PAGADA."""
        if self.__estado != EstadoFactura.EMITIDA:
            return False
        self.__metodoPago = metodoPago
        self.__estado = EstadoFactura.PAGADA
        return True
