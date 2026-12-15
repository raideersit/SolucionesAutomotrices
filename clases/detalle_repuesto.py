"""Clase DetalleRepuesto: repuesto usado en una orden de trabajo."""

from __future__ import annotations

from datetime import date
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # solo para las anotaciones de tipo
    from .repuesto import Repuesto


class DetalleRepuesto:
    """Une 1 OrdenTrabajo (composición) con 1 Repuesto y registra la cantidad
    usada y el precio aplicado."""

    def __init__(self, idDetalleRepuesto: int, cantidad: int, precioUnitario: float,
                 repuesto: Repuesto, descuento: float = 0.0, numeroSerie: str = "",
                 garantiaDias: int = 0, observaciones: str = "") -> None:
        """Crea el detalle con la fecha del día y calcula su subtotal.
        Lanza ValueError si la cantidad no es mayor a cero."""
        if cantidad <= 0:
            raise ValueError("La cantidad de repuestos debe ser mayor a 0.")
        self.__idDetalleRepuesto: int = idDetalleRepuesto
        self.__cantidad: int = cantidad
        self.__precioUnitario: float = precioUnitario   # precio aplicado al momento de usarlo
        self.__descuento: float = descuento             # monto en pesos
        self.__subtotal: float = 0.0
        self.__fechaUso: date = date.today()
        self.__numeroSerie: str = numeroSerie
        self.__garantiaDias: int = garantiaDias
        self.__devuelto: bool = False                   # True si el repuesto se devolvió
        self.__observaciones: str = observaciones
        # Asociación "usa" (DetalleRepuesto 0..* --> 1 Repuesto).
        self._repuesto: Repuesto = repuesto
        self._calcularSubtotal()

    def _calcularSubtotal(self) -> float:
        """Método de paquete (~): calcula cantidad x precio unitario menos el
        descuento (nunca negativo), lo guarda y lo devuelve.
        Solo lo usa la clase OrdenTrabajo, del mismo paquete."""
        self.__subtotal = max(self.__cantidad * self.__precioUnitario - self.__descuento, 0.0)
        return self.__subtotal
