# Guía para defender el código — Soluciones Automotrices

La pauta da **25 puntos** a que *todos* expliquen el código y **10** a la asistencia.
La profesora puede preguntarle a cualquiera sobre cualquier parte, así que:

1. Todos leen las secciones 1, 2 y 5 (conceptos generales y preguntas probables).
2. Cada uno domina a fondo los archivos de la sección 3 que le tocan.
3. Antes de la revisión, ejecuten `python main.py` y prueben la sección 4 en sus computadores.

---

## 1. El sistema en 30 segundos

> "Modelamos un taller automotriz. Un **Usuario** es la clase base de cuatro roles:
> Cliente, Administrador, Recepcionista y Mecánico. El flujo es:
> el recepcionista **agenda una Cita** para un **Vehículo**, emite una **Cotización**
> con sus ítems; si el cliente la aprueba, se abre una **OrdenTrabajo**, el mecánico
> usa **Repuestos** (que descuentan stock) y, al finalizar, se genera la **Factura**.
> Los estados de cada etapa son **enumeraciones**, y cada clase solo permite
> pasar a la siguiente etapa si se cumplen las reglas."

Para mostrarlo funcionando: `python main.py` (recorre todo el flujo y muestra
una cita rechazada por choque de horario y una alerta de stock bajo).

---

## 2. Conceptos de POO y dónde están en el código

| Concepto | Dónde mostrarlo | Qué decir |
|---|---|---|
| **Clase y objeto** | cualquier archivo de `clases/` | La clase es el molde; `Repuesto(1, "R-001", ...)` crea un objeto. |
| **Constructor** | `def __init__` de cada clase | Inicializa los atributos del objeto al crearlo. |
| **Herencia** | `class Cliente(Usuario)` y `super().__init__(...)` en `cliente.py` línea 23 | Cliente hereda los 10 atributos y 3 métodos de Usuario; `super()` ejecuta el constructor del padre. |
| **Privado (`-`)** | `self.__contrasena` en `usuario.py` | Doble guion bajo: no se puede leer desde fuera de la clase. |
| **Protegido (`#`)** | `self._estado` en `usuario.py`; lo usan `cliente.py` línea 35 y `administrador.py` línea 27 | Un guion bajo: lo usan las subclases de Usuario. |
| **Paquete (`~`)** | `_descontarStock` en `repuesto.py` línea 47 | Python no tiene visibilidad de paquete; usamos un guion bajo y solo lo llaman clases del paquete (`OrdenTrabajo`). |
| **Público (`+`)** | `iniciarSesion`, `agendar`, `generar`... | Sin guion bajo: cualquiera lo puede usar. |
| **Encapsulamiento** | `@property` (ej. `Repuesto.stock`) | Se puede *leer* el stock, pero solo se *modifica* con métodos que validan. |
| **Asociación** | `self._cliente`, `self._vehiculos` en `vehiculo.py` y `cliente.py` | Cada objeto guarda una referencia al otro; los dos existen por separado. |
| **Composición** | `agregarDetalle` en `cotizacion.py` línea 58; `agregarRepuesto` en `orden_trabajo.py` línea 128 | El detalle **se crea dentro** del método del dueño; no existe fuera de su cotización u orden. |
| **Multiplicidad** | listas y `Optional` | `0..*` es una lista (`list[Cita]`), `0..1` es `Optional[...]` (puede ser `None`) y `1` es un parámetro obligatorio del constructor. |
| **Enumeraciones** | `estado_*.py`, `tipo_item.py` | Heredan de `Enum`: el estado solo puede tomar los valores definidos. |
| **Tipos de datos** | anotaciones `: int`, `: str`, `: float`, `: date` | String → `str`, double → `float`, Date → `date`, Time → `time`. |

---

## 3. Reparto sugerido (cada uno domina sus archivos)

| Integrante | Archivos | Lo que debe saber explicar |
|---|---|---|
| Álvaro Uribe | `usuario.py`, `__init__.py`, estructura | La convención de visibilidad (docstring de `usuario.py`), la herencia y `super()`, `iniciarSesion` y `cambiarContrasena`. |
| Kevin Márquez | `cliente.py`, `vehiculo.py` | `Vehiculo.registrar()` agrega el auto a `cliente._vehiculos`; `consultarHistorial()` junta las órdenes de todos sus vehículos; por qué el kilometraje no puede bajar. |
| Benjamín Roa | `recepcionista.py`, `cita.py` | `agendarCita` crea la Cita y llama a `agendar()`; cómo `validarDisponibilidad()` (línea 93) detecta el cruce de horarios; por qué una segunda llamada a `agendar()` confirma la cita. |
| Joaquín Soto | `cotizacion.py`, `detalle_cotizacion.py` | Composición en `agregarDetalle`; `calcularTotal()` (IVA solo de ítems afectos); por qué no se aprueba sin ítems (1..*) ni vencida. |
| Leonardo Meza | `orden_trabajo.py`, `detalle_repuesto.py`, `mecanico.py` | Condiciones de `abrir()`; la tabla `_TRANSICIONES` (línea 21) y las reglas de `actualizarEstado()`; cómo `agregarRepuesto` descuenta stock. |
| Lucas Zúñiga | `repuesto.py`, `factura.py`, `administrador.py`, enumeraciones | Métodos `~` de Repuesto; alerta de stock bajo; `generar()` exige orden FINALIZADA; `consultarReportes()` cuenta órdenes por estado. |

