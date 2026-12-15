"""Clase Repuesto: pieza del inventario del taller."""

from __future__ import annotations


class Repuesto:
    """Repuesto del inventario. Se usa en 0..* DetalleRepuesto y aparece
    en 0..* DetalleCotizacion."""

    def __init__(self, idRepuesto: int, codigo: str, nombre: str, descripcion: str,
                 marca: str, categoria: str, precio: float, stock: int,
                 stockMinimo: int, ubicacion: str, procedencia: str, condicion: str) -> None:
        """Crea un repuesto con su precio, stock actual y stock mínimo."""
        self.__idRepuesto: int = idRepuesto
        self.__codigo: str = codigo
        self.__nombre: str = nombre
        self.__descripcion: str = descripcion
        self.__marca: str = marca
        self.__categoria: str = categoria
        self.__precio: float = precio
        self.__stock: int = stock
        self.__stockMinimo: int = stockMinimo     # bajo este nivel se emite alerta
        self.__ubicacion: str = ubicacion         # ej. "Bodega A, estante 3"
        self.__procedencia: str = procedencia     # ej. "Nacional", "Importado"
        self.__condicion: str = condicion         # ej. "Nuevo", "Reacondicionado"

    # Propiedades de solo lectura (getters), no son métodos del diagrama.
    @property
    def nombre(self) -> str:
        """Devuelve el nombre del repuesto."""
        return self.__nombre

    @property
    def precio(self) -> float:
        """Devuelve el precio unitario del repuesto."""
        return self.__precio

    @property
    def stock(self) -> int:
        """Devuelve el stock disponible."""
        return self.__stock

    def verificarStock(self, cantidad: int = 1) -> bool:
        """Devuelve True si hay stock suficiente para la cantidad pedida."""
        return 0 < cantidad <= self.__stock

    def _descontarStock(self, cantidad: int) -> None:
        """Método de paquete (~): descuenta del stock los repuestos usados en
        una orden y revisa si queda bajo el mínimo. Lo usa OrdenTrabajo.
        Lanza ValueError si la cantidad no es válida o supera el stock."""
        if not self.verificarStock(cantidad):
            raise ValueError(f"Stock insuficiente de {self.__nombre}.")
        self.__stock -= cantidad
        self.alertarStockBajo()

    def _reponerStock(self, cantidad: int) -> None:
        """Método de paquete (~): suma unidades al stock. Lo usa
        Administrador.gestionarInventario. Lanza ValueError si cantidad <= 0."""
        if cantidad <= 0:
            raise ValueError("La cantidad a reponer debe ser mayor a 0.")
        self.__stock += cantidad

    def alertarStockBajo(self) -> bool:
        """Muestra una alerta y devuelve True si el stock está en el mínimo
        o por debajo; en otro caso devuelve False."""
        if self.__stock <= self.__stockMinimo:
            print(f"ALERTA: stock bajo de {self.__nombre} "
                  f"({self.__stock} unidades, mínimo {self.__stockMinimo}).")
            return True
        return False
