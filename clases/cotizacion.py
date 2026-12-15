"""Clase Cotizacion: presupuesto formal que el cliente aprueba o rechaza."""

from __future__ import annotations

from datetime import date
from typing import TYPE_CHECKING, Optional

from .detalle_cotizacion import DetalleCotizacion
from .estado_cotizacion import EstadoCotizacion
from .tipo_item import TipoItem

if TYPE_CHECKING:  # solo para las anotaciones de tipo
    from .cita import Cita
    from .orden_trabajo import OrdenTrabajo
    from .repuesto import Repuesto

TASA_IVA: float = 0.19  # IVA en Chile


class Cotizacion:
    """Cotización generada desde 1 Cita. Contiene 1..* DetalleCotizacion
    (composición) y origina 0..1 OrdenTrabajo."""

    def __init__(self, idCotizacion: int, codigo: str, vigencia: date, cita: Cita,
                 descuento: float = 0.0, observaciones: str = "") -> None:
        """Crea una cotización PENDIENTE, sin ítems y con montos en cero."""
        self.__idCotizacion: int = idCotizacion
        self.__codigo: str = codigo
        self.__fechaEmision: date = date.today()
        self.__subtotal: float = 0.0
        self.__descuento: float = descuento       # monto en pesos sobre el subtotal
        self.__iva: float = 0.0
        self.__total: float = 0.0
        self.__estado: EstadoCotizacion = EstadoCotizacion.PENDIENTE
        self.__vigencia: date = vigencia          # último día en que se puede aprobar
        self.__observaciones: str = observaciones
        # Relaciones (un guion bajo: las usan otras clases del paquete).
        self._cita: Cita = cita                         # se genera desde 1 Cita
        self._detalles: list[DetalleCotizacion] = []    # composición 1..* DetalleCotizacion
        self._orden: Optional[OrdenTrabajo] = None      # "origina": 0..1 OrdenTrabajo

    # Propiedades de solo lectura (getters), no son métodos del diagrama.
    @property
    def idCotizacion(self) -> int:
        """Devuelve el identificador de la cotización."""
        return self.__idCotizacion

    @property
    def estado(self) -> EstadoCotizacion:
        """Devuelve el estado actual de la cotización."""
        return self.__estado

    @property
    def total(self) -> float:
        """Devuelve el total calculado de la cotización."""
        return self.__total

    def agregarDetalle(self, descripcion: str, tipo: TipoItem, cantidad: int,
                       precioUnitario: float, repuesto: Optional[Repuesto] = None,
                       descuento: float = 0.0, aplicaIva: bool = True,
                       garantiaDias: int = 0, observaciones: str = "") -> Optional[DetalleCotizacion]:
        """Crea un ítem (servicio o repuesto) dentro de la cotización y recalcula
        los totales. Como es composición, el detalle se crea aquí y no existe
        fuera de la cotización. Solo se permite mientras está PENDIENTE."""
        if self.__estado != EstadoCotizacion.PENDIENTE:
            return None
        idDetalle = len(self._detalles) + 1
        detalle = DetalleCotizacion(idDetalle, descripcion, tipo, cantidad, precioUnitario,
                                    repuesto, descuento, aplicaIva, garantiaDias, observaciones)
        self._detalles.append(detalle)
        self.calcularTotal()
        return detalle

    def calcularTotal(self) -> float:
        """Calcula el subtotal (suma de ítems), el IVA (solo de los ítems
        afectos) y el total (subtotal - descuento + IVA). Devuelve el total."""
        self.__subtotal = sum(d._calcularSubtotal() for d in self._detalles)
        montoAfecto = sum(d._calcularSubtotal() for d in self._detalles if d.aplicaIva)
        self.__iva = round(montoAfecto * TASA_IVA, 2)
        self.__total = round(self.__subtotal - self.__descuento + self.__iva, 2)
        return self.__total

    def aprobar(self) -> bool:
        """Marca la cotización como APROBADA si está pendiente, tiene al menos
        un ítem (1..*) y sigue vigente. Devuelve True si se aprobó."""
        if self.__estado != EstadoCotizacion.PENDIENTE:
            return False
        if not self._detalles or date.today() > self.__vigencia:
            return False
        self.__estado = EstadoCotizacion.APROBADA
        return True

    def rechazar(self, motivo: str = "") -> bool:
        """Marca la cotización como RECHAZADA si está pendiente y guarda el
        motivo en las observaciones. Devuelve True si se rechazó."""
        if self.__estado != EstadoCotizacion.PENDIENTE:
            return False
        self.__estado = EstadoCotizacion.RECHAZADA
        if motivo:
            self.__observaciones += f" Rechazada: {motivo}"
        return True
