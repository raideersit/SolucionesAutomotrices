"""Clase Mecanico: ejecuta los trabajos y reporta su avance."""

from __future__ import annotations

from typing import TYPE_CHECKING

from .usuario import Usuario

if TYPE_CHECKING:  # solo para las anotaciones de tipo
    from .estado_orden import EstadoOrden
    from .orden_trabajo import OrdenTrabajo


class Mecanico(Usuario):
    """Mecánico del taller. Hereda de Usuario y atiende 0..* órdenes de trabajo."""

    def __init__(self, idUsuario: int, nombre: str, apellido: str, rut: str,
                 correo: str, telefono: str, contrasena: str, especialidad: str) -> None:
        """Crea un mecánico con sus datos personales y su especialidad."""
        super().__init__(idUsuario, nombre, apellido, rut, correo, telefono, contrasena)
        self.__especialidad: str = especialidad
        # Asociación "atiende" (Mecanico 1 --> 0..* OrdenTrabajo).
        # La actualiza OrdenTrabajo.asignarMecanico().
        self._ordenes: list[OrdenTrabajo] = []

    def actualizarEstadoOrden(self, orden: OrdenTrabajo, nuevoEstado: EstadoOrden) -> bool:
        """Cambia el estado de una orden asignada a este mecánico.
        Devuelve False si la orden no es suya o si el cambio no es válido."""
        if orden not in self._ordenes:
            return False
        return orden.actualizarEstado(nuevoEstado)

    def registrarTrabajo(self, orden: OrdenTrabajo, diagnostico: str,
                         costoManoObra: float) -> bool:
        """Registra en una orden asignada el diagnóstico y el costo de la
        mano de obra. Devuelve False si la orden no está asignada a este mecánico."""
        if orden not in self._ordenes:
            return False
        orden.diagnostico = diagnostico
        orden.costoManoObra = costoManoObra
        return True
