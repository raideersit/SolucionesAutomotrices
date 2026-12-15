"""Clase Cliente: persona dueña de los vehículos que atiende el taller."""

from __future__ import annotations

from datetime import date
from typing import TYPE_CHECKING, Optional

from .usuario import Usuario

if TYPE_CHECKING:  # solo para las anotaciones de tipo (evita importaciones circulares)
    from .estado_orden import EstadoOrden
    from .orden_trabajo import OrdenTrabajo
    from .vehiculo import Vehiculo


class Cliente(Usuario):
    """Cliente del taller. Hereda de Usuario y posee 0..* vehículos."""

    def __init__(self, idUsuario: int, nombre: str, apellido: str, rut: str,
                 correo: str, telefono: str, contrasena: str, direccion: str) -> None:
        """Crea un cliente con sus datos personales (heredados de Usuario)
        y su dirección. La fecha de registro es la del día."""
        super().__init__(idUsuario, nombre, apellido, rut, correo, telefono, contrasena)
        self.__direccion: str = direccion
        self.__fechaRegistro: date = date.today()
        # Asociación "posee" (Cliente 1 --> 0..* Vehiculo).
        # Un guion bajo: la clase Vehiculo, del mismo paquete, la actualiza al registrarse.
        self._vehiculos: list[Vehiculo] = []

    def registrar(self) -> bool:
        """Registra al cliente en el taller: exige una dirección, deja la
        cuenta activa y actualiza la fecha de registro. Devuelve True si se registró."""
        if not self.__direccion.strip():
            return False
        self._estado = "ACTIVO"               # atributo protegido heredado de Usuario
        self.__fechaRegistro = date.today()
        return True

    def consultarHistorial(self) -> list[OrdenTrabajo]:
        """Devuelve todas las órdenes de trabajo de todos los vehículos del cliente."""
        historial: list[OrdenTrabajo] = []
        for vehiculo in self._vehiculos:
            historial.extend(vehiculo.consultarHistorial())
        return historial

    def consultarEstadoOrden(self, idOrden: int) -> Optional[EstadoOrden]:
        """Busca una orden del cliente por su id y devuelve su estado.
        Devuelve None si la orden no pertenece a sus vehículos."""
        for orden in self.consultarHistorial():
            if orden.idOrden == idOrden:
                return orden.estado
        return None
