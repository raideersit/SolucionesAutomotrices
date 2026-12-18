# Soluciones Automotrices — código Python del diagrama de clases

Sistema de gestión para taller automotriz (Programación Orientada a Objetos, Universidad de Los Lagos).

## // Cómo ejecutar //

Requisito: **Python 3.9 o superior**. No hay que instalar librerías.

**1. Descargar el proyecto** (o usar *Code → Download ZIP* en GitHub y descomprimirlo):

```bash
git clone https://github.com/raideersit/SolucionesAutomotrices.git
cd SolucionesAutomotrices
```

**2. Abrir la interfaz gráfica (2 ventanas):**

```bash
python3 app.py
```

**3. Ver el flujo completo en la consola (de la cita a la factura):**

```bash
python3 main.py
```

> En **Windows** se usa `python` en vez de `python3` (por ejemplo, `python app.py`).

### Cuentas de prueba

| Correo | Contraseña | Rol | Qué ve |
|---|---|---|---|
| admin@taller.cl | admin123 | Administrador (Alvaro Uribe) | Clientes y vehículos, Citas e Inventario (puede reponer stock) |
| recepcion@taller.cl | recep123 | Recepcionista (Kevin Márquez) | Clientes y vehículos, y Citas (agendar, confirmar, cancelar) |
| mecanico@taller.cl | meca123 | Mecánico (Benjamín Roa) | Inventario en solo lectura |

Los clientes de ejemplo son Joaquín Soto, Leonardo Meza y Lucas Zúñiga, cada uno con un vehículo.

### Probar el proceso desde cero

1. Entrar como recepcionista o administrador.
2. Pestaña **Clientes y vehículos** → paso 1: escribir los datos de un cliente nuevo y pulsar *Registrar cliente*.
3. Paso 2: el cliente nuevo queda elegido como dueño; escribir los datos del vehículo y pulsar *Registrar vehículo*.
4. Pestaña **Citas**: el vehículo nuevo ya aparece elegido; completar fecha, hora y motivo y pulsar *Agendar cita*.

Si `app.py` indica que falta `tkinter`: en Fedora se instala con `sudo dnf install python3-tkinter`
y en Ubuntu con `sudo apt install python3-tk` (en Windows y macOS viene incluido con Python).

La interfaz usa un estilo clásico de Windows 9x hecho con Tkinter (tema `alt` de ttk,
paleta gris plata, bordes en relieve, selección azul marino y fuente MS Sans Serif o la
más parecida instalada), sin animaciones ni transparencias.

## Estructura

```
SolucionesAutomotrices/
├── main.py                 # demostración en consola del flujo completo (cita → factura)
├── app.py                  # interfaz gráfica: 2 ventanas (Tkinter)
├── interfaz/               # ventanas; solo usan métodos públicos de las clases
│   ├── ventana_login.py    # ventana 1: inicio de sesión
│   ├── ventana_principal.py# ventana 2: panel del taller (pestañas según rol)
│   ├── datos_demo.py       # usuarios, vehículos y repuestos de ejemplo
│   └── estilos.py          # colores y estilos
└── clases/                 # una clase por archivo
    ├── __init__.py         # reúne las importaciones del paquete
    ├── usuario.py          # clase base
    ├── cliente.py          # hereda de Usuario
    ├── administrador.py    # hereda de Usuario
    ├── recepcionista.py    # hereda de Usuario
    ├── mecanico.py         # hereda de Usuario
    ├── vehiculo.py
    ├── cita.py
    ├── cotizacion.py
    ├── detalle_cotizacion.py
    ├── orden_trabajo.py
    ├── detalle_repuesto.py
    ├── repuesto.py
    ├── factura.py
    ├── estado_cita.py          # enumeración
    ├── estado_cotizacion.py    # enumeración
    ├── estado_orden.py         # enumeración
    ├── estado_factura.py       # enumeración
    └── tipo_item.py            # enumeración
```

## Del diagrama UML a Python

| UML | Python | Ejemplo |
|---|---|---|
| `+` público | sin guion bajo | `iniciarSesion()` |
| `-` privado | doble guion bajo | `self.__contrasena` |
| `#` protegido | un guion bajo | `self._estado` |
| `~` paquete | un guion bajo | `_descontarStock()` |

Python no tiene visibilidad de paquete. Por eso `~` se escribe con un guion bajo:
indica que solo deben usarlo las clases del paquete `clases`.

| Tipo UML | Tipo Python |
|---|---|
| int | `int` |
| String | `str` |
| double | `float` |
| Date | `datetime.date` |
| Time | `datetime.time` |
| bool | `bool` |
| enumeraciones | clases que heredan de `enum.Enum` |

Los nombres de atributos y métodos son los mismos del diagrama (en camelCase),
para que se puedan comparar uno a uno.

## Decisiones de implementación

- **Herencia:** `Cliente`, `Administrador`, `Recepcionista` y `Mecanico` heredan de `Usuario` con `super().__init__(...)`.
- **Asociaciones:** se guardan como referencias (por ejemplo, `Vehiculo._cliente` o `Cliente._vehiculos`). Llevan un guion bajo porque las actualizan otras clases del paquete.
- **Composición:** `Cotizacion.agregarDetalle()` crea los `DetalleCotizacion` y `OrdenTrabajo.agregarRepuesto()` crea los `DetalleRepuesto`. Los detalles nunca se crean fuera de su "dueño".
- **Propiedades (`@property`):** algunas clases exponen getters de solo lectura (por ejemplo, `Repuesto.stock`) para que otras clases lean un dato privado sin poder modificarlo. No son métodos del diagrama.
- **Estados:** las citas, órdenes y facturas parten con estado `None` y lo toman al llamar a `agendar()`, `abrir()` o `generar()`. Las transiciones inválidas devuelven `False`.
