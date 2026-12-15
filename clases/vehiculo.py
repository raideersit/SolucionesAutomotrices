"""Clase Vehiculo: ficha única de cada vehículo y su historial de servicios."""

from __future__ import annotations

from datetime import date
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # solo para las anotaciones de tipo
    from .cita import Cita
    from .cliente import Cliente
    from .orden_trabajo import OrdenTrabajo


class Vehiculo:
    """Vehículo de un cliente. Pertenece a 1 Cliente, tiene 0..* citas y
    registra 0..* órdenes de trabajo (su historial)."""

    def __init__(self, idVehiculo: int, patente: str, marca: str, modelo: str,
                 anio: int, color: str, tipo: str, kilometraje: int,
                 numeroMotor: str, numeroChasis: str, cliente: Cliente) -> None:
        """Crea la ficha del vehículo y la asocia a su dueño (1 Cliente)."""
        self.__idVehiculo: int = idVehiculo
        self.__patente: str = patente
        self.__marca: str = marca
        self.__modelo: str = modelo
        self.__anio: int = anio
        self.__color: str = color
        self.__tipo: str = tipo
        self.__kilometraje: int = kilometraje
        self.__numeroMotor: str = numeroMotor
        self.__numeroChasis: str = numeroChasis
        # Asociaciones (un guion bajo: las actualizan otras clases del paquete).
        self._cliente: Cliente = cliente               # "posee": Cliente 1 --> 0..* Vehiculo
        self._citas: list[Cita] = []                   # "tiene": Vehiculo 1 --> 0..* Cita
        self._ordenes: list[OrdenTrabajo] = []         # "registra": Vehiculo 1 --> 0..* OrdenTrabajo

    # Propiedades de solo lectura (getters), no son métodos del diagrama.
    @property
    def patente(self) -> str:
        """Devuelve la patente del vehículo."""
        return self.__patente

    @property
    def kilometraje(self) -> int:
        """Devuelve el kilometraje actual del vehículo."""
        return self.__kilometraje

    def registrar(self) -> bool:
        """Valida la patente y el año, y agrega el vehículo a la lista de su
        dueño. Devuelve True si quedó registrado."""
        if not self.__patente.strip():
            return False
        if not 1900 <= self.__anio <= date.today().year + 1:
            return False
        if self not in self._cliente._vehiculos:
            self._cliente._vehiculos.append(self)
        return True

    def actualizarKilometraje(self, nuevoKilometraje: int) -> bool:
        """Actualiza el kilometraje. No acepta un valor menor al actual,
        porque el odómetro no retrocede. Devuelve True si se actualizó."""
        if nuevoKilometraje < self.__kilometraje:
            return False
        self.__kilometraje = nuevoKilometraje
        return True

    def consultarHistorial(self) -> list[OrdenTrabajo]:
        """Devuelve una copia de la lista de órdenes de trabajo del vehículo."""
        return list(self._ordenes)
