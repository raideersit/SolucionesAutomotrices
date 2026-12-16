"""Datos de demostración para la interfaz: usuarios, vehículos, repuestos y una cita.

Las ventanas solo leen datos públicos de las clases. Por eso, junto a cada
objeto se guarda el texto que se muestra en pantalla (por ejemplo, la
descripción del vehículo), armado con los mismos valores usados al crearlo.
"""

from __future__ import annotations

from datetime import date, time, timedelta

from clases import (Administrador, Cliente, Mecanico, Recepcionista, Repuesto,
                    Usuario, Vehiculo)


def formatoPesos(monto: float) -> str:
    """Devuelve un monto con formato chileno, por ejemplo 88060 -> "$88.060"."""
    return "$" + f"{monto:,.0f}".replace(",", ".")


def crearDatosDemo() -> dict:
    """Crea los objetos de ejemplo y los devuelve en un diccionario con las
    claves: usuarios, recepcionista, clientes, vehiculos, repuestos y citas."""
    admin = Administrador(1, "Alvaro", "Uribe", "11.111.111-1", "admin@taller.cl",
                          "+56911111111", "admin123", "Jefe de taller")
    # Integrantes del grupo como usuarios de prueba (Alvaro Uribe es el administrador).
    recep = Recepcionista(2, "Kevin", "Márquez", "22.222.222-2", "recepcion@taller.cl",
                          "+56922222222", "recep123", "Mañana")
    meca = Mecanico(3, "Benjamín", "Roa", "33.333.333-3", "mecanico@taller.cl",
                    "+56933333333", "meca123", "Motor")
    joaquin = Cliente(4, "Joaquín", "Soto", "44.444.444-4", "joaquin@correo.cl",
                      "+56944444444", "cliente123", "Av. Alemania 123, Osorno")
    leonardo = Cliente(5, "Leonardo", "Meza", "55.555.555-5", "leonardo@correo.cl",
                       "+56955555555", "cliente123", "Los Carrera 456, Osorno")
    lucas = Cliente(6, "Lucas", "Zúñiga", "66.666.666-6", "lucas@correo.cl",
                    "+56966666666", "cliente123", "Bulnes 789, Osorno")
    for cliente in (joaquin, leonardo, lucas):
        recep.registrarCliente(cliente)
    usuarios: list[Usuario] = [admin, recep, meca, joaquin, leonardo, lucas]
    # Clientes con el texto que se muestra en las listas (nombre · RUT).
    clientes: list[tuple[Cliente, str]] = [
        (joaquin, "Joaquín Soto · 44.444.444-4"),
        (leonardo, "Leonardo Meza · 55.555.555-5"),
        (lucas, "Lucas Zúñiga · 66.666.666-6"),
    ]

    # (id, patente, marca, modelo, año, color, tipo, km, motor, chasis, dueño)
    filasVehiculos = [
        (1, "ABCD12", "Toyota", "Yaris", 2019, "Rojo", "Sedán", 85000, "MTR-001", "CHS-001", joaquin),
        (2, "EFGH34", "Kia", "Rio", 2021, "Blanco", "Hatchback", 40000, "MTR-002", "CHS-002", leonardo),
        (3, "JKLM56", "Chevrolet", "Sail", 2018, "Gris", "Sedán", 120000, "MTR-003", "CHS-003", lucas),
    ]
    vehiculos: list[tuple[Vehiculo, str]] = []
    for fila in filasVehiculos:
        vehiculo = Vehiculo(*fila)
        vehiculo.registrar()
        descripcion = f"{fila[1]} · {fila[2]} {fila[3]} {fila[4]} · {fila[10].nombreCompleto}"
        vehiculos.append((vehiculo, descripcion))

    # (id, código, nombre, descripción, marca, categoría, precio, stock, mínimo, ubicación, procedencia, condición)
    filasRepuestos = [
        (1, "R-001", "Aceite 5W30 4L", "Aceite sintético", "Castrol", "Lubricantes", 32000, 5, 2, "Bodega A", "Importado", "Nuevo"),
        (2, "R-002", "Filtro de aceite", "Filtro motor 1.5", "Bosch", "Filtros", 8500, 3, 2, "Bodega A", "Importado", "Nuevo"),
        (3, "R-003", "Pastillas de freno", "Juego delantero", "Brembo", "Frenos", 28000, 1, 2, "Bodega B", "Importado", "Nuevo"),
        (4, "R-004", "Bujía", "Bujía de iridio", "NGK", "Encendido", 6500, 12, 4, "Bodega B", "Importado", "Nuevo"),
        (5, "R-005", "Batería 12V 45Ah", "Batería libre de mantención", "Bosch", "Eléctrico", 74000, 2, 1, "Bodega C", "Nacional", "Nuevo"),
    ]
    repuestos: list[tuple[Repuesto, str]] = [(Repuesto(*fila), fila[1]) for fila in filasRepuestos]

    # Una cita ya agendada para que la agenda no parta vacía.
    manana = date.today() + timedelta(days=1)
    citaInicial = recep.agendarCita(1, vehiculos[0][0], manana, time(10, 0),
                                    "Mantención 90.000 km", "Mantención", 60, "Teléfono")
    citas = [{"cita": citaInicial, "patente": "ABCD12", "fecha": manana, "hora": time(10, 0),
              "duracion": 60, "motivo": "Mantención 90.000 km"}]

    return {"usuarios": usuarios, "recepcionista": recep, "clientes": clientes,
            "vehiculos": vehiculos, "repuestos": repuestos, "citas": citas}
