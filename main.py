"""Demostración del flujo completo del taller: de la cita a la factura.

Ejecutar desde esta carpeta con:  python main.py
"""

from datetime import date, time, timedelta

from clases import (Administrador, Cliente, EstadoOrden, Factura, Mecanico,
                    OrdenTrabajo, Recepcionista, Repuesto, TipoItem, Vehiculo)


def titulo(texto: str) -> None:
    """Imprime un título para separar cada paso de la demostración."""
    print(f"\n=== {texto} ===")


def main() -> None:
    """Ejecuta paso a paso el flujo de atención de un taller automotriz."""
    titulo("1. Usuarios del sistema")
    admin = Administrador(1, "Alvaro", "Uribe", "11.111.111-1", "admin@taller.cl",
                          "+56911111111", "admin123", "Jefe de taller")
    recep = Recepcionista(2, "Kevin", "Márquez", "22.222.222-2", "recepcion@taller.cl",
                          "+56922222222", "recep123", "Mañana")
    meca = Mecanico(3, "Benjamín", "Roa", "33.333.333-3", "mecanico@taller.cl",
                    "+56933333333", "meca123", "Motor")
    cliente = Cliente(4, "Joaquín", "Soto", "44.444.444-4", "joaquin@correo.cl",
                      "+56944444444", "cliente123", "Av. Alemania 123, Osorno")
    print("Recepcionista inicia sesión:", recep.iniciarSesion("recepcion@taller.cl", "recep123"))
    print("Cliente registrado:", recep.registrarCliente(cliente))

    titulo("2. Vehículo del cliente")
    auto = Vehiculo(1, "ABCD12", "Toyota", "Yaris", 2019, "Rojo", "Sedán", 85000,
                    "MTR-001", "CHS-001", cliente)
    print("Vehículo registrado:", auto.registrar(), "| patente", auto.patente)

    titulo("3. Citas")
    manana = date.today() + timedelta(days=1)
    cita = recep.agendarCita(1, auto, manana, time(10, 0), "Mantención 90.000 km",
                             "Mantención", 60, "Teléfono")
    print("Cita 1 agendada:", cita.estado.value)
    choque = recep.agendarCita(2, auto, manana, time(10, 30), "Revisión de frenos",
                               "Diagnóstico", 30, "Presencial")
    print("Cita 2 a las 10:30 (se cruza con la 1):", "rechazada" if choque is None else "agendada")
    cita.agendar()  # segunda llamada: el cliente confirma
    print("Cita 1 tras confirmar:", cita.estado.value)

    titulo("4. Cotización")
    aceite = Repuesto(1, "R-001", "Aceite 5W30 4L", "Aceite sintético", "Castrol",
                      "Lubricantes", 32000, 5, 2, "Bodega A", "Importado", "Nuevo")
    filtro = Repuesto(2, "R-002", "Filtro de aceite", "Filtro para motor 1.5", "Bosch",
                      "Filtros", 8500, 3, 2, "Bodega A", "Importado", "Nuevo")
    cotizacion = recep.emitirCotizacion(cita, 1, "COT-0001", manana + timedelta(days=15))
    cotizacion.agregarDetalle("Cambio de aceite y filtro", TipoItem.SERVICIO, 1, 25000)
    cotizacion.agregarDetalle("Aceite 5W30 4L", TipoItem.REPUESTO, 1, 32000, aceite)
    cotizacion.agregarDetalle("Filtro de aceite", TipoItem.REPUESTO, 2, 8500, filtro)
    print(f"Total cotizado (con IVA): ${cotizacion.total:,.0f}")
    print("Cotización aprobada:", cotizacion.aprobar(), "|", cotizacion.estado.value)

    titulo("5. Orden de trabajo")
    orden = OrdenTrabajo(1, auto, manana + timedelta(days=1), cotizacion)
    print("Orden abierta:", orden.abrir(), "|", orden.estado.value)
    print("Mecánico asignado:", orden.asignarMecanico(meca))
    print("En proceso:", meca.actualizarEstadoOrden(orden, EstadoOrden.EN_PROCESO))
    orden.agregarRepuesto(aceite, 1)
    orden.agregarRepuesto(filtro, 2)  # deja el filtro bajo el mínimo: muestra alerta
    print(f"Costo de repuestos: ${orden.costoRepuestos:,.0f} | stock filtro: {filtro.stock}")
    meca.registrarTrabajo(orden, "Aceite degradado y filtro saturado", 25000)
    print("Finalizada:", meca.actualizarEstadoOrden(orden, EstadoOrden.FINALIZADA))

    titulo("6. Facturación")
    factura = Factura(1, "F-0001", orden)
    print("Factura generada:", factura.generar(), f"| total ${factura.total:,.0f}")
    print("Pago registrado:", factura.registrarPago("Débito"), "|", factura.estado.value)
    print("Orden cerrada:", orden.cerrar(), "|", orden.estado.value)

    titulo("7. Consultas y administración")
    print("Historial del cliente:", [o.idOrden for o in cliente.consultarHistorial()])
    print("Estado de la orden 1 según el cliente:", cliente.consultarEstadoOrden(1).value)
    print("Reporte de órdenes:", admin.consultarReportes([orden]))
    admin.gestionarInventario(filtro, 10)
    print("Stock del filtro tras reponer:", filtro.stock)
    print("Kilometraje menor al actual aceptado:", auto.actualizarKilometraje(80000))
    admin.gestionarUsuarios(meca, activar=False)
    print("Mecánico desactivado puede ingresar:", meca.iniciarSesion("mecanico@taller.cl", "meca123"))


if __name__ == "__main__":
    main()