---

## 4. Demostraciones en vivo (por si piden "muéstrenlo")

Abran una consola de Python **desde la carpeta del proyecto** (`python`) y peguen:

```python
from clases import *
p = Repuesto(1, "R-1", "Filtro", "d", "Bosch", "Filtros", 8500, 3, 2, "A", "Nac", "Nuevo")
```

**Encapsulamiento (privado):**
```python
p.__stock            # AttributeError: no se puede leer un atributo privado desde fuera
p.stock              # 3 -> la propiedad permite leerlo
p.stock = 100        # AttributeError: la propiedad es de solo lectura
p._Repuesto__stock   # 3 -> "name mangling": Python solo renombra el atributo
```
Explicación: Python no tiene privado "real". `__stock` se renombra internamente
a `_Repuesto__stock`; es una convención fuerte, no un bloqueo absoluto.

**Herencia:**
```python
c = Cliente(1, "Ana", "Rojas", "1-9", "ana@x.cl", "+569", "clave123", "Osorno")
isinstance(c, Usuario)                     # True
[k.__name__ for k in Cliente.__mro__]      # ['Cliente', 'Usuario', 'object']
c.iniciarSesion("ana@x.cl", "clave123")    # True -> método heredado de Usuario
```

**Enumeración:**
```python
EstadoOrden.FINALIZADA.value     # 'FINALIZADA'
EstadoOrden("PAGADA")            # ValueError: no es un estado válido de una orden
```

**Interfaz gráfica (2 ventanas):** `python app.py`

1. Ingresar mal la contraseña → "Correo o contraseña incorrectos" (lo decide `Usuario.iniciarSesion()`).
2. Entrar como `recepcion@taller.cl / recep123` → aparecen **Clientes y vehículos** y **Citas**.
   En **Clientes y vehículos**, registrar un cliente nuevo (`Recepcionista.registrarCliente()`) y luego su
   vehículo (`Vehiculo.registrar()`, que rechaza un año menor a 1900). El vehículo nuevo queda elegido
   en la pestaña Citas, listo para agendarle una cita: es el proceso completo desde cero.
3. Agendar una cita a las **10:30** del día siguiente → se rechaza, porque se cruza con la de 10:00 (`Cita.validarDisponibilidad()`).
4. Agendarla a las **11:00** → aparece en la agenda como AGENDADA. Seleccionarla y pulsar **Confirmar** → queda CONFIRMADA. Pulsar **Cancelar** en otra → queda CANCELADA y su horario se libera.
5. **Cerrar sesión** (`Usuario.cerrarSesion()`) y entrar como `admin@taller.cl / admin123` → aparecen además **Inventario**. Las pastillas de freno salen en rojo (`Repuesto.alertarStockBajo()`); al reponer stock (`Administrador.gestionarInventario()`) la alerta desaparece.
6. Entrar como `mecanico@taller.cl / meca123` → solo **Inventario**, sin botón para reponer: es el **control de acceso por rol**.

Qué decir de la interfaz: está en la carpeta `interfaz/`, separada de `clases/`. Las ventanas no
contienen reglas de negocio: solo leen el formulario y llaman a los métodos públicos de las clases. Por
eso las validaciones (choque de horario, stock, credenciales) son las mismas que en `main.py`.

---

## 5. Preguntas probables y cómo responderlas

**¿Por qué usaron `__` para privado y `_` para protegido?**
Es la convención de Python. Con `__`, Python renombra el atributo (*name mangling*) y no se puede usar
desde fuera ni desde las subclases. Con `_`, el atributo se puede usar, pero indica "uso interno":
lo usamos para `#` (lo leen las subclases) y para `~`.

**¿Python tiene visibilidad de paquete (`~`)?**
No. Lo representamos con un guion bajo y un comentario. Solo lo llaman clases del paquete `clases`:
`OrdenTrabajo` llama a `repuesto._descontarStock()` y `Administrador` llama a `repuesto._reponerStock()`.

**¿Por qué `_estado` de Usuario es protegido y no privado?**
Porque las subclases lo necesitan: `Cliente.registrar()` lo deja en "ACTIVO" y
`Administrador.gestionarUsuarios()` activa o desactiva cuentas. Si fuera `__estado`, Python lo renombraría
a `_Usuario__estado` y las subclases no podrían usarlo.

**¿Qué hace `super().__init__(...)`?**
Llama al constructor de `Usuario` para inicializar los datos heredados (id, nombre, rut, etc.).
Después, la subclase agrega lo suyo (por ejemplo, `direccion` en Cliente).

**¿Cómo se ven las relaciones en el código?**
Como atributos que guardan referencias a otros objetos: `Vehiculo._cliente` (1),
`Cliente._vehiculos` (lista, 0..*), `Cita._cotizacion` (`Optional`, 0..1).

