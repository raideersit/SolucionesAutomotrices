"""Clase OrdenTrabajo: trabajo efectivo que se realiza sobre un vehículo."""

from __future__ import annotations

from datetime import date
from typing import TYPE_CHECKING, Optional

from .detalle_repuesto import DetalleRepuesto
from .estado_cotizacion import EstadoCotizacion
from .estado_orden import EstadoOrden

if TYPE_CHECKING:  # solo para las anotaciones de tipo
    from .cotizacion import Cotizacion
    from .factura import Factura
    from .mecanico import Mecanico
    from .repuesto import Repuesto
    from .vehiculo import Vehiculo

# Cambios de estado permitidos con actualizarEstado(). El paso a CERRADA
# solo se hace con cerrar(), porque exige que la orden esté facturada.
_TRANSICIONES: dict[EstadoOrden, EstadoOrden] = {
    EstadoOrden.ABIERTA: EstadoOrden.EN_PROCESO,
    EstadoOrden.EN_PROCESO: EstadoOrden.FINALIZADA,
}


class OrdenTrabajo:
    """Orden de trabajo. Se relaciona con 1 Vehiculo y 1 Mecanico, contiene
    0..* DetalleRepuesto (composición), nace de 0..1 Cotizacion y se factura
    en 0..1 Factura."""

    def __init__(self, idOrden: int, vehiculo: Vehiculo, fechaEntregaEstimada: date,
                 cotizacion: Optional[Cotizacion] = None, observaciones: str = "") -> None:
        """Crea la orden para un vehículo. Su estado es None hasta llamar a abrir()."""
        self.__idOrden: int = idOrden
        self.__diagnostico: str = ""
        self.__estado: Optional[EstadoOrden] = None     # EstadoOrden; None = aún sin abrir
        self.__fechaIngreso: Optional[date] = None      # Date: se fija al abrir la orden
        self.__fechaEntregaEstimada: date = fechaEntregaEstimada
        self.__fechaCierre: Optional[date] = None       # Date: se fija al cerrar la orden
        self.__kilometrajeIngreso: int = 0
        self.__observaciones: str = observaciones
        self.__costoManoObra: float = 0.0
        self.__costoRepuestos: float = 0.0
        # Relaciones (un guion bajo: las usan otras clases del paquete).
        self._vehiculo: Vehiculo = vehiculo                  # 1 Vehiculo
        self._mecanico: Optional[Mecanico] = None            # 1 Mecanico (se asigna después)
        self._cotizacion: Optional[Cotizacion] = cotizacion  # nace de 0..1 Cotizacion
        self._detalles: list[DetalleRepuesto] = []           # composición 0..* DetalleRepuesto
        self._factura: Optional[Factura] = None              # se factura en 0..1 Factura

    # ------------------------------------------------------------------
    # Propiedades (getters/setters). No son métodos del diagrama: dan acceso
    # controlado a atributos privados que otras clases necesitan leer o escribir.
    # ------------------------------------------------------------------
    @property
    def idOrden(self) -> int:
        """Devuelve el identificador de la orden."""
        return self.__idOrden

    @property
    def estado(self) -> Optional[EstadoOrden]:
        """Devuelve el estado actual de la orden."""
        return self.__estado

    @property
    def diagnostico(self) -> str:
        """Devuelve el diagnóstico registrado por el mecánico."""
        return self.__diagnostico

    @diagnostico.setter
    def diagnostico(self, valor: str) -> None:
        """Guarda el diagnóstico (lo usa Mecanico.registrarTrabajo)."""
        self.__diagnostico = valor

    @property
    def costoManoObra(self) -> float:
        """Devuelve el costo de la mano de obra."""
        return self.__costoManoObra

    @costoManoObra.setter
    def costoManoObra(self, valor: float) -> None:
        """Guarda el costo de la mano de obra; no acepta valores negativos."""
        if valor < 0:
            raise ValueError("El costo de mano de obra no puede ser negativo.")
        self.__costoManoObra = valor

    @property
    def costoRepuestos(self) -> float:
        """Devuelve la suma de los repuestos usados en la orden."""
        return self.__costoRepuestos

    # ------------------------------------------------------------------
    # Métodos del diagrama
    # ------------------------------------------------------------------
    def abrir(self) -> bool:
        """Abre la orden: si nace de una cotización, esta debe estar APROBADA,
        no haber originado otra orden y ser del mismo vehículo. Registra la
        fecha y el kilometraje de ingreso y agrega la orden al historial del
        vehículo. Devuelve True si se abrió."""
        if self.__estado is not None:
            return False
        if self._cotizacion is not None:
            if self._cotizacion.estado != EstadoCotizacion.APROBADA:
                return False
            if self._cotizacion._orden is not None:
                return False  # la cotización ya originó una orden (0..1)
            if self._cotizacion._cita._vehiculo is not self._vehiculo:
                return False
            self._cotizacion._orden = self
        self.__estado = EstadoOrden.ABIERTA
        self.__fechaIngreso = date.today()
        self.__kilometrajeIngreso = self._vehiculo.kilometraje
        self._vehiculo._ordenes.append(self)
        return True

    def asignarMecanico(self, mecanico: Mecanico) -> bool:
        """Asigna (o reasigna) el mecánico responsable de una orden abierta o
        en proceso, y actualiza la lista de órdenes de cada mecánico."""
        if self.__estado not in (EstadoOrden.ABIERTA, EstadoOrden.EN_PROCESO):
            return False
        if self._mecanico is not None:
            self._mecanico._ordenes.remove(self)
        self._mecanico = mecanico
        mecanico._ordenes.append(self)
        return True

    def agregarRepuesto(self, repuesto: Repuesto, cantidad: int, numeroSerie: str = "",
                        garantiaDias: int = 0, descuento: float = 0.0) -> Optional[DetalleRepuesto]:
        """Registra un repuesto usado en la orden: verifica el stock, crea el
        DetalleRepuesto (composición), descuenta el stock y recalcula el costo
        de repuestos. Devuelve el detalle, o None si no hay stock suficiente."""
        if self.__estado not in (EstadoOrden.ABIERTA, EstadoOrden.EN_PROCESO):
            return None
        if not repuesto.verificarStock(cantidad):
            return None
        idDetalle = len(self._detalles) + 1
        detalle = DetalleRepuesto(idDetalle, cantidad, repuesto.precio, repuesto,
                                  descuento, numeroSerie, garantiaDias)
        repuesto._descontarStock(cantidad)   # método de paquete (~) de Repuesto
        self._detalles.append(detalle)
        self.__costoRepuestos = sum(d._calcularSubtotal() for d in self._detalles)
        return detalle

    def actualizarEstado(self, nuevoEstado: EstadoOrden) -> bool:
        """Avanza la orden de ABIERTA a EN_PROCESO (exige mecánico asignado) o
        de EN_PROCESO a FINALIZADA (exige diagnóstico). Devuelve True si cambió."""
        if self.__estado is None or _TRANSICIONES.get(self.__estado) != nuevoEstado:
            return False
        if nuevoEstado == EstadoOrden.EN_PROCESO and self._mecanico is None:
            return False
        if nuevoEstado == EstadoOrden.FINALIZADA and not self.__diagnostico:
            return False
        self.__estado = nuevoEstado
        return True

    def cerrar(self) -> bool:
        """Cierra una orden FINALIZADA que ya tiene factura, y registra la
        fecha de cierre. Devuelve True si se cerró."""
        if self.__estado != EstadoOrden.FINALIZADA or self._factura is None:
            return False
        self.__estado = EstadoOrden.CERRADA
        self.__fechaCierre = date.today()
        return True
