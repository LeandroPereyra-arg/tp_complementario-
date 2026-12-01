# Trabajo Práctico Complementario: Modelos de Ciclo de Vida del Software

| | |
|---|---|
| **Materia** | Modelos y Sistemas II |
| **Docente** | Gareis Pablo |
| **Curso** | 7°3 |
| **Alumno** | Leandro Enrique Pereyra |
| **Fecha de entrega** | 3 de diciembre de 2026 |

## Índice

1. [Situación N.º 1: Sistema de gestión veterinaria (Modelo en Cascada)](#situación-1-sistema-de-gestión-veterinaria)
2. [Situación N.º 2: Sistema de comercio electrónico (Modelo Incremental)](#situación-2-sistema-de-comercio-electrónico)
3. [Situación N.º 3: Aplicación móvil de transporte público (Modelo de Prototipos)](#situación-3-aplicación-móvil-de-transporte-público)
4. [Situación N.º 4: Sistema de gestión hospitalaria (Modelo en Espiral)](#situación-4-sistema-de-gestión-hospitalaria)
5. [Situación N.º 5: Sistema de gestión educativa (Metodología Ágil: Scrum)](#situación-5-sistema-de-gestión-educativa)
6. [Cuadro comparativo final](#cuadro-comparativo-final)
7. [Bibliografía](#bibliografía)

> **Referencias de los gráficos:** en todas las representaciones gráficas se usa el mismo código de colores:
> 🟩 **verde**: etapa finalizada · 🟧 **naranja**: etapa actual · ⬜ **gris punteado**: etapa pendiente.

---

## Situación 1: Sistema de gestión veterinaria

### 1. Modelo de Ciclo de Vida seleccionado

**Modelo en Cascada** (también llamado modelo clásico o lineal secuencial).

### 2. Justificación de la elección

- **Los requerimientos están completos y aprobados formalmente.** El modelo en cascada exige que el análisis quede terminado antes de pasar a la etapa siguiente, y en este caso los responsables de la veterinaria ya definieron *la totalidad* de los requerimientos funcionales y no funcionales.
- **Los requerimientos no van a cambiar.** El cliente estableció que no habrá modificaciones sobre lo aprobado. El mayor problema del modelo en cascada es lo difícil que resulta incorporar cambios, y acá ese problema prácticamente no existe.
- **Se pide una única entrega del sistema completo.** El sistema debe entregarse *completamente terminado* en seis meses. No se piden entregas parciales, por eso no hacen falta modelos incrementales ni ágiles.
- **Plazo fijo y alcance cerrado.** Con alcance y fecha fijos se puede planificar cada etapa con fechas concretas y controlar el avance del proyecto.
- **Dominio conocido y de bajo riesgo técnico.** Registrar mascotas, propietarios, turnos, historias clínicas, tratamientos y stock son procesos administrativos conocidos. No hace falta construir prototipos para descubrir requisitos ni hacer un análisis de riesgos formal como en el modelo en espiral.
- **Documentación formal por etapa.** Cada etapa produce un documento aprobado (especificación de requerimientos, documento de diseño, etc.) que funciona como acuerdo con el cliente y facilita el mantenimiento futuro.

### 3. Etapa actual del Ciclo de Vida

**Etapa de Diseño.**

**Fundamento:** las tareas que se están realizando (diagramas UML, diseño de la estructura de la base de datos, definición de la arquitectura del software y confección de las interfaces gráficas) son propias del diseño. En esta etapa los requerimientos aprobados (el *qué* debe hacer el sistema) se transforman en una solución técnica (el *cómo* se va a construir). Todavía no se programa el sistema, así que no se llegó a la codificación. Tampoco se sigue en el análisis, porque los requerimientos ya se aprobaron formalmente.

### 4. Etapas desarrolladas y actividades realizadas

| Etapa | Actividades realizadas |
|---|---|
| **Análisis y especificación de requerimientos** *(finalizada)* | Entrevistas y reuniones con los responsables de la veterinaria. Relevamiento de los procesos de la clínica: registro de mascotas y propietarios, gestión de turnos, historias clínicas, tratamientos y control de stock de medicamentos. Identificación de los requerimientos funcionales (lo que el sistema debe hacer) y no funcionales (seguridad, rendimiento, facilidad de uso, respaldo de datos, etc.). Redacción del documento de Especificación de Requerimientos de Software (ERS). Revisión, validación y **aprobación formal** del documento por parte del cliente. Planificación general del proyecto con el plazo de seis meses. |
| **Diseño** *(en curso)* | Ya se trabaja en los diagramas UML (casos de uso, clases, secuencia), el modelo de la base de datos (tablas de mascotas, propietarios, turnos, historias clínicas, tratamientos, medicamentos), la arquitectura del sistema y el diseño de las pantallas. |

### 5. Etapas pendientes y actividades a realizar

| Etapa pendiente | Actividades que deberán realizarse |
|---|---|
| **Diseño** *(finalización)* | Completar y revisar los diagramas, el modelo de datos, la arquitectura y las interfaces. Elaborar el documento de diseño y aprobarlo antes de pasar a la codificación. |
| **Codificación** | Programar los módulos según el diseño: mascotas, propietarios, turnos, historias clínicas, tratamientos y stock. Crear la base de datos. Aplicar estándares de programación y documentar el código. Hacer pruebas unitarias de cada módulo. |
| **Pruebas** | Pruebas de integración entre módulos (por ejemplo, que un tratamiento descuente medicamentos del stock). Pruebas del sistema completo contra los requerimientos funcionales y no funcionales. Corrección de errores. Pruebas de aceptación con el personal de la veterinaria. |
| **Implantación (instalación)** | Instalar el sistema y la base de datos en las computadoras de la clínica. Cargar o migrar los datos existentes (fichas de mascotas, clientes, stock). Capacitar a veterinarios y personal administrativo. Entregar manuales de usuario y poner el sistema en funcionamiento. |
| **Mantenimiento** | Mantenimiento correctivo (errores detectados durante el uso), adaptativo (cambios de sistema operativo o equipos), perfectivo (mejoras pedidas después de la entrega) y preventivo. Realizar copias de seguridad periódicas. |

### 6. Ventajas y desventajas del modelo para este sistema

| Ventajas | Desventajas |
|---|---|
| Como los requerimientos están cerrados, el proceso es ordenado y eficiente: cada etapa se hace una sola vez. | La veterinaria no ve el sistema funcionando hasta el final del proyecto. |
| Facilita planificar y controlar el plazo de seis meses, con fechas claras para cada etapa. | Un error en los requerimientos o en el diseño se descubre recién en las pruebas, y corregirlo en ese momento es costoso. |
| Es sencillo medir el avance: se sabe en qué etapa está el proyecto y qué falta. | Es rígido: si apareciera una necesidad nueva (por ejemplo, un cambio de normativa sobre medicamentos), cuesta incorporarla aunque se haya acordado no hacer cambios. |
| Se genera documentación completa, útil para el mantenimiento y como acuerdo formal con el cliente. | Las pruebas quedan concentradas al final; si hay atrasos, se corre el riesgo de recortarlas para cumplir el plazo. |
| Permite estimar costos y recursos con mayor precisión. | El usuario participa poco una vez aprobados los requerimientos. |

### 7. Representación gráfica

![Modelo en Cascada: Sistema de gestión veterinaria](img/situacion1_cascada.svg)

---

## Situación 2: Sistema de comercio electrónico

### 1. Modelo de Ciclo de Vida seleccionado

**Modelo Incremental.**

### 2. Justificación de la elección

- **La empresa necesita usar el sistema antes de que esté terminado.** El modelo incremental entrega primero un producto básico pero operativo (el *núcleo*) y le va sumando funcionalidades.
- **Se piden entregas progresivas.** La empresa pide que *cada nueva funcionalidad sea entregada e incorporada progresivamente al sistema existente*, que es justamente cómo funciona este modelo.
- **El sistema se divide naturalmente en módulos.** Registro de clientes, catálogo, carrito, pagos, seguimiento de pedidos y reportes son funcionalidades que se pueden construir y entregar por separado, ordenadas por prioridad comercial.
- **Los requerimientos generales son conocidos.** La empresa sabe qué funcionalidades necesita, aunque no estén todas desarrolladas. Por eso no hace falta un modelo de prototipos para descubrirlas.
- **Cada incremento sigue una secuencia completa:** análisis, diseño, codificación, pruebas e implementación (una pequeña cascada por incremento). Los incrementos ya entregados están probados y en uso.
- **¿Por qué no Scrum?** El enunciado no menciona iteraciones de duración fija ni requerimientos que cambien todo el tiempo. Las entregas se organizan por funcionalidad, con un alcance general ya definido.

### 3. Etapa actual del Ciclo de Vida

**Incremento 3 (carrito de compras), etapa de Codificación.**

**Fundamento:** el enunciado dice que *"el equipo de desarrollo se encuentra programando el módulo de carrito de compras"*. Programar corresponde a la codificación. Para poder programarlo, el análisis y el diseño del carrito ya tuvieron que hacerse. Mirando el sistema completo, está **parcialmente en producción**: los incrementos 1 y 2 ya los usan los clientes mientras se desarrolla el tercero.

### 4. Etapas desarrolladas y actividades realizadas

| Incremento / etapa | Actividades realizadas |
|---|---|
| **Análisis general y planificación de incrementos** | Identificación de todas las funcionalidades de la plataforma. División del sistema en incrementos y orden de prioridad según las necesidades comerciales: primero registro y catálogo, para que los clientes pudieran empezar a usar la plataforma. |
| **Incremento 1: Registro de usuarios** *(completo)* | **Análisis:** datos a registrar, validaciones, inicio de sesión. **Diseño:** tablas de clientes, pantallas de registro e ingreso, almacenamiento seguro de contraseñas. **Codificación** del módulo. **Pruebas** unitarias y funcionales. **Implementación:** puesto en funcionamiento y disponible para los clientes. |
| **Incremento 2: Catálogo de productos** *(completo)* | **Análisis:** categorías, búsqueda y filtros, ficha de producto, precios y disponibilidad. **Diseño:** modelo de datos de productos y pantallas del catálogo. **Codificación**, **pruebas** (incluida su integración con el registro de usuarios) e **implementación** en el sistema en uso. |
| **Incremento 3: Carrito de compras** *(en curso)* | **Análisis:** agregar y quitar productos, modificar cantidades, calcular subtotales y totales, conservar el carrito del usuario. **Diseño:** estructura de datos del carrito, su relación con usuarios y productos, y las pantallas. Actualmente se está **programando**. |

### 5. Etapas pendientes y actividades a realizar

| Incremento / etapa pendiente | Actividades que deberán realizarse |
|---|---|
| **Incremento 3: Carrito** (terminar codificación, pruebas e implementación) | Terminar la programación. Pruebas unitarias y de integración con los módulos de usuarios y catálogo. **Pruebas de regresión**, para verificar que lo que ya funcionaba no se haya roto. Incorporarlo al sistema en producción. |
| **Incremento 4: Pagos electrónicos** | **Análisis** de medios de pago (tarjetas, billeteras virtuales, transferencias) y requisitos de seguridad. **Diseño** de la integración con una pasarela de pagos y del manejo seguro de los datos. **Codificación**, **pruebas de seguridad** y de transacciones, e **implementación**. Conviene que sea el próximo incremento, porque sin pagos no se pueden concretar las ventas. |
| **Incremento 5: Seguimiento de pedidos** | Análisis de los estados del pedido (confirmado, preparado, enviado, entregado), diseño de las notificaciones al cliente y de la integración con logística, codificación, pruebas e implementación. |
| **Incremento 6: Reportes administrativos** | Análisis de los reportes que necesita la empresa (ventas, productos más vendidos, clientes, stock), diseño de consultas y pantallas, codificación, pruebas e implementación. |
| **Mantenimiento** | Ya empezó para los módulos en producción y sigue durante todo el proyecto: corrección de errores, mejoras pedidas por los usuarios y adaptación a cambios. Cuando se entregue el último incremento, el sistema completo pasa a mantenimiento. |

### 6. Ventajas y desventajas del modelo para este sistema

| Ventajas | Desventajas |
|---|---|
| La empresa empieza a usar la plataforma y a obtener beneficios desde el principio, sin esperar al sistema completo. | Hace falta una buena arquitectura desde el inicio para que los nuevos módulos se integren sin problemas. |
| Las opiniones de clientes reales sobre los módulos en uso sirven para mejorar los incrementos siguientes. | Cada incremento nuevo puede afectar módulos que ya están en producción, por eso hacen falta pruebas de regresión en cada entrega. |
| El riesgo se reduce: si un incremento falla, el problema queda acotado y lo demás sigue funcionando. | Es difícil estimar desde el inicio el costo y el plazo total del proyecto. |
| Cada incremento es más chico y fácil de probar. Las funciones más importantes se prueban varias veces. | Hasta que se entregue el módulo de pagos, la plataforma no permite concretar ventas, aunque ya esté en uso. |
| Las prioridades de los incrementos pendientes se pueden reordenar según las necesidades del negocio. | Si se agregan módulos sin planificación, la estructura del sistema puede deteriorarse. |

### 7. Representación gráfica

![Modelo Incremental: Sistema de comercio electrónico](img/situacion2_incremental.svg)

---

## Situación 3: Aplicación móvil de transporte público

### 1. Modelo de Ciclo de Vida seleccionado

**Modelo de Construcción de Prototipos** (prototipado), con un **prototipo desechable**.

### 2. Justificación de la elección

- **Los requerimientos no están definidos.** Los responsables no tienen claras las funcionalidades, la distribución de las pantallas ni la forma de interacción. El prototipado sirve justamente cuando el cliente sabe el objetivo general pero no los detalles.
- **La interfaz y la experiencia de uso son lo más importante.** Una aplicación móvil para el público en general tiene que ser fácil de usar. Un prototipo permite que los usuarios *vean y prueben* las pantallas antes de construir el sistema real.
- **El enunciado describe un prototipo.** El equipo armó una *versión experimental* que simula la navegación entre pantallas, sin base de datos ni funcionalidades definitivas, y la va a presentar a usuarios para recopilar opiniones y hacer cambios.
- **Es un prototipo desechable.** Según el enunciado, *"una vez aprobadas las características de la aplicación, se comenzará con el desarrollo del sistema definitivo"*. El prototipo sirve para aclarar requisitos y después se reemplaza por el sistema real.
- **Reduce el riesgo** de invertir en una aplicación completa que después los pasajeros no usen o no entiendan.

### 3. Etapa actual del Ciclo de Vida

**Etapa de Evaluación del prototipo por parte de los usuarios** (al comienzo).

**Fundamento:** el enunciado dice que el equipo **ya confeccionó** la versión experimental, así que la construcción del prototipo terminó. El paso actual es presentarla a un grupo de usuarios para recopilar opiniones y detectar dificultades. El sistema está entrando en la evaluación: se prepara la presentación, se eligen los usuarios y se definen qué tareas van a probar. Como todavía no se recopilaron opiniones, la evaluación no terminó y aún no hubo refinamiento.

### 4. Etapas desarrolladas y actividades realizadas

| Etapa | Actividades realizadas |
|---|---|
| **Recolección inicial de requisitos** *(finalizada)* | Reuniones con la empresa de transporte para definir los objetivos generales de la aplicación: consultar recorridos, ver horarios, conocer la ubicación de los colectivos en tiempo real y recibir notificaciones sobre cambios en el servicio. Identificación de los usuarios (pasajeros). Se registraron las dudas sobre funcionalidades, pantallas e interacción. |
| **Diseño rápido** *(finalizado)* | Bocetos de las pantallas principales (inicio, recorridos, horarios, mapa, notificaciones) y del flujo de navegación entre ellas. El diseño se centró en lo que ve el usuario, no en la estructura interna. |
| **Construcción del prototipo** *(finalizada)* | Se armó una versión experimental navegable que simula el paso entre pantallas, sin base de datos ni lógica real (por ejemplo, con datos de ejemplo o una herramienta de diseño de interfaces). |

### 5. Etapas pendientes y actividades a realizar

| Etapa pendiente | Actividades que deberán realizarse |
|---|---|
| **Evaluación del prototipo** *(en curso)* | Presentar el prototipo a un grupo de usuarios. Observar cómo lo usan, hacer encuestas y entrevistas, y anotar dificultades, confusiones y sugerencias. |
| **Refinamiento del prototipo** | Modificar pantallas, menús y flujos según las observaciones. Se repite el ciclo *diseño rápido → construcción → evaluación* las veces que haga falta, hasta que la empresa y los usuarios aprueben las características. |
| **Aprobación y especificación definitiva de requisitos** | Documentar las funcionalidades, pantallas e interacción aprobadas en una especificación formal. Descartar el prototipo como producto. |
| **Desarrollo del sistema definitivo** (ingeniería del producto) | **Diseño** técnico: arquitectura de la aplicación y del servidor, base de datos de recorridos y horarios, integración con el GPS de los colectivos, servicio de notificaciones. **Codificación** de la aplicación real. **Pruebas:** funcionales, de rendimiento con muchos usuarios a la vez, de precisión del seguimiento en tiempo real y en distintos modelos de celulares. **Implantación:** publicación en las tiendas de aplicaciones y difusión. **Mantenimiento:** corrección de errores, actualización de recorridos y horarios, y adaptación a nuevas versiones de los sistemas operativos. |

### 6. Ventajas y desventajas del modelo para este sistema

| Ventajas | Desventajas |
|---|---|
| Ayuda a la empresa a definir qué quiere cuando todavía no lo tiene claro. | El cliente puede creer que el prototipo ya es casi la aplicación terminada y presionar para usarlo, aunque no tenga base de datos ni funciones reales. |
| Los usuarios participan desde el principio, lo que mejora la usabilidad y la aceptación de la aplicación. | Los ciclos de evaluación y refinamiento suman tiempo y costo, y si no se controlan pueden repetirse sin fin. |
| Los errores de diseño de pantallas se detectan temprano, cuando corregirlos es barato. | Existe la tentación de reutilizar el código del prototipo en el sistema final, aunque se haya hecho de forma rápida y con poca calidad. |
| Reduce el riesgo de construir una aplicación que no responda a las necesidades de los pasajeros. | El prototipo no permite evaluar aspectos técnicos críticos como el seguimiento en tiempo real o el rendimiento con muchos usuarios. |
| Mejora la comunicación entre desarrolladores y cliente, porque se discute sobre algo concreto y visible. | Puede dar una idea equivocada del tiempo que va a llevar el desarrollo real. |

### 7. Representación gráfica

![Modelo de Prototipos: App de transporte público](img/situacion3_prototipos.svg)

---

## Situación 4: Sistema de gestión hospitalaria

### 1. Modelo de Ciclo de Vida seleccionado

**Modelo en Espiral** (propuesto por Barry Boehm).

### 2. Justificación de la elección

- **Es un sistema crítico.** Maneja historias clínicas, internaciones, medicamentos y datos confidenciales de pacientes, y debe garantizar altos niveles de seguridad, disponibilidad, integridad y confiabilidad. Un error puede afectar la salud de las personas o exponer información privada.
- **El análisis de riesgos es lo que distingue al espiral.** Es el único modelo clásico que incluye en cada ciclo una etapa explícita de identificación y resolución de riesgos, y el enunciado dice que el equipo está evaluando riesgos: pérdida de información, accesos no autorizados, fallas de infraestructura e integración con otros sistemas.
- **El pedido de la institución coincide con los cuadrantes del espiral.** El hospital pide ciclos sucesivos con *planificación, evaluación de riesgos, desarrollo y validación* antes de avanzar a una nueva versión. Esas son las cuatro regiones del modelo.
- **Versiones sucesivas.** Cada vuelta del espiral produce una versión más completa del sistema, validada antes de seguir.
- **Proyecto grande y complejo**, con integración a otros sistemas hospitalarios (laboratorio, farmacia, obras sociales, imágenes). El espiral está pensado para proyectos de este tamaño y combina el control de la cascada con la retroalimentación del prototipado.

### 3. Etapa actual del Ciclo de Vida

**Primera vuelta del espiral, cuadrante 2: Evaluación de alternativas, identificación y resolución de riesgos (Análisis de riesgos).**

**Fundamento:** el enunciado dice que el equipo *"se encuentra evaluando los riesgos relacionados con la pérdida de información, los accesos no autorizados, las fallas de infraestructura y la integración con otros sistemas hospitalarios"*. Esa es la actividad del segundo cuadrante. El primer cuadrante (objetivos y funcionalidades) ya se completó. Todavía no se desarrolló ni se validó ninguna versión, así que es la primera vuelta.

### 4. Etapas desarrolladas y actividades realizadas

| Etapa | Actividades realizadas |
|---|---|
| **Cuadrante 1, vuelta 1: Determinación de objetivos, alternativas y restricciones** *(finalizado)* | Definición de los objetivos iniciales del proyecto. Identificación de las funcionalidades principales: historias clínicas, internaciones, medicamentos, estudios médicos, turnos y datos de pacientes. Identificación de restricciones: seguridad, confidencialidad, disponibilidad permanente y cumplimiento de normas sobre datos de salud (en Argentina, la Ley 26.529 de Derechos del Paciente e Historia Clínica y la Ley 25.326 de Protección de Datos Personales). Planteo de alternativas, por ejemplo desarrollo propio o adaptación de un sistema existente, y servidores propios o en la nube. |
| **Cuadrante 2, vuelta 1: Análisis de riesgos** *(en curso)* | Identificación de los riesgos principales: pérdida de información, accesos no autorizados, fallas de infraestructura e integración con otros sistemas. |

### 5. Etapas pendientes y actividades a realizar

| Etapa pendiente | Actividades que deberán realizarse |
|---|---|
| **Cuadrante 2: Análisis de riesgos** *(terminar)* | Evaluar la probabilidad y el impacto de cada riesgo y definir cómo reducirlo. Por ejemplo: copias de seguridad automáticas y servidores redundantes (pérdida de información), cifrado de datos, control de acceso por roles, autenticación segura y registro de auditoría (accesos no autorizados), plan de contingencia y fuentes de energía alternativas (fallas de infraestructura), prototipos de prueba con los sistemas externos usando estándares de intercambio de datos de salud (integración). Elegir la mejor alternativa. |
| **Cuadrante 3: Desarrollo y validación (ingeniería)** | Diseñar, programar y probar la primera versión del sistema con las funcionalidades planificadas para esta vuelta. Pruebas de seguridad, de carga, de disponibilidad y de integración. |
| **Cuadrante 4: Evaluación del cliente y planificación de la próxima vuelta** | El hospital revisa y valida la versión desarrollada. Se registran observaciones, se decide si se continúa con el proyecto y se planifica la vuelta siguiente: nuevos objetivos y funcionalidades a sumar. |
| **Vueltas siguientes (V2, V3…)** | Repetir los cuatro cuadrantes en cada versión, agregando funcionalidades y resolviendo nuevos riesgos hasta completar el sistema. |
| **Implantación y mantenimiento** | Instalar la versión final en el hospital, migrar los datos, capacitar al personal médico y administrativo, y mantener el sistema funcionando con monitoreo, actualizaciones de seguridad y corrección de errores. |

### 6. Ventajas y desventajas del modelo para este sistema

| Ventajas | Desventajas |
|---|---|
| Gestiona los riesgos de forma explícita en cada vuelta, algo fundamental en un sistema que maneja datos sensibles de salud. | Es un modelo costoso y complejo de gestionar. |
| Los problemas se detectan y se resuelven antes de invertir en desarrollarlos. | Necesita personal con experiencia en análisis de riesgos. Si un riesgo importante se pasa por alto, el modelo pierde su principal ventaja. |
| Cada versión se valida con el hospital antes de avanzar, lo que reduce la posibilidad de entregar algo inadecuado. | Es difícil estimar desde el inicio cuántas vueltas habrá, cuánto va a durar el proyecto y cuánto va a costar. |
| Es flexible: en cada vuelta se pueden incorporar cambios y nuevos requerimientos. | Requiere mucha documentación, planificación y control. |
| Es adecuado para proyectos grandes, críticos y con integración a otros sistemas. | Puede ser excesivo para las partes simples del sistema, como la gestión de turnos. |

### 7. Representación gráfica

![Modelo en Espiral: Sistema de gestión hospitalaria](img/situacion4_espiral.svg)

---

## Situación 5: Sistema de gestión educativa

### 1. Modelo de Ciclo de Vida seleccionado

**Metodología Ágil, marco de trabajo Scrum.**

### 2. Justificación de la elección

- **Los requerimientos pueden cambiar.** Los directivos avisan que las necesidades de la institución pueden modificarse y generar nuevos requerimientos. Las metodologías ágiles valoran *responder al cambio más que seguir un plan rígido*.
- **El cliente participa activamente en todo el proceso.** En Scrum el cliente (representado por el *Product Owner*) participa de forma permanente y prioriza qué se desarrolla.
- **Períodos de dos semanas con objetivos propios.** Coinciden con los **Sprints** de Scrum: iteraciones de duración fija en las que se define un objetivo y un conjunto de funcionalidades (*Sprint Backlog*).
- **Revisión al final de cada período.** Los directivos revisan lo desarrollado y hacen observaciones, que es lo que en Scrum se llama **Sprint Review**.
- **Nuevas prioridades para las próximas entregas.** Equivale a reordenar el **Product Backlog** antes de planificar el próximo Sprint.
- **Entregas frecuentes de software funcionando.** Autenticación, estudiantes y docentes ya están implementados y en uso.
- **¿Por qué no el modelo incremental clásico?** También entrega por partes, pero allí el alcance y el orden de los incrementos se definen al principio. En este caso las prioridades se redefinen al final de cada período según lo que pidan los directivos.

### 3. Etapa actual del Ciclo de Vida

**Desarrollo del Sprint actual (ejecución del Sprint), con el módulo de asistencias.**

**Fundamento:** el enunciado dice que *"el equipo está programando el módulo de asistencias, cuyo diseño fue aprobado al comienzo del período de trabajo actual"*. Entonces la planificación del Sprint (*Sprint Planning*) ya se hizo, porque ahí se aprobó el diseño, y el equipo está construyendo la funcionalidad comprometida para este Sprint. Durante esta etapa se hacen reuniones diarias (*Daily Scrum*). Todavía no llegó la revisión con los directivos, que se hace al final del período.

### 4. Etapas desarrolladas y actividades realizadas

| Etapa | Actividades realizadas |
|---|---|
| **Creación del Product Backlog** *(realizada; se actualiza siempre)* | Junto con los directivos se armó la lista priorizada de funcionalidades: autenticación, gestión de estudiantes, gestión de docentes, asistencias, calificaciones, horarios y comunicaciones institucionales. |
| **Sprints anteriores** *(finalizados)* | Uno o más Sprints completos (planificación, desarrollo, pruebas, revisión y retrospectiva) en los que se entregaron los módulos de **autenticación**, **gestión de estudiantes** y **gestión de docentes**, ya implementados. Al terminar cada uno, los directivos revisaron lo hecho, hicieron observaciones y fijaron las prioridades siguientes. |
| **Sprint Planning del Sprint actual** *(finalizada)* | Se definió el objetivo del Sprint y se eligió el módulo de **asistencias** del Product Backlog. Se dividió en tareas y se **aprobó su diseño**. |
| **Desarrollo del Sprint actual** *(en curso)* | Programación del módulo de asistencias con reuniones diarias de seguimiento (*Daily Scrum*). |

### 5. Etapas pendientes y actividades a realizar

| Etapa pendiente | Actividades que deberán realizarse |
|---|---|
| **Desarrollo del Sprint** *(terminar)* | Terminar la programación del módulo de asistencias, probarlo e integrarlo con los módulos de estudiantes y docentes, hasta cumplir los criterios de "terminado" (*Definition of Done*). |
| **Sprint Review** | Mostrar el módulo de asistencias a los directivos, recibir sus observaciones y actualizar el Product Backlog con las nuevas prioridades o requerimientos que surjan. |
| **Sprint Retrospective** | El equipo analiza cómo trabajó durante el Sprint (qué salió bien, qué se puede mejorar) y define acciones de mejora para el próximo. |
| **Incremento entregado** | Poner el módulo de asistencias a disposición de los usuarios de la institución. |
| **Próximos Sprints** | Desarrollar los módulos de **calificaciones**, **horarios** y **comunicaciones institucionales**, en el orden que fijen los directivos, más los nuevos requerimientos que aparezcan. Cada Sprint repite el ciclo: planificación, desarrollo con Daily Scrum, revisión y retrospectiva. |
| **Mantenimiento y evolución** | Corrección de errores y mejoras continuas sobre los módulos en uso, que se suman al Product Backlog como nuevos elementos a priorizar. |

### 6. Ventajas y desventajas del modelo para este sistema

| Ventajas | Desventajas |
|---|---|
| Se adapta a los cambios en las necesidades de la institución sin rehacer todo el plan. | Necesita que los directivos estén disponibles todo el tiempo, algo difícil por sus otras responsabilidades. |
| Los directivos ven avances concretos cada dos semanas y pueden corregir el rumbo a tiempo. | Es difícil prever la fecha de finalización y el costo total, porque el alcance cambia. |
| Las funciones más valiosas se entregan primero y se empiezan a usar enseguida. | Riesgo de que el alcance crezca sin control si se agregan requerimientos todo el tiempo. |
| Los errores se detectan antes gracias a las revisiones frecuentes. | Se genera menos documentación formal, lo que puede complicar el mantenimiento futuro. |
| La retrospectiva permite mejorar el trabajo del equipo en cada Sprint. | Requiere un equipo con experiencia, organizado y comprometido. Dos semanas pueden quedar cortas para módulos complejos como calificaciones. |

### 7. Representación gráfica

![Metodología Scrum: Sistema de gestión educativa](img/situacion5_scrum.svg)

---

## Cuadro comparativo final

| Situación | Sistema | Modelo seleccionado | Etapa actual | Factor decisivo |
|---|---|---|---|---|
| 1 | Gestión veterinaria | **Cascada** | Diseño | Requerimientos completos, aprobados y sin cambios; entrega única en 6 meses. |
| 2 | Comercio electrónico | **Incremental** | Incremento 3 (carrito): codificación | Uso del sistema antes de terminarlo; entregas progresivas por módulos. |
| 3 | App de transporte público | **Prototipos** (desechable) | Evaluación del prototipo por usuarios | Requerimientos e interfaz sin definir; versión experimental sin base de datos. |
| 4 | Gestión hospitalaria | **Espiral** | Vuelta 1, cuadrante 2: análisis de riesgos | Sistema crítico; ciclos con planificación, riesgos, desarrollo y validación. |
| 5 | Gestión educativa | **Ágil: Scrum** | Desarrollo del Sprint (módulo de asistencias) | Requerimientos cambiantes, Sprints de 2 semanas y revisión del cliente en cada entrega. |

---

## Bibliografía

- **YO UTILICE IA PROFE.** Claude (Anthropic), asistente de inteligencia artificial, utilizado como apoyo para elaborar este trabajo práctico (redacción, organización de la información y diagramas). Diciembre de 2026.
- Pressman, R. S. (2010). *Ingeniería del software: un enfoque práctico* (7.ª ed.). México: McGraw-Hill.
- Sommerville, I. (2011). *Ingeniería de software* (9.ª ed.). México: Pearson Educación.
- Boehm, B. W. (1988). A Spiral Model of Software Development and Enhancement. *Computer*, 21(5), 61-72. IEEE.
- Royce, W. W. (1970). Managing the Development of Large Software Systems. *Proceedings of IEEE WESCON*, 1-9.
- Schwaber, K. y Sutherland, J. (2020). *La Guía de Scrum*. Disponible en https://scrumguides.org
