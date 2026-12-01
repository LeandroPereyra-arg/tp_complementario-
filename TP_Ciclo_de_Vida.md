# Trabajo Práctico Complementario: Modelos de Ciclo de Vida del Software

| | |
|---|---|
| **Materia** | Modelos y Sistemas II |
| **Docente** | Gareis Pablo |
| **Curso** | 7°3 |
| **Alumno** | Leandro Enrique Pereyra |
| **Fecha de entrega** | 3 de diciembre de 2026 |

## Índice

1. [Marco teórico](#marco-teórico)
2. [Situación N.º 1: Sistema de gestión veterinaria (Modelo en Cascada)](#situación-1-sistema-de-gestión-veterinaria)
3. [Situación N.º 2: Sistema de comercio electrónico (Modelo Incremental)](#situación-2-sistema-de-comercio-electrónico)
4. [Situación N.º 3: Aplicación móvil de transporte público (Modelo de Prototipos)](#situación-3-aplicación-móvil-de-transporte-público)
5. [Situación N.º 4: Sistema de gestión hospitalaria (Modelo en Espiral)](#situación-4-sistema-de-gestión-hospitalaria)
6. [Situación N.º 5: Sistema de gestión educativa (Modelo Ágil: Scrum)](#situación-5-sistema-de-gestión-educativa)
7. [Cuadro comparativo final](#cuadro-comparativo-final)
8. [Bibliografía](#bibliografía)

> **Referencias de los gráficos:** en todas las representaciones gráficas se usa el mismo código de colores:
> 🟩 **verde**: etapa finalizada · 🟧 **naranja**: etapa actual · ⬜ **gris punteado**: etapa pendiente.

---

## Marco teórico

### El Ciclo de Vida del Software

El ciclo de vida del software es el conjunto de etapas que sigue un sistema informático desde que surge una idea hasta que el programa deja de utilizarse. Cada fase tiene objetivos específicos y produce información que sirve para la etapa siguiente. Su propósito es reducir errores, optimizar recursos y garantizar que el producto final satisfaga las necesidades de los usuarios.

El concepto surgió como respuesta a la **Crisis del Software** de la década de 1960, cuando los proyectos crecían en tamaño y complejidad pero se desarrollaban con técnicas improvisadas. En la **Conferencia de Ingeniería del Software de la OTAN (1968)** se propuso tratar el desarrollo de programas como una verdadera ingeniería, y a partir de allí nació el concepto de Ciclo de Vida del Desarrollo de Software (SDLC, *Software Development Life Cycle*).

### Etapas del Ciclo de Vida

| Etapa | Qué se hace |
|---|---|
| **1. Planificación** | Se define qué problema se quiere resolver, si el proyecto es viable, cuánto costará, cuánto tiempo demandará y qué recursos serán necesarios. |
| **2. Análisis de Requisitos** | Los analistas se reúnen con los usuarios para identificar las funciones del programa, las necesidades de los usuarios, las restricciones técnicas, las normas de seguridad y los requisitos legales. Todo queda documentado. |
| **3. Diseño del Software** | Se crea el "plano" del sistema: cómo estará organizado, qué base de datos utilizará, cómo será la interfaz, qué tecnologías se emplearán y cómo se comunicarán los componentes. |
| **4. Desarrollo o Programación** | Los programadores escriben el código fuente y transforman el diseño en instrucciones que la computadora puede ejecutar. |
| **5. Pruebas** | Se verifica que el programa funcione correctamente, que no tenga errores de seguridad, que procese bien los datos y que soporte muchos usuarios al mismo tiempo. |
| **6. Implementación** | El software se instala y empieza a usarse: instalación de servidores, capacitación de usuarios, migración de datos y configuración de equipos. |
| **7. Mantenimiento** | El sistema se mantiene y evoluciona frente a nuevas necesidades, cambios tecnológicos, errores no detectados y actualizaciones de seguridad. |

### Tipos de mantenimiento

- **Correctivo:** corrige errores.
- **Preventivo:** evita problemas futuros.
- **Adaptativo:** permite que el sistema funcione con nuevas tecnologías.
- **Evolutivo:** agrega nuevas funciones.

### Modelos de Ciclo de Vida utilizados en este trabajo

| Modelo | Idea principal | Situación |
|---|---|---|
| **Cascada** (W. Royce, 1970) | Las etapas se suceden una tras otra, como el agua que cae por una cascada. Una fase termina antes de iniciar la siguiente. | 1 |
| **Incremental** (década de 1980) | El sistema se construye por partes llamadas incrementos. Primero se entrega una versión básica y luego se agregan funciones. | 2 |
| **Prototipos** | Se construye una versión experimental para que los usuarios la evalúen y así definir los requisitos antes de desarrollar el sistema definitivo. | 3 |
| **Espiral** (B. Boehm) | El sistema se desarrolla en ciclos repetitivos, como el modelo iterativo, pero cada vuelta incluye un análisis de riesgos explícito antes de desarrollar. | 4 |
| **Ágil** (Manifiesto Ágil, 2001) | El trabajo se divide en ciclos cortos llamados *sprints*, con entregas frecuentes y colaboración constante con el cliente. | 5 |

El **modelo iterativo** visto en clase (ciclos repetitivos de planificar, diseñar, programar, probar y entregar) no se eligió para ninguna situación, pero sirve como punto de comparación en las situaciones 3, 4 y 5, porque los modelos de Prototipos, Espiral y Ágil también trabajan con ciclos que se repiten.

---

## Situación 1: Sistema de gestión veterinaria

### 1. Modelo de Ciclo de Vida seleccionado

**Modelo en Cascada** (*Waterfall Model*), presentado en 1970 por Winston W. Royce.

### 2. Justificación de la elección

- **Los requisitos están completos y aprobados formalmente.** Una característica principal del modelo en cascada es que *requiere requisitos bien definidos desde el inicio*, y en este caso los responsables de la veterinaria ya definieron *la totalidad* de los requerimientos funcionales y no funcionales.
- **Los requisitos no van a cambiar.** El cliente estableció que no habrá modificaciones sobre lo aprobado. La mayor desventaja del modelo en cascada es que es *muy rígido ante cambios*, y en este proyecto ese problema prácticamente no existe.
- **Se pide una única entrega del sistema completo.** El sistema debe entregarse *completamente terminado* en seis meses. No se piden entregas parciales, por eso no hacen falta modelos incrementales ni ágiles.
- **Desarrollo secuencial y ordenado.** Cada fase debe terminar antes de iniciar la siguiente: primero se aprobaron los requisitos y recién después se empezó a diseñar, tal como describe el enunciado.
- **Proyecto estable y de bajo riesgo técnico.** Registrar mascotas, propietarios, turnos, historias clínicas, tratamientos y stock son procesos administrativos conocidos. El modelo en cascada es *adecuado para proyectos pequeños o estables* y no hace falta construir prototipos ni hacer un análisis de riesgos formal.
- **Documentación formal por etapa.** El modelo genera *gran cantidad de documentación*, que funciona como acuerdo con el cliente y facilita el mantenimiento futuro.

### 3. Etapa actual del Ciclo de Vida

**Etapa de Diseño del Software.**

**Fundamento:** las tareas que se están realizando (diagramas UML, diseño de la estructura de la base de datos, definición de la arquitectura del software y confección de las interfaces gráficas) corresponden a la etapa de diseño, en la que se crea el "plano" del sistema: cómo estará organizado, qué base de datos utilizará y cómo será la interfaz. Todavía no se escribe código, así que no se llegó a la etapa de Desarrollo o Programación. Tampoco se sigue en el Análisis de Requisitos, porque los requisitos ya se aprobaron formalmente.

### 4. Etapas desarrolladas y actividades realizadas

| Etapa | Actividades realizadas |
|---|---|
| **Planificación** *(finalizada)* | Se identificó el problema a resolver (la clínica necesita registrar mascotas y propietarios, gestionar turnos, historias clínicas, tratamientos y stock de medicamentos). Se evaluó la viabilidad del proyecto, los recursos necesarios y el tiempo: el sistema debe entregarse en un plazo de seis meses. |
| **Análisis de Requisitos** *(finalizada)* | Reuniones con los responsables de la veterinaria. Relevamiento de los procesos de la clínica. Identificación de los requerimientos funcionales (lo que el sistema debe hacer) y no funcionales (seguridad, rendimiento, facilidad de uso, respaldo de datos). Redacción del documento de requisitos, revisión y **aprobación formal** por parte del cliente. |
| **Diseño del Software** *(en curso)* | Ya se trabaja en los diagramas UML, el modelo de la base de datos, la arquitectura del sistema y el diseño de las pantallas. Por ejemplo: **casos de uso** con sus actores (Administrador, Recepcionista, Veterinario) y su listado (CU01: Gestión Mascotas, CU02: Gestión Propietarios, CU03: Gestión Turnos, CU04: Gestión Historias Clínicas, CU05: Gestión Tratamientos, CU06: Gestión Stock de Medicamentos), cada uno con su CRUD (buscar, guardar, editar, eliminar); **Diagrama de Entidad-Relación** con entidades como PROPIETARIO, MASCOTA, TURNO, HISTORIA_CLINICA, TRATAMIENTO y MEDICAMENTO y sus cardinalidades (un PROPIETARIO tiene varias MASCOTAS, relación 1:N); **diagrama de clases**, **diagrama de base de datos** y **diagramas de secuencia**. |

### 5. Etapas pendientes y actividades a realizar

| Etapa pendiente | Actividades que deberán realizarse |
|---|---|
| **Diseño del Software** *(finalización)* | Completar y revisar los diagramas, el modelo de datos, la arquitectura y las interfaces. Detallar cada caso de uso con su descripción, precondición, poscondición, flujo normal y flujo alternativo (por ejemplo, mensajes de error por campos vacíos o fallas del servidor). Pasar el DER a tablas, columnas y claves. Elaborar el documento de diseño y aprobarlo antes de pasar a la programación. |
| **Desarrollo o Programación** | Escribir el código fuente de los módulos según el diseño: mascotas, propietarios, turnos, historias clínicas, tratamientos y stock. Crear la base de datos y documentar el código. |
| **Pruebas** | Verificar que cada módulo funcione correctamente y que los módulos funcionen juntos (por ejemplo, que un tratamiento descuente medicamentos del stock). Controlar que no haya errores de seguridad y que los datos se procesen adecuadamente. Pruebas finales con el personal de la veterinaria. |
| **Implementación** | Configurar los equipos e instalar el sistema y la base de datos en la clínica. Migrar los datos existentes (fichas de mascotas, clientes, stock). Capacitar a veterinarios y personal administrativo y poner el sistema en funcionamiento. |
| **Mantenimiento** | **Correctivo:** corregir errores detectados durante el uso. **Preventivo:** copias de seguridad y controles periódicos para evitar problemas. **Adaptativo:** adaptar el sistema a nuevos equipos o sistemas operativos. **Evolutivo:** agregar funciones que la veterinaria pida después de la entrega. |

### 6. Ventajas y desventajas del modelo para este sistema

| Ventajas | Desventajas |
|---|---|
| **Fácil de entender y administrar:** como los requisitos están cerrados, cada etapa se hace una sola vez y en orden. | **El cliente ve el producto al final del proyecto:** la veterinaria no verá el sistema funcionando hasta que se entregue completo. |
| **Fácil de planificar y controlar:** permite fijar fechas para cada etapa dentro de los seis meses. | **Los errores se detectan tarde:** un error en los requisitos o en el diseño se descubre recién en las pruebas, cuando corregirlo es costoso. |
| **Excelente documentación:** útil para el mantenimiento y como acuerdo formal con el cliente. | **Muy rígido ante cambios:** si apareciera una necesidad nueva (por ejemplo, un cambio de normativa sobre medicamentos), cuesta incorporarla. |
| **Adecuado para proyectos estables:** los requisitos de la veterinaria no van a cambiar. | **Los cambios aumentan significativamente los costos:** cualquier modificación obliga a volver a etapas ya terminadas. |
| Permite estimar costos y recursos con mayor precisión. | **Poco contacto con el usuario durante el desarrollo:** el personal de la clínica participa poco una vez aprobados los requisitos. |

### 7. Representación gráfica

![Modelo en Cascada: Sistema de gestión veterinaria](img/situacion1_cascada.svg)

---

## Situación 2: Sistema de comercio electrónico

### 1. Modelo de Ciclo de Vida seleccionado

**Modelo Incremental.**

### 2. Justificación de la elección

- **La empresa necesita usar el sistema antes de que esté terminado.** En el modelo incremental *primero se desarrolla una versión básica del sistema y posteriormente se agregan nuevas funciones*. Una de sus ventajas es que *el cliente obtiene beneficios rápidamente*.
- **Se piden entregas progresivas.** La empresa pide que *cada nueva funcionalidad sea entregada e incorporada progresivamente al sistema existente*. En este modelo *cada nueva entrega mejora el sistema anterior*.
- **El sistema se divide por partes llamadas incrementos.** Registro de clientes, catálogo, carrito, pagos, seguimiento de pedidos y reportes se pueden construir y entregar por separado. Es el mismo esquema del ejemplo visto en clase: *Versión 1 → Registro de usuarios, Versión 2 → Gestión de productos, Versión 3 → Reportes…*
- **Fácil priorización de funciones.** Se desarrolló primero lo que permite a los clientes registrarse y ver productos, y después se suman las funciones de compra.
- **Cada incremento recorre las etapas del ciclo de vida:** análisis, diseño, programación, pruebas e implementación. Los incrementos ya entregados están probados y en uso.
- **¿Por qué no el modelo Ágil?** El enunciado no menciona sprints de duración fija ni requisitos que cambien todo el tiempo. Las entregas se organizan por funcionalidad, con un alcance general ya definido.

### 3. Etapa actual del Ciclo de Vida

**Incremento 3 (carrito de compras), etapa de Desarrollo o Programación.**

**Fundamento:** el enunciado dice que *"el equipo de desarrollo se encuentra programando el módulo de carrito de compras"*. Programar corresponde a la etapa de Desarrollo o Programación. Para poder programarlo, el análisis y el diseño del carrito ya tuvieron que hacerse. Mirando el sistema completo, está **parcialmente en producción**: los incrementos 1 y 2 ya los usan los clientes mientras se desarrolla el tercero.

### 4. Etapas desarrolladas y actividades realizadas

| Incremento / etapa | Actividades realizadas |
|---|---|
| **Planificación general de incrementos** | Identificación de todas las funcionalidades de la plataforma. División del sistema en incrementos y orden de prioridad según las necesidades comerciales: primero registro y catálogo, para que los clientes pudieran empezar a usar la plataforma. |
| **Incremento 1: Registro de usuarios** *(completo)* | **Análisis:** datos a registrar, validaciones, inicio de sesión. **Diseño:** tablas de clientes, pantallas de registro e ingreso, almacenamiento seguro de contraseñas. **Programación** del módulo. **Pruebas** de funcionamiento. **Implementación:** puesto en funcionamiento y disponible para los clientes. |
| **Incremento 2: Catálogo de productos** *(completo)* | **Análisis:** categorías, búsqueda y filtros, ficha de producto, precios y disponibilidad. **Diseño:** modelo de datos de productos y pantallas del catálogo. **Programación**, **pruebas** (incluida su integración con el registro de usuarios) e **implementación** en el sistema en uso. |
| **Incremento 3: Carrito de compras** *(en curso)* | **Análisis:** agregar y quitar productos, modificar cantidades, calcular subtotales y totales, conservar el carrito del usuario. **Diseño:** estructura de datos del carrito, su relación con usuarios y productos, y las pantallas. Actualmente se está **programando**. |

### 5. Etapas pendientes y actividades a realizar

| Incremento / etapa pendiente | Actividades que deberán realizarse |
|---|---|
| **Incremento 3: Carrito** (terminar programación, pruebas e implementación) | Terminar la programación. Probar el carrito junto con los módulos de usuarios y catálogo, y volver a probar lo que ya funcionaba para verificar que no se haya roto. Incorporarlo al sistema en uso. |
| **Incremento 4: Pagos electrónicos** | **Análisis** de medios de pago (tarjetas, billeteras virtuales, transferencias) y de las normas de seguridad. **Diseño** de la integración con una pasarela de pagos y del manejo seguro de los datos. **Programación**, **pruebas de seguridad** y de transacciones, e **implementación**. Conviene que sea el próximo incremento, porque sin pagos no se pueden concretar las ventas. |
| **Incremento 5: Seguimiento de pedidos** | Análisis de los estados del pedido (confirmado, preparado, enviado, entregado), diseño de las notificaciones al cliente y de la integración con logística, programación, pruebas e implementación. |
| **Incremento 6: Reportes administrativos** | Análisis de los reportes que necesita la empresa (ventas, productos más vendidos, clientes, stock), diseño de consultas y pantallas, programación, pruebas e implementación. |
| **Mantenimiento** | Ya empezó para los módulos en uso y sigue durante todo el proyecto: **correctivo** (errores), **preventivo**, **adaptativo** (nuevas tecnologías o navegadores) y **evolutivo** (cada incremento nuevo agrega funciones). Cuando se entregue el último incremento, el sistema completo pasa a mantenimiento. |

### 6. Ventajas y desventajas del modelo para este sistema

| Ventajas | Desventajas |
|---|---|
| **Entregas rápidas al cliente:** la empresa usa la plataforma desde el principio, sin esperar al sistema completo. | **Puede generar problemas de integración:** cada incremento nuevo puede afectar módulos que ya están en uso, por eso hay que volver a probarlos en cada entrega. |
| **El cliente obtiene beneficios rápidamente:** los clientes ya se registran y consultan productos. | **Requiere una buena arquitectura inicial** para que los nuevos módulos se sumen sin problemas. |
| **Menor riesgo de fracaso:** si un incremento falla, el problema queda acotado y lo demás sigue funcionando. | **La gestión puede ser más compleja:** se desarrolla un módulo mientras otros ya están en uso. |
| **Retroalimentación del usuario:** las opiniones de los clientes sobre los módulos en uso sirven para mejorar los siguientes. | **Puede aumentar el tiempo total del proyecto.** Además, hasta que se entregue el módulo de pagos la plataforma no permite concretar ventas. |
| **Mayor flexibilidad:** las prioridades de los incrementos pendientes se pueden reordenar según el negocio. | **Requiere una planificación adecuada** del orden y del alcance de cada incremento. |

### 7. Representación gráfica

![Modelo Incremental: Sistema de comercio electrónico](img/situacion2_incremental.svg)

---

## Situación 3: Aplicación móvil de transporte público

### 1. Modelo de Ciclo de Vida seleccionado

**Modelo de Construcción de Prototipos** (prototipado), con un **prototipo desechable**.

### 2. Justificación de la elección

- **Los requisitos no están definidos.** Los responsables no tienen claras las funcionalidades, la distribución de las pantallas ni la forma de interacción. Sin requisitos claros no se puede hacer un buen Análisis de Requisitos, y el prototipo sirve justamente para descubrirlos.
- **La interfaz y la experiencia de uso son lo más importante.** Una aplicación móvil para el público en general tiene que ser fácil de usar. Un prototipo permite que los usuarios *vean y prueben* las pantallas antes de construir el sistema real.
- **El enunciado describe un prototipo.** El equipo armó una *versión experimental* que simula la navegación entre pantallas, sin base de datos ni funcionalidades definitivas, y la va a presentar a usuarios para recopilar opiniones y hacer cambios.
- **Es un prototipo desechable.** Según el enunciado, *"una vez aprobadas las características de la aplicación, se comenzará con el desarrollo del sistema definitivo"*. El prototipo sirve para aclarar requisitos y después se reemplaza por el sistema real.
- **¿Por qué no el modelo iterativo?** En el modelo iterativo cada ciclo produce software real que *mejora la versión anterior* hasta llegar al producto final. Acá la versión experimental no tiene base de datos ni funcionalidad definitiva y no va a evolucionar hasta ser la aplicación: se usa para definir requisitos y luego se descarta. Sí comparte con el iterativo la idea de repetir ciclos de evaluación y ajuste.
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
| **Aprobación y documentación definitiva de requisitos** | Documentar las funcionalidades, pantallas e interacción aprobadas. Descartar el prototipo como producto. |
| **Desarrollo del sistema definitivo** | Recorrer las etapas del ciclo de vida con los requisitos ya aprobados. **Diseño del Software:** arquitectura de la aplicación y del servidor, base de datos de recorridos y horarios, integración con el GPS de los colectivos y servicio de notificaciones. **Desarrollo o Programación** de la aplicación real (por ejemplo, en Kotlin para Android y Swift para iOS). **Pruebas:** funcionamiento, seguridad, precisión del seguimiento en tiempo real y soporte de muchos usuarios al mismo tiempo. **Implementación:** publicación en las tiendas de aplicaciones. **Mantenimiento:** correctivo, preventivo, adaptativo (nuevas versiones de Android e iOS) y evolutivo (nuevas funciones). |

### 6. Ventajas y desventajas del modelo para este sistema

| Ventajas | Desventajas |
|---|---|
| Ayuda a la empresa a definir qué quiere cuando todavía no lo tiene claro. | El cliente puede creer que el prototipo ya es casi la aplicación terminada y presionar para usarlo, aunque no tenga base de datos ni funciones reales. |
| Los usuarios participan desde el principio, lo que mejora la usabilidad y la aceptación de la aplicación. | Los ciclos de evaluación y refinamiento suman tiempo y costo, y si no se controlan pueden repetirse sin fin. |
| Los errores de diseño de pantallas se detectan temprano, cuando corregirlos es barato. | Existe la tentación de reutilizar el código del prototipo en el sistema final, aunque se haya hecho de forma rápida y con poca calidad. |
| Reduce el riesgo de construir una aplicación que no responda a las necesidades de los pasajeros. | El prototipo no permite evaluar aspectos técnicos críticos como el seguimiento en tiempo real o el soporte de muchos usuarios al mismo tiempo. |
| Mejora la comunicación entre desarrolladores y cliente, porque se discute sobre algo concreto y visible. | Puede dar una idea equivocada del tiempo que va a llevar el desarrollo real. |

### 7. Representación gráfica

![Modelo de Prototipos: App de transporte público](img/situacion3_prototipos.svg)

---

## Situación 4: Sistema de gestión hospitalaria

### 1. Modelo de Ciclo de Vida seleccionado

**Modelo en Espiral** (propuesto por Barry Boehm).

### 2. Justificación de la elección

- **Es un sistema crítico.** Maneja historias clínicas, internaciones, medicamentos y datos confidenciales de pacientes, y debe garantizar altos niveles de seguridad, disponibilidad, integridad y confiabilidad. Un error puede afectar la salud de las personas o exponer información privada.
- **El análisis de riesgos es lo que distingue al espiral.** Es el modelo que incluye en cada ciclo una etapa explícita de identificación y resolución de riesgos, y el enunciado dice que el equipo está evaluando riesgos: pérdida de información, accesos no autorizados, fallas de infraestructura e integración con otros sistemas.
- **El pedido de la institución coincide con los cuadrantes del espiral.** El hospital pide ciclos sucesivos con *planificación, evaluación de riesgos, desarrollo y validación* antes de avanzar a una nueva versión. Esas son las cuatro regiones del modelo.
- **Versiones sucesivas.** Cada vuelta del espiral produce una versión más completa del sistema, validada antes de seguir.
- **¿Por qué no el modelo iterativo?** El iterativo también trabaja con ciclos repetitivos (planifica, diseña, programa, prueba y entrega), pero no incluye una evaluación de riesgos obligatoria en cada ciclo. En un hospital, donde un fallo de seguridad o una pérdida de datos es grave, esa evaluación es indispensable, y es justamente lo que pide la institución.
- **Proyecto grande y complejo**, con integración a otros sistemas hospitalarios (laboratorio, farmacia, obras sociales, imágenes). El espiral está pensado para proyectos de este tamaño y combina el orden de la cascada con la repetición de ciclos del modelo iterativo.

### 3. Etapa actual del Ciclo de Vida

**Primera vuelta del espiral, cuadrante 2: Evaluación de alternativas, identificación y resolución de riesgos (Análisis de riesgos).**

**Fundamento:** el enunciado dice que el equipo *"se encuentra evaluando los riesgos relacionados con la pérdida de información, los accesos no autorizados, las fallas de infraestructura y la integración con otros sistemas hospitalarios"*. Esa es la actividad del segundo cuadrante. El primer cuadrante (objetivos y funcionalidades) ya se completó. Todavía no se desarrolló ni se validó ninguna versión, así que es la primera vuelta.

### 4. Etapas desarrolladas y actividades realizadas

| Etapa | Actividades realizadas |
|---|---|
| **Cuadrante 1, vuelta 1: Determinación de objetivos, alternativas y restricciones (Planificación)** *(finalizado)* | Definición de los objetivos iniciales del proyecto. Identificación de las funcionalidades principales: historias clínicas, internaciones, medicamentos, estudios médicos, turnos y datos de pacientes. Identificación de restricciones: seguridad, confidencialidad, disponibilidad permanente y requisitos legales sobre datos de salud (en Argentina, la Ley 26.529 de Derechos del Paciente e Historia Clínica y la Ley 25.326 de Protección de Datos Personales). Planteo de alternativas, por ejemplo desarrollo propio o adaptación de un sistema existente, y servidores propios o en la nube. |
| **Cuadrante 2, vuelta 1: Análisis de riesgos** *(en curso)* | Identificación de los riesgos principales: pérdida de información, accesos no autorizados, fallas de infraestructura e integración con otros sistemas. |

### 5. Etapas pendientes y actividades a realizar

| Etapa pendiente | Actividades que deberán realizarse |
|---|---|
| **Cuadrante 2: Análisis de riesgos** *(terminar)* | Evaluar la probabilidad y el impacto de cada riesgo y definir cómo reducirlo. Por ejemplo: copias de seguridad automáticas y servidores redundantes (pérdida de información), cifrado de datos, control de acceso por roles, autenticación segura y registro de auditoría (accesos no autorizados), plan de contingencia y fuentes de energía alternativas (fallas de infraestructura), prototipos de prueba con los sistemas externos usando estándares de intercambio de datos de salud (integración). Elegir la mejor alternativa. |
| **Cuadrante 3: Desarrollo y validación (ingeniería)** | Diseñar, programar y probar la primera versión del sistema con las funcionalidades planificadas para esta vuelta. Pruebas de seguridad, de soporte de muchos usuarios al mismo tiempo, de disponibilidad y de integración. |
| **Cuadrante 4: Evaluación del cliente y planificación de la próxima vuelta** | El hospital revisa y valida la versión desarrollada. Se registran observaciones, se decide si se continúa con el proyecto y se planifica la vuelta siguiente: nuevos objetivos y funcionalidades a sumar. |
| **Vueltas siguientes (V2, V3…)** | Repetir los cuatro cuadrantes en cada versión, agregando funcionalidades y resolviendo nuevos riesgos hasta completar el sistema. |
| **Implementación y mantenimiento** | Instalar los servidores y la versión final en el hospital, migrar los datos, configurar los equipos y capacitar al personal médico y administrativo. Mantenimiento **correctivo**, **preventivo** (monitoreo y copias de seguridad), **adaptativo** y **evolutivo**, con especial atención a las actualizaciones de seguridad. |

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

**Modelo Ágil**, aplicado mediante el marco de trabajo **Scrum**.

### 2. Justificación de la elección

El enunciado coincide con los principios del **Manifiesto Ágil (2001)** vistos en clase:

- **Adaptación al cambio.** Los directivos avisan que las necesidades de la institución pueden modificarse y generar nuevos requerimientos. En el modelo ágil se permiten *cambios en cualquier momento*.
- **Colaboración con el cliente.** Los directivos piden participar activamente durante todo el proceso. El modelo ágil se basa en la *comunicación constante con el usuario*.
- **Software funcionando antes que documentación excesiva.** Autenticación, estudiantes y docentes ya están implementados y en uso, con entregas frecuentes.
- **Ciclos cortos llamados sprints.** El equipo trabaja en períodos de dos semanas con objetivos y funcionalidades específicas para cada entrega, que en Scrum se llaman **Sprints**.
- **Revisión al final de cada período.** Los directivos revisan lo desarrollado y hacen observaciones (**revisión del Sprint**) y establecen nuevas prioridades, que se reflejan en el **Backlog del producto** (la lista priorizada de funcionalidades pendientes).
- **¿Por qué no el modelo incremental?** También entrega por partes, pero en el incremental el alcance y el orden de los incrementos se definen al principio. Acá las prioridades se redefinen al final de cada sprint según lo que pidan los directivos.

### 3. Etapa actual del Ciclo de Vida

**Desarrollo del Sprint actual, con el módulo de asistencias.**

**Fundamento:** el enunciado dice que *"el equipo está programando el módulo de asistencias, cuyo diseño fue aprobado al comienzo del período de trabajo actual"*. Entonces la planificación del Sprint ya se hizo, porque ahí se aprobó el diseño, y el equipo está construyendo la funcionalidad comprometida para este Sprint. Durante esta etapa se hacen reuniones diarias de seguimiento (*Daily Scrum*). Todavía no llegó la revisión con los directivos, que se hace al final del período.

### 4. Etapas desarrolladas y actividades realizadas

| Etapa | Actividades realizadas |
|---|---|
| **Creación del Backlog del producto** *(realizada; se actualiza siempre)* | Junto con los directivos se armó la lista priorizada de funcionalidades: autenticación, gestión de estudiantes, gestión de docentes, asistencias, calificaciones, horarios y comunicaciones institucionales. |
| **Sprints anteriores** *(finalizados)* | Uno o más Sprints completos (planificación, desarrollo, pruebas, revisión y retrospectiva) en los que se entregaron los módulos de **autenticación**, **gestión de estudiantes** y **gestión de docentes**, ya implementados. Al terminar cada uno, los directivos revisaron lo hecho, hicieron observaciones y fijaron las prioridades siguientes. |
| **Planificación del Sprint actual** *(finalizada)* | Se definió el objetivo del Sprint y se eligió el módulo de **asistencias** del Backlog del producto. Se dividió en tareas y se **aprobó su diseño**. |
| **Desarrollo del Sprint actual** *(en curso)* | Programación del módulo de asistencias con reuniones diarias de seguimiento (*Daily Scrum*). |

### 5. Etapas pendientes y actividades a realizar

| Etapa pendiente | Actividades que deberán realizarse |
|---|---|
| **Desarrollo del Sprint** *(terminar)* | Terminar la programación del módulo de asistencias, probarlo e integrarlo con los módulos de estudiantes y docentes. |
| **Revisión del Sprint** (*Sprint Review*) | Mostrar el módulo de asistencias a los directivos, recibir sus observaciones y actualizar el Backlog del producto con las nuevas prioridades o requerimientos que surjan. |
| **Retrospectiva del Sprint** (*Sprint Retrospective*) | El equipo analiza cómo trabajó durante el Sprint (qué salió bien, qué se puede mejorar) y define acciones de mejora para el próximo. |
| **Incremento entregado** | Poner el módulo de asistencias a disposición de los usuarios de la institución. |
| **Próximos Sprints** | Desarrollar los módulos de **calificaciones**, **horarios** y **comunicaciones institucionales**, en el orden que fijen los directivos, más los nuevos requerimientos que aparezcan. Cada Sprint repite el ciclo: planificación, desarrollo con reuniones diarias, revisión y retrospectiva. |
| **Mantenimiento y evolución** | Mantenimiento **correctivo**, **preventivo**, **adaptativo** y **evolutivo** sobre los módulos en uso. Los errores y mejoras se suman al Backlog del producto como nuevos elementos a priorizar. |

### 6. Ventajas y desventajas del modelo para este sistema

| Ventajas | Desventajas |
|---|---|
| **Alta capacidad de adaptación:** se adapta a los cambios en las necesidades de la institución sin rehacer todo el plan. | **Requiere clientes muy participativos:** los directivos deben estar disponibles todo el tiempo, algo difícil por sus otras responsabilidades. |
| **Mayor satisfacción del cliente:** los directivos ven avances concretos cada dos semanas y pueden corregir el rumbo a tiempo. | **Difícil estimar costos y tiempos:** no se sabe con precisión cuándo terminará el proyecto, porque el alcance cambia. |
| **Entrega de valor rápidamente:** las funciones más importantes se entregan primero y se empiezan a usar enseguida. | **Puede generar desorganización si no se gestiona bien:** si se agregan requerimientos todo el tiempo, el alcance puede crecer sin control. |
| **Detección temprana de problemas** gracias a las revisiones frecuentes. | **Menor documentación:** puede complicar el mantenimiento futuro del sistema. |
| **Mejora continua del producto y del equipo:** la retrospectiva permite mejorar en cada Sprint. | **Requiere gran compromiso del equipo.** Además, dos semanas pueden quedar cortas para módulos complejos como calificaciones. |

### 7. Representación gráfica

![Modelo Ágil (Scrum): Sistema de gestión educativa](img/situacion5_scrum.svg)

---

## Cuadro comparativo final

| Situación | Sistema | Modelo seleccionado | Etapa actual | Factor decisivo |
|---|---|---|---|---|
| 1 | Gestión veterinaria | **Cascada** | Diseño del Software | Requisitos completos, aprobados y sin cambios; entrega única en 6 meses. |
| 2 | Comercio electrónico | **Incremental** | Incremento 3 (carrito): programación | Uso del sistema antes de terminarlo; entregas progresivas por módulos. |
| 3 | App de transporte público | **Prototipos** (desechable) | Evaluación del prototipo por usuarios | Requisitos e interfaz sin definir; versión experimental sin base de datos. |
| 4 | Gestión hospitalaria | **Espiral** | Vuelta 1, cuadrante 2: análisis de riesgos | Sistema crítico; ciclos con planificación, riesgos, desarrollo y validación. |
| 5 | Gestión educativa | **Ágil (Scrum)** | Desarrollo del Sprint (módulo de asistencias) | Requisitos cambiantes, sprints de 2 semanas y revisión del cliente en cada entrega. |

---

## Bibliografía

- **YO UTILICE IA PROFE.** Claude (Anthropic), asistente de inteligencia artificial, utilizado como apoyo para elaborar este trabajo práctico (redacción, organización de la información y diagramas). Diciembre de 2026.
- Gareis, P. (2026). *Modelos y Sistemas. El Ciclo de Vida del Software* (Clase N.º 1). E.E.S. Técnica N.º 1 "Esteban Echeverría", 7°3.
- Gareis, P. (2026). *Modelos y Sistemas II. Caso de Uso* y *Diagrama de Entidad Relación (DER)* (material de cátedra). E.E.S. Técnica N.º 1 "Esteban Echeverría".
- Pressman, R. S. (2010). *Ingeniería del software: un enfoque práctico* (7.ª ed.). México: McGraw-Hill.
- Sommerville, I. (2011). *Ingeniería de software* (9.ª ed.). México: Pearson Educación.
- Boehm, B. W. (1988). A Spiral Model of Software Development and Enhancement. *Computer*, 21(5), 61-72. IEEE.
- Royce, W. W. (1970). Managing the Development of Large Software Systems. *Proceedings of IEEE WESCON*, 1-9.
- Beck, K. y otros (2001). *Manifiesto por el Desarrollo Ágil de Software*. Disponible en https://agilemanifesto.org/iso/es/manifesto.html
- Schwaber, K. y Sutherland, J. (2020). *La Guía de Scrum*. Disponible en https://scrumguides.org
