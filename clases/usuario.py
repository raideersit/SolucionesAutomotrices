"""Clase Usuario: clase base de todos los usuarios del sistema.

Convención de visibilidad usada en todo el paquete (UML -> Python):
    +  público    -> nombre sin guion bajo        (ej. iniciarSesion)
    -  privado    -> doble guion bajo  __nombre   (ej. __contrasena)
    #  protegido  -> un guion bajo     _nombre    (ej. _estado)
    ~  paquete    -> un guion bajo     _nombre    (ej. _descontarStock)
Python no tiene visibilidad de paquete; se usa un guion bajo para indicar
que el miembro es de uso interno de las clases del paquete "clases".

Tipos UML -> Python: int -> int, String -> str, double -> float,
Date -> datetime.date, Time -> datetime.time, bool -> bool.
"""

from __future__ import annotations

from datetime import date
from typing import Optional


class Usuario:
    """Datos de identificación y acceso comunes a Cliente, Administrador,
    Recepcionista y Mecanico, que heredan de esta clase."""

    def __init__(self, idUsuario: int, nombre: str, apellido: str, rut: str,
                 correo: str, telefono: str, contrasena: str) -> None:
        """Crea un usuario. La cuenta parte en estado "ACTIVO" y con la
        fecha de creación del día; aún no registra accesos."""
        self.__idUsuario: int = idUsuario
        self.__nombre: str = nombre
        self.__apellido: str = apellido
        self.__rut: str = rut
        self.__correo: str = correo
        self.__telefono: str = telefono
        self.__contrasena: str = contrasena
        self.__ultimoAcceso: Optional[date] = None   # Date: None hasta el primer inicio de sesión
        self._estado: str = "ACTIVO"                 # protegido (#): lo usan las subclases
        self._fechaCreacion: date = date.today()     # protegido (#): lo usan las subclases

    # ------------------------------------------------------------------
    # Propiedades de solo lectura (getters). No son métodos del diagrama:
    # permiten leer datos privados sin exponer el atributo para escritura.
    # ------------------------------------------------------------------
    @property
    def idUsuario(self) -> int:
        """Devuelve el identificador del usuario."""
        return self.__idUsuario

    @property
    def nombreCompleto(self) -> str:
        """Devuelve el nombre y el apellido del usuario en un solo texto."""
        return f"{self.__nombre} {self.__apellido}"

    # ------------------------------------------------------------------
    # Métodos del diagrama
    # ------------------------------------------------------------------
    def iniciarSesion(self, correo: str, contrasena: str) -> bool:
        """Valida el correo y la contraseña. Si son correctos y la cuenta
        está activa, registra la fecha del acceso y devuelve True."""
        if self._estado != "ACTIVO":
            return False  # una cuenta inactiva no puede ingresar
        if correo == self.__correo and contrasena == self.__contrasena:
            self.__ultimoAcceso = date.today()
            return True
        return False

    def cerrarSesion(self) -> bool:
        """Cierra la sesión del usuario. Devuelve True para confirmar el cierre
        (el estado de la sesión lo controlará la interfaz en la siguiente etapa)."""
        print(f"Sesión cerrada: {self.nombreCompleto}")
        return True

    def cambiarContrasena(self, actual: str, nueva: str) -> bool:
        """Cambia la contraseña si la actual es correcta y la nueva tiene
        al menos 6 caracteres. Devuelve True si se realizó el cambio."""
        if actual != self.__contrasena or len(nueva) < 6:
            return False
        self.__contrasena = nueva
        return True