**¿Cuál es la diferencia entre composición y asociación en el código?**
En la composición, el dueño **crea** la parte dentro de su método (`Cotizacion.agregarDetalle` crea el
`DetalleCotizacion`), y la parte no existe sin él. En la asociación, los objetos se crean por separado y
solo se enlazan (el Vehículo existe aunque no tenga citas).

**¿Qué son los `@property` si no están en el diagrama?**
Son *getters*: permiten leer un atributo privado sin exponerlo para escritura, lo que refuerza el
encapsulamiento. No agregan comportamiento nuevo. Por ejemplo, `OrdenTrabajo` necesita el precio de un
repuesto (`repuesto.precio`), pero no debe poder cambiarlo.

**¿Por qué existen `from __future__ import annotations` y `if TYPE_CHECKING:`?**
Las clases se referencian entre sí (Cita conoce a Vehiculo y Vehiculo conoce a Cita). Importarlas
mutuamente provocaría un error de importación circular. Con `TYPE_CHECKING`, esas importaciones solo se
usan para las anotaciones de tipo y no se ejecutan.

**¿Cómo evitan las citas duplicadas?**
`Cita.validarDisponibilidad()` calcula el inicio y el fin de la cita con su `duracionEstimada` y la compara
con las citas activas de la agenda del recepcionista. Dos citas chocan si
`inicio < finOtra` y `inicioOtra < fin`. También rechaza horarios en el pasado.

**¿Por qué `validarDisponibilidad` puede leer `otra.__fecha` si es privado?**
Porque el código está dentro de la clase Cita: un objeto puede leer los atributos privados de otro objeto
de la **misma clase**.

**¿Cómo se calculan los totales?**
En la cotización: subtotal = suma de los ítems; IVA = 19 % de los ítems con `aplicaIva`;
total = subtotal − descuento + IVA. En la factura: subtotal = mano de obra + repuestos de la orden;
total = subtotal + 19 % de IVA.

**¿Qué pasa si no hay stock?**
`OrdenTrabajo.agregarRepuesto()` primero llama a `verificarStock()`. Si no alcanza, devuelve `None` y no se
descuenta nada. Si después de descontar el stock queda en el mínimo o bajo él, `alertarStockBajo()`
muestra una alerta.

**¿Por qué la orden, la cita y la factura parten con estado `None`?**
Porque el estado se asigna cuando ocurre la acción: `agendar()` deja la cita AGENDADA, `abrir()` deja la
orden ABIERTA y `generar()` deja la factura EMITIDA. Antes de eso, todavía no están en el sistema.

**¿Cómo controlan los estados de la orden?**
Con la tabla `_TRANSICIONES` en `orden_trabajo.py`: solo se permite ABIERTA → EN_PROCESO (con mecánico
asignado) y EN_PROCESO → FINALIZADA (con diagnóstico). CERRADA solo se alcanza con `cerrar()`, que exige
factura.

**¿Por qué algunos métodos tienen parámetros si el diagrama no los muestra?**
El diagrama muestra solo el nombre de la operación. Para funcionar, `modificar()` necesita la nueva fecha y
hora, y `registrarPago()` necesita el método de pago.

**¿Por qué hay estados que nunca se usan (ATENDIDA, ANULADA)?**
Están en el diagrama como valores válidos de la enumeración, pero el diagrama no tiene métodos como
`atender()` o `anular()`. Quedan disponibles para la siguiente etapa.

**¿Por qué los nombres están en camelCase si PEP 8 recomienda snake_case?**
Para que coincidan exactamente con el diagrama y se puedan comparar uno a uno.

**¿Dónde hay polimorfismo?**
Respondan con honestidad: en esta etapa las subclases **extienden** a Usuario (agregan atributos y
métodos), pero ninguna **sobrescribe** un método del padre. Un ejemplo de polimorfismo para la siguiente
etapa sería que cada rol sobrescriba un método común, como un `menu()` distinto para cada usuario.

**¿Por qué la ventana no muestra la marca o el dueño leyendo el objeto Vehiculo?**
Porque esos atributos son privados y Vehiculo solo expone `patente` y `kilometraje`. Para no romper el
encapsulamiento, `datos_demo.py` guarda el texto que se muestra junto a cada objeto.

**¿Cómo sabe la ventana qué pestañas mostrar?**
Con `isinstance(usuario, Recepcionista)`, etc.: según la clase del objeto que inició sesión. Es el
objetivo de "diferenciar el acceso según el rol".

**¿Qué devuelven los métodos cuando algo falla?**
Las operaciones devuelven `False` o `None` (por ejemplo, aprobar una cotización sin ítems). Los datos
inválidos al crear un objeto lanzan `ValueError` (por ejemplo, un ítem REPUESTO sin repuesto).

---

## 6. Antes de entrar

- [ ] Todos ejecutaron `python main.py` y `python app.py` en su computador.
- [ ] Cada uno puede abrir su archivo y explicar cada método sin leer el comentario.
- [ ] Todos saben responder las preguntas de herencia, visibilidad y composición.
- [ ] Llevan el diagrama UML impreso o abierto para comparar.
