"""Clase Administrador: gestiona usuarios, inventario y reportes del taller."""

from __future__ import annotations

from typing import TYPE_CHECKING

from .estado_orden import EstadoOrden
from .usuario import Usuario

if TYPE_CHECKING:  # solo para las anotaciones de tipo
    from .orden_trabajo import OrdenTrabajo
    from .repuesto import Repuesto


class Administrador(Usuario):
    """Administrador del taller. Hereda de Usuario."""

    def __init__(self, idUsuario: int, nombre: str, apellido: str, rut: str,
                 correo: str, telefono: str, contrasena: str, cargo: str) -> None:
        """Crea un administrador con sus datos personales y su cargo."""
        super().__init__(idUsuario, nombre, apellido, rut, correo, telefono, contrasena)
        self.__cargo: str = cargo

    def gestionarUsuarios(self, usuario: Usuario, activar: bool) -> None:
        """Activa o desactiva la cuenta de cualquier usuario del sistema.
        Modifica el atributo protegido _estado, accesible por ser subclase de Usuario."""
        usuario._estado = "ACTIVO" if activar else "INACTIVO"

    def gestionarInventario(self, repuesto: Repuesto, cantidad: int) -> None:
        """Repone stock de un repuesto. Usa el método de paquete (~)
        _reponerStock, disponible para las clases del paquete."""
        repuesto._reponerStock(cantidad)

    def consultarReportes(self, ordenes: list[OrdenTrabajo]) -> dict[str, int]:
        """Devuelve cuántas órdenes hay en cada estado (ABIERTA, EN_PROCESO,
        FINALIZADA y CERRADA) a partir de la lista recibida."""
        reporte: dict[str, int] = {estado.value: 0 for estado in EstadoOrden}
        for orden in ordenes:
            reporte[orden.estado.value] += 1
        return reporte
