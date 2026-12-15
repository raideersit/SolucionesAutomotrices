"""Clase DetalleCotizacion: cada ítem (servicio o repuesto) de una cotización."""

from __future__ import annotations

from typing import TYPE_CHECKING, Optional

from .tipo_item import TipoItem

if TYPE_CHECKING:  # solo para las anotaciones de tipo
    from .repuesto import Repuesto


class DetalleCotizacion:
    """Ítem de una cotización. Pertenece a 1 Cotizacion (composición) y
    referencia 0..1 Repuesto cuando el ítem es un repuesto."""

    def __init__(self, idDetalle: int, descripcion: str, tipo: TipoItem, cantidad: int,
                 precioUnitario: float, repuesto: Optional[Repuesto] = None,
                 descuento: float = 0.0, aplicaIva: bool = True,
                 garantiaDias: int = 0, observaciones: str = "") -> None:
        """Crea el ítem y calcula su subtotal. Lanza ValueError si la cantidad o
        el precio no son válidos, o si un ítem REPUESTO no indica el repuesto."""
        if cantidad <= 0 or precioUnitario < 0:
            raise ValueError("La cantidad debe ser mayor a 0 y el precio no puede ser negativo.")
        if tipo == TipoItem.REPUESTO and repuesto is None:
            raise ValueError("Un ítem de tipo REPUESTO debe indicar el repuesto.")
        self.__idDetalle: int = idDetalle
        self.__descripcion: str = descripcion
        self.__tipo: TipoItem = tipo
        self.__cantidad: int = cantidad
        self.__precioUnitario: float = precioUnitario
        self.__descuento: float = descuento        # monto en pesos sobre este ítem
        self.__subtotal: float = 0.0
        self.__aplicaIva: bool = aplicaIva
        self.__garantiaDias: int = garantiaDias
        self.__observaciones: str = observaciones
        # Asociación "se cotiza" (DetalleCotizacion 0..* --> 0..1 Repuesto).
        self._repuesto: Optional[Repuesto] = repuesto
        self._calcularSubtotal()

    # Propiedad de solo lectura (getter), no es método del diagrama.
    @property
    def aplicaIva(self) -> bool:
        """Indica si el ítem está afecto a IVA (la cotización lo usa al calcular)."""
        return self.__aplicaIva

    def _calcularSubtotal(self) -> float:
        """Método de paquete (~): calcula cantidad x precio unitario menos el
        descuento del ítem (nunca negativo), lo guarda y lo devuelve.
        Solo lo usa la clase Cotizacion, del mismo paquete."""
        self.__subtotal = max(self.__cantidad * self.__precioUnitario - self.__descuento, 0.0)
        return self.__subtotal
