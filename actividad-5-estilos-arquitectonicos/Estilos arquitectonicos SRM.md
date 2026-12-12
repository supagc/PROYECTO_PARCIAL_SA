# Actividad 5. Estilos arquitectónicos de la plataforma SRM

La plataforma de Gestión de Relaciones con Proveedores (SRM) se analiza mediante cinco alternativas arquitectónicas: monolítica, microservicios, hexagonal, tres capas y cebolla. El propósito es comparar la organización de los componentes, las dependencias entre ellos y la distribución de responsabilidades, considerando los requerimientos funcionales y no funcionales establecidos en el RFP de La Organización, S.A. y las decisiones de referencia de la arquitectura 4+1 desarrollada en la Actividad 4.

## Base común de las propuestas

Las cinco alternativas conservan los ocho módulos del glosario: Autenticación y acceso, Portal de proveedores, Gestión de categorías, Gestión de eventos, Gestión de subastas, Gestión de operaciones y bodegas, Gestión de documentos, y Reportería e información. Se mantienen React + Vite para la interfaz web, NestJS para el backend (parte del sistema que procesa las solicitudes), Nginx como proxy inverso (punto que recibe y dirige las solicitudes), PostgreSQL para la base de datos, Amazon ElastiCache (Redis) para sesiones y caché (datos de consulta frecuente almacenados temporalmente), y Amazon S3 para archivos. RabbitMQ se incorpora únicamente en microservicios como bus de eventos, en concordancia con la alternativa de mensajería contemplada en la vista de desarrollo 4+1. El balanceador y la infraestructura de ejecución se mantienen como referencia de la vista física de la Actividad 4, sin reproducir su topología en los diagramas de componentes.

Las integraciones representadas comprenden Google y Microsoft Entra ID para autenticación, el sistema financiero (ERP), el sistema de gestión de eventos e información de seguridad (SIEM) para auditoría, el servicio de sincronización de relojes (NTP) y el almacén de datos y herramientas de inteligencia de negocios (BI). En cuatro estilos, PostgreSQL utiliza una base principal para escrituras y consultas que requieren información actualizada, y una réplica de solo lectura (Read Replica) para reportería y BI. Microservicios propone un modelo de lectura consolidado alimentado por eventos, que deberá satisfacer RF-08.4 a RF-08.6. Las integraciones del RFP no representadas gráficamente conservan su alcance funcional.

### Escenario común de evaluación

El escenario corresponde al registro de una nueva versión de cotización antes del cierre del evento. Se verifica la sesión, los permisos, la habilitación del proveedor y el estado del evento, utilizando la hora oficial del servidor sincronizada por NTP (RF-04.3 y RNF-13). Como decisión de diseño, se propone una validación inicial (t1) y otra definitiva (t2). Esta última deberá comprobar la hora oficial y el estado vigente del evento al registrar la versión en la base principal, coordinando el registro con el cierre y evitando conflictos entre solicitudes simultáneas. Si no se cumple el límite, se rechaza la modificación y se descartan los archivos temporales. Las versiones anteriores permanecen intactas y cada versión aceptada genera un comprobante de recepción con número de versión, sello de tiempo y hash (valor calculado a partir de los datos para verificar su integridad), conforme a RF-04.5 a RF-04.7.

Como decisiones de diseño, la caché y la réplica o modelo de lectura no se utilizan para validar el cierre, y las ofertas no se almacenan en caché. El acceso a su contenido se restringe antes del cierre conforme a RF-04.8, incluso desde BI. La auditoría se conserva de forma inalterable y se exporta al SIEM sin divulgar las ofertas (RNF-06).

Los objetivos de disponibilidad del 99,5 % y del 99,9 % en ventanas programadas, tiempo objetivo de recuperación (RTO) de cuatro horas y punto objetivo de recuperación (RPO) de una hora son valores propuestos por el RFP (RNF-08 y RNF-09), no resultados comprobados. En todas las alternativas se requieren redundancia, respaldos cifrados, pruebas de recuperación y carga, cifrado en tránsito y reposo, mínimo privilegio y auditoría (RNF-02, RNF-05, RNF-06, RNF-10 y RNF-12). El plan de salida debe preservar los datos, relaciones y archivos originales, contemplar su exportación en formatos abiertos y el borrado certificado (RNF-15). Los modelos de despliegue ofrecidos se deben evaluar y cotizar por separado (RNF-16).

## 1. Arquitectura monolítica

### 1.1 Organización de los módulos

La arquitectura monolítica integra los ocho módulos funcionales dentro de una única aplicación NestJS, que constituye una unidad de despliegue del backend. Los módulos se comunican mediante invocaciones locales y comparten los mecanismos de persistencia. Esta organización facilita la coordinación de las operaciones de negocio sin comunicación remota entre módulos.

![Diagrama de componentes de la arquitectura monolítica](./01-Monolítico.png)

_**Figura 1.** Diagrama de componentes de la arquitectura monolítica._

Portal de proveedores, Gestión de eventos y Gestión de operaciones y bodegas utilizan funcionalidades de Gestión de categorías. Gestión de eventos, Gestión de subastas y Gestión de operaciones y bodegas mantienen dependencias con Gestión de documentos. El acceso a datos compartido centraliza los repositorios, las consultas de reportería y el almacenamiento documental. Autenticación y acceso integra los proveedores de identidad, y Gestión de documentos contempla la comunicación con el ERP.

### 1.2 Caché, sesiones, lectura/escritura y proxy inverso

**Caché:** se encuentra en Amazon ElastiCache (Redis). Gestión de categorías y Gestión de eventos la utilizan para consultar información frecuente, sin almacenar el contenido de las ofertas.

**Sesiones:** se almacenan en Amazon ElastiCache (Redis) y son administradas por Autenticación y acceso.

**Separación de lectura y escritura:** los módulos de negocio utilizan los repositorios compartidos para registrar, actualizar y consultar información que requiere consistencia inmediata en la base principal de PostgreSQL. Reportería e información utiliza las consultas de lectura sobre la Read Replica, a la que también acceden las herramientas de BI autorizadas.

**Proxy inverso:** Nginx se encuentra entre la interfaz web y la aplicación NestJS. Recibe las solicitudes de los usuarios del SRM y las dirige al backend.

Adicionalmente, Gestión de subastas utiliza Redis Pub/Sub para las actualizaciones en tiempo real (RF-05.14). Los documentos y expedientes se almacenan en Amazon S3.

### 1.3 Flujo de una petición completa

El proveedor envía la solicitud mediante Nginx. Gestión de eventos solicita a Autenticación y acceso validar la sesión y los permisos, consulta el estado del proveedor mediante Portal de proveedores y obtiene el evento, su habilitación y el cierre de la base principal. Si la validación inicial es satisfactoria, Gestión de documentos almacena los archivos en S3 y devuelve sus referencias y hash.

Los repositorios compartidos ejecutan una transacción local para verificar definitivamente las condiciones de cierre y registrar la nueva versión. Si la operación se acepta, se devuelve el comprobante de recepción. De lo contrario, se rechaza el registro y se descartan los archivos temporales. El resultado se registra en la bitácora y se exporta al SIEM.

### 1.4 Ventajas, desventajas y riesgos

**Ventajas:** las invocaciones locales entre módulos simplifican la comunicación y facilitan el manejo de transacciones. El despliegue de una sola aplicación reduce la complejidad operativa y facilita las pruebas de integración y la depuración. Las invocaciones internas también reducen la latencia de comunicación entre módulos.

**Desventajas:** los repositorios y la persistencia compartidos incrementan el acoplamiento. Los cambios pueden requerir desplegar nuevamente toda la aplicación y los módulos no se escalan por separado.

**Riesgos frente a los RNF:**

- **Disponibilidad (RNF-08 y RNF-09):** una falla del backend puede afectar a todos los módulos. Se propone ejecutar varias instancias detrás del balanceador, mantener las sesiones en Redis y comprobar los mecanismos de recuperación de la base de datos.
- **Picos de carga (RNF-12):** las solicitudes de cotización pueden competir por los mismos recursos con los demás módulos. Se requiere aumentar los recursos del backend completo, dimensionar PostgreSQL y realizar pruebas de carga antes de los cierres.
- **Seguridad (RNF-02, RNF-05 y RNF-06):** una vulnerabilidad puede afectar recursos compartidos. Se requieren controles de acceso por rol, cifrado y una bitácora inalterable exportada al SIEM.
- **Plan de salida (RNF-15 y RNF-16):** la persistencia centralizada facilita la exportación, pero una migración incompleta puede ocasionar pérdida de relaciones, versiones o expedientes. Se debe verificar la integridad de los datos y archivos exportados en formatos abiertos, así como el borrado certificado posterior.

## 2. Arquitectura de microservicios

### 2.1 Organización de los módulos

En la propuesta, los ocho módulos se organizan como microservicios independientes, con responsabilidades delimitadas y persistencia bajo su propiedad exclusiva. El API Gateway, desarrollado con NestJS, proporciona acceso a sus interfaces. La agrupación del SRM es lógica y no constituye una única unidad de despliegue.

![Diagrama de componentes de la arquitectura de microservicios](./02-Microservicios.png)

_**Figura 2.** Diagrama de componentes de la arquitectura de microservicios._

Autenticación y acceso administra la identidad y los roles. Portal de proveedores gestiona los proveedores y sus expedientes. Gestión de categorías administra el catálogo, Gestión de eventos se encarga de los eventos y las ofertas, y Gestión de subastas administra las subastas. Gestión de operaciones y bodegas gestiona la información operativa, Gestión de documentos administra los documentos y Reportería e información mantiene el modelo de lectura consolidado. Cada servicio utiliza su base o esquema PostgreSQL de acceso exclusivo, sin consultas directas a los datos ajenos. Portal de proveedores y Gestión de documentos administran sus respectivos espacios en S3. El Gateway coordina las llamadas de la operación analizada, mientras RabbitMQ transporta los eventos. Las reglas de negocio permanecen en los servicios responsables.

### 2.2 Caché, sesiones, lectura/escritura y proxy inverso

**Caché:** se encuentra en Amazon ElastiCache (Redis) y es utilizada por Gestión de categorías y Gestión de eventos para consultas frecuentes, sin almacenar el contenido de las ofertas.

**Sesiones:** se almacenan en Redis bajo la responsabilidad de Autenticación y acceso. Este microservicio administra y valida las sesiones de los usuarios.

**Separación de lectura y escritura:** cada microservicio registra, actualiza y consulta información consistente en su propio esquema o base de datos PostgreSQL. Reportería e información utiliza un modelo de lectura consolidado, actualizado mediante los eventos publicados por los servicios en RabbitMQ. Las herramientas de BI autorizadas consultan este modelo mediante la interfaz de lectura. Esta alternativa sustituye la Read Replica convencional de la arquitectura 4+1 para las consultas de reportería.

**Proxy inverso:** Nginx recibe las solicitudes de la interfaz web y las dirige al API Gateway, que proporciona acceso a las interfaces de los microservicios.

Gestión de subastas utiliza Redis Pub/Sub para las actualizaciones en tiempo real. RabbitMQ cumple una función diferente: permite la comunicación asíncrona entre servicios, sin que el emisor deba esperar a que el destinatario termine de procesar el mensaje.

### 2.3 Flujo de una petición completa

La solicitud llega al Gateway mediante Nginx. El Gateway invoca Autenticación y acceso para validar la sesión y los permisos. Luego consulta Portal de proveedores y solicita a Gestión de eventos verificar la habilitación, el estado y el cierre. Si procede, invoca Gestión de documentos para almacenar los archivos en S3 y obtener referencias y hash.

Gestión de eventos valida definitivamente el cierre y registra la versión en una transacción local sobre su persistencia. Si la operación se rechaza, el Gateway solicita descartar los archivos cargados durante la operación rechazada. Si se confirma, se devuelve el comprobante de recepción y se publica un evento en RabbitMQ para actualizar Reportería, sin esperar su procesamiento. Antes del cierre solo se difunden metadatos permitidos. El contenido de las ofertas podrá incorporarse a la reportería autorizada después del cierre. Como medida de diseño, se propone verificar la entrega de los mensajes y evitar que un evento recibido más de una vez genere registros duplicados en reportería. La auditoría correspondiente se exporta al SIEM.

### 2.4 Ventajas, desventajas y riesgos

**Ventajas:** cada microservicio puede desplegarse y escalarse de forma independiente. La propiedad de los datos favorece el aislamiento entre módulos y permite asignar recursos adicionales a los servicios que reciben mayor demanda.

**Desventajas:** aumenta la complejidad de la comunicación, la coordinación de datos, las pruebas de integración y el monitoreo de los servicios. También requiere mayor esfuerzo para administrar RabbitMQ y los despliegues independientes.

**Riesgos frente a los RNF:**

- **Disponibilidad (RNF-08 y RNF-09):** una falla del Gateway o de alguno de los servicios necesarios para registrar una cotización puede impedir la operación completa. Se propone utilizar varias instancias, límites de espera y mecanismos de recuperación para los servicios críticos y sus datos.
- **Picos de carga (RNF-12):** Gestión de eventos, Gestión de documentos y Gestión de subastas pueden recibir recursos adicionales de manera independiente. Sin embargo, el Gateway, PostgreSQL y la mensajería pueden convertirse en puntos de saturación. Se requieren pruebas de carga y dimensionamiento de estos recursos.
- **Seguridad (RNF-02, RNF-05 y RNF-06):** la comunicación entre servicios aumenta los puntos de acceso que deben protegerse. Se requiere cifrar el tráfico, limitar los permisos de cada servicio y consolidar las bitácoras en el SIEM. El modelo de lectura debe proteger la confidencialidad de las ofertas.
- **Plan de salida (RNF-15 y RNF-16):** la distribución de los datos entre esquemas y espacios de almacenamiento incrementa el riesgo de perder relaciones durante una migración. Se propone coordinar las exportaciones en formatos abiertos, conservar los identificadores y archivos originales y verificar el borrado certificado. Una instalación local también requiere administrar el Gateway, la mensajería y los servicios.

## 3. Arquitectura hexagonal (puertos y adaptadores)

### 3.1 Organización de los módulos

La arquitectura hexagonal sitúa las reglas de negocio y los ocho módulos del SRM, representados como casos de uso, dentro de un núcleo independiente de las tecnologías de infraestructura. Las interacciones externas se realizan mediante puertos definidos por el núcleo (interfaces que establecen las operaciones disponibles o requeridas) y adaptadores que conectan dichos puertos con las tecnologías concretas.

![Diagrama de componentes de la arquitectura hexagonal](./03-Hexagonal.png)

_**Figura 3.** Diagrama de componentes de la arquitectura hexagonal._

Los adaptadores primarios comprenden la interfaz REST y WebSocket de NestJS y el adaptador de planificación, que utilizan IComandos, IConsultas e ITareas. Los adaptadores secundarios implementan los contratos de persistencia, lectura, sesiones, caché, difusión, almacenamiento documental, reloj, identidad, ERP y auditoría. De este modo, las implementaciones tecnológicas dependen de las interfaces definidas por el núcleo, no a la inversa.

### 3.2 Caché, sesiones, lectura/escritura y proxy inverso

**Caché:** se encuentra en Amazon ElastiCache (Redis). Gestión de categorías y Gestión de eventos acceden a ella mediante ICaché, implementada por el adaptador de Redis. El núcleo permanece independiente de la tecnología de almacenamiento.

**Sesiones:** se almacenan en Redis y son administradas por Autenticación y acceso mediante ISesiones, implementada por el mismo adaptador.

**Separación de lectura y escritura:** el adaptador de PostgreSQL implementa IRepositorio e ILectura. Los módulos que necesitan registrar, actualizar o consultar información consistente utilizan IRepositorio para acceder a la base principal. Reportería e información utiliza ILectura para consultar la Read Replica. Las herramientas de BI autorizadas también consultan la réplica.

**Proxy inverso:** Nginx se encuentra entre la interfaz web y el adaptador web. Recibe las solicitudes de los usuarios y las dirige al adaptador, que se comunica con el núcleo mediante los puertos de entrada.

Gestión de subastas utiliza Redis Pub/Sub mediante IDifusión. El almacenamiento documental se solicita mediante IAlmacenObjetos y la hora oficial mediante IReloj.

### 3.3 Flujo de una petición completa

La petición llega al adaptador web a través de Nginx e ingresa al caso de uso de Gestión de eventos mediante IComandos. Se validan la sesión y los permisos mediante Autenticación y acceso e ISesiones. Se consulta el estado del proveedor y el evento mediante IRepositorio. El caso de uso obtiene la hora por IReloj y el modelo de dominio evalúa las condiciones de habilitación y cierre.

Si la operación procede, Gestión de documentos almacena los archivos mediante IAlmacenObjetos y devuelve sus referencias y hash. El dominio establece la nueva versión e IRepositorio permite registrarla mediante el adaptador PostgreSQL, responsable de la validación definitiva y el registro mediante una transacción de base de datos. Si no se cumple el cierre, se rechaza y se descartan los archivos temporales. Si se confirma, se devuelve el comprobante de recepción. IBitácora permite registrar la auditoría. Las reglas permanecen en el núcleo y las operaciones tecnológicas se solicitan por contratos.

### 3.4 Ventajas, desventajas y riesgos

**Ventajas:** la independencia del núcleo permite probar las reglas de negocio utilizando adaptadores de prueba, como un reloj que simula diferentes horas de cierre. La separación también facilita sustituir tecnologías sin modificar directamente los casos de uso.

**Desventajas:** requiere esfuerzo adicional para definir y mantener los puertos y adaptadores. Se debe evitar que los casos de uso dependan directamente de las tecnologías externas. En la variante propuesta, los módulos comparten una unidad de despliegue del backend.

**Riesgos frente a los RNF:**

- **Disponibilidad (RNF-08 y RNF-09):** una falla del backend o de un adaptador crítico puede interrumpir varias funcionalidades. Se propone replicar la aplicación y establecer mecanismos de recuperación en sus dependencias externas, con pruebas de recuperación.
- **Picos de carga (RNF-12):** al compartir el backend, el escalado se realiza de manera conjunta. Los adaptadores de persistencia y almacenamiento pueden saturarse durante los cierres, por lo que se requieren pruebas de carga y recursos suficientes en PostgreSQL y S3.
- **Seguridad (RNF-02, RNF-05 y RNF-06):** los puertos permiten separar las responsabilidades de autorización y auditoría, pero no garantizan por sí mismos su cumplimiento. Se deben verificar los permisos, el cifrado y el registro inalterable de las operaciones en las implementaciones correspondientes.
- **Plan de salida (RNF-15 y RNF-16):** sustituir tecnologías mediante adaptadores facilita la migración. No obstante, un adaptador incompatible puede alterar los datos o las reglas de negocio. Se requieren pruebas de compatibilidad, exportación en formatos abiertos, preservación de archivos y borrado certificado.

## 4. Arquitectura de tres capas

### 4.1 Organización de los módulos

El SRM se organiza en tres capas lógicas: presentación, lógica de negocio y acceso a datos. En esta variante el backend constituye una unidad de despliegue. La interfaz web se ejecuta en el navegador. La separación corresponde a la organización lógica del código en capas, y no implica que existan tres servidores o niveles físicos independientes. Las dependencias se dirigen de la presentación hacia el negocio y de este hacia el acceso a datos.

![Diagrama de componentes de la arquitectura de tres capas](./04-Tres%20capas.png)

_**Figura 4.** Diagrama de componentes de la arquitectura de tres capas._

La presentación agrupa React + Vite, los controladores REST y el canal WebSocket. La capa de negocio contiene los ocho módulos y sus reglas. La capa de acceso a datos centraliza los repositorios, los gestores de sesiones y documentos, los clientes de caché y Pub/Sub, y los conectores externos y de reloj. Las interfaces entre capas establecen la comunicación sin acceso directo de presentación a los almacenes.

### 4.2 Caché, sesiones, lectura/escritura y proxy inverso

**Caché:** se encuentra en Amazon ElastiCache (Redis). Gestión de categorías y Gestión de eventos la utilizan mediante ICaché, implementada por el cliente de caché de la capa de acceso a datos.

**Sesiones:** se almacenan en Redis. Autenticación y acceso las administra mediante ISesiones, implementada por el gestor de sesiones de la capa de acceso a datos.

**Separación de lectura y escritura:** los repositorios se ubican en la capa de acceso a datos. Los módulos de negocio utilizan los repositorios de escritura y lectura consistente para acceder a la base principal de PostgreSQL. Reportería e información utiliza los repositorios de lectura que consultan la Read Replica. Las herramientas de BI autorizadas también consultan la réplica.

**Proxy inverso:** Nginx se encuentra antes de la capa de presentación. Recibe las solicitudes del navegador y las dirige a los componentes de presentación, sin acceder directamente a la lógica de negocio ni a la persistencia.

Gestión de subastas utiliza IDifusión mediante el cliente Pub/Sub de la capa de acceso a datos. El gestor de documentos accede a Amazon S3 y los conectores externos integran identidad, ERP, SIEM y la hora oficial del servidor.

### 4.3 Flujo de una petición completa

La interfaz web envía la solicitud a través de Nginx a los controladores REST, que invocan Gestión de eventos mediante INegocio. La capa de negocio valida la sesión, los permisos y el estado del proveedor. Las consultas al evento y su habilitación se realizan mediante los repositorios sobre la base principal. La hora oficial se obtiene por los conectores de acceso a datos y se evalúan las condiciones de cierre.

Gestión de documentos solicita al gestor de documentos almacenar los archivos en S3. Gestión de eventos prepara la nueva versión y solicita su registro a los repositorios, que ejecutan la validación definitiva e inserción transaccional. Si se acepta, el comprobante de recepción se devuelve por las capas de negocio y presentación. En caso contrario, se rechaza la operación y se descartan los archivos temporales. Los conectores permiten registrar y exportar la auditoría. La presentación no accede directamente a PostgreSQL, Redis ni S3.

### 4.4 Ventajas, desventajas y riesgos

**Ventajas:** la separación de presentación, lógica de negocio y acceso a datos facilita la organización del código, el mantenimiento y las pruebas por capa. La variante de despliegue único presenta menor complejidad operativa que los microservicios.

**Desventajas:** los cambios en las interfaces de acceso a datos pueden afectar la lógica de negocio. Los módulos comparten el backend y no se pueden escalar por separado en esta propuesta.

**Riesgos frente a los RNF:**

- **Disponibilidad (RNF-08 y RNF-09):** una falla de una capa del backend puede afectar a las demás. Se propone ejecutar varias instancias de la aplicación y comprobar los mecanismos de recuperación de sus dependencias.
- **Picos de carga (RNF-12):** la capa de acceso a datos concentra las operaciones de persistencia y puede saturarse durante los cierres. Se debe dimensionar PostgreSQL, aumentar los recursos del backend completo y realizar pruebas de carga.
- **Seguridad (RNF-02, RNF-05 y RNF-06):** el acceso indebido a la capa de datos puede omitir las validaciones de negocio. Se debe restringir el acceso directo a la persistencia, aplicar permisos y cifrado, y registrar las operaciones en una bitácora inalterable.
- **Plan de salida (RNF-15 y RNF-16):** centralizar el acceso a datos facilita identificar la información que se debe exportar. Sin embargo, sustituir la tecnología puede requerir cambios en las interfaces y pruebas de la lógica de negocio. Se debe preservar la información y los archivos originales, exportarlos en formatos abiertos y verificar su borrado certificado.

## 5. Arquitectura cebolla (Onion)

### 5.1 Organización de los módulos

La arquitectura cebolla organiza el software alrededor del modelo de dominio. A diferencia de la hexagonal, que destaca puertos y adaptadores en el límite del núcleo, este estilo enfatiza la separación entre modelo de dominio, servicios de dominio, casos de uso e infraestructura, con dependencias de código hacia el interior.

![Diagrama de componentes de la arquitectura cebolla](./05-Cebolla.png)

_**Figura 5.** Diagrama de componentes de la arquitectura cebolla._

El primer anillo contiene entidades, como Evento y Oferta, y objetos de valor, que representan datos del negocio sin una identidad propia. El segundo agrupa los servicios de dominio y los contratos IRepositorio e IReloj. El tercer anillo contiene los ocho módulos como casos de uso y los contratos de aplicación para sesiones, identidad, auditoría, objetos, ERP, caché, difusión y consultas. El cuarto integra los adaptadores web, de planificación y de infraestructura. Las dependencias se orientan hacia las interfaces y reglas de las capas interiores, independientemente del sentido de los mensajes durante la ejecución.

### 5.2 Caché, sesiones, lectura/escritura y proxy inverso

**Caché:** se encuentra en Amazon ElastiCache (Redis). Gestión de categorías y Gestión de eventos, ubicados en el anillo de aplicación, la utilizan mediante ICaché. El adaptador de Redis implementa este contrato en el anillo de infraestructura.

**Sesiones:** se almacenan en Redis y son administradas por Autenticación y acceso mediante ISesiones, definido en aplicación e implementado en infraestructura.

**Separación de lectura y escritura:** el adaptador de PostgreSQL, ubicado en infraestructura, implementa IRepositorio, definido en dominio, e IConsultaLectura, definido en aplicación. Los módulos que requieren registrar, actualizar o consultar información consistente utilizan IRepositorio para acceder a la base principal. Reportería e información utiliza IConsultaLectura para consultar la Read Replica, también disponible para BI autorizado.

**Proxy inverso:** Nginx se encuentra fuera de los anillos de la aplicación y recibe las solicitudes de la interfaz web. Las dirige al adaptador web del anillo de infraestructura y presentación, que invoca los casos de uso del anillo de aplicación.

Gestión de subastas utiliza Redis Pub/Sub mediante el contrato IDifusión de subastas. Los adaptadores de infraestructura proporcionan acceso a los documentos, las integraciones externas y el reloj oficial sin introducir dependencias tecnológicas en el dominio.

### 5.3 Flujo de una petición completa

La petición ingresa por Nginx y el adaptador web hacia Gestión de eventos en aplicación. El caso de uso solicita la validación de sesión y permisos y consulta el proveedor y el evento mediante los contratos interiores. Los servicios de dominio obtienen la hora por IReloj y aplican las reglas del modelo de dominio para evaluar la habilitación y el cierre.

Si la solicitud es válida, Gestión de documentos almacena los archivos mediante IAlmacenObjetos. Los servicios de dominio coordinan la creación de la nueva versión y su registro mediante IRepositorio. El adaptador PostgreSQL ejecuta la validación definitiva y el registro mediante una transacción de base de datos. Si se confirma, el comprobante de recepción retorna por aplicación y presentación. Si se rechaza, se descartan los archivos temporales. La auditoría se registra mediante IBitácora. La regla de cierre permanece en las capas interiores y la ejecución de la transacción corresponde a infraestructura.

### 5.4 Ventajas, desventajas y riesgos

**Ventajas:** la separación del modelo de dominio, los servicios de dominio y los casos de uso facilita probar las reglas de negocio sin depender de la infraestructura. La dirección de las dependencias favorece el mantenimiento y la sustitución de tecnologías externas.

**Desventajas:** la organización en cuatro anillos exige mayor esfuerzo inicial para definir los contratos y separar las responsabilidades. La variante propuesta mantiene una sola unidad de despliegue del backend, sin escalado independiente por módulo.

**Riesgos frente a los RNF:**

- **Disponibilidad (RNF-08 y RNF-09):** una falla del backend o de un recurso externo crítico puede afectar varias funcionalidades. Se propone utilizar varias instancias y comprobar los mecanismos de recuperación de los datos y servicios externos.
- **Picos de carga (RNF-12):** las invocaciones entre anillos son locales, pero la persistencia y el almacenamiento pueden saturarse durante los cierres. Se requiere aumentar los recursos del backend completo, dimensionar sus dependencias y realizar pruebas de carga.
- **Seguridad (RNF-02, RNF-05 y RNF-06):** las reglas de cierre y versionado se concentran en el dominio, pero una implementación incorrecta de los contratos de seguridad puede permitir accesos indebidos. Se deben comprobar la autorización, el cifrado y el registro inalterable de auditoría.
- **Plan de salida (RNF-15 y RNF-16):** ubicar las tecnologías en el anillo exterior facilita su reemplazo, aunque no elimina los riesgos de pérdida de datos durante una migración. Se requiere comprobar la compatibilidad de los nuevos adaptadores, exportar los datos y archivos originales en formatos abiertos y verificar el borrado certificado.

## 6. Comparación de los estilos arquitectónicos

La comparación se realiza sobre las cinco variantes modeladas. La arquitectura monolítica, hexagonal, de tres capas y cebolla comparten una unidad de despliegue del backend, por decisión de diseño. Los microservicios se despliegan de forma independiente. Por tanto, los estilos no se consideran mutuamente excluyentes: un monolito o un microservicio puede organizar su código mediante capas, puertos y adaptadores o anillos de dominio.

| Criterio | Monolítica | Microservicios | Hexagonal | Tres capas | Cebolla |
| --- | --- | --- | --- | --- | --- |
| Acoplamiento | Alto entre módulos y persistencia compartida. | Menor entre servicios. Depende de contratos y eventos. | Medio-bajo respecto a infraestructura, con módulos en un mismo proceso. | Medio-alto por dependencias descendentes y módulos compartidos. | Medio-bajo respecto a infraestructura, con dependencias hacia el dominio. |
| Escalabilidad | Conjunta del backend. | Independiente por servicio. | Conjunta del backend propuesto. | Conjunta del backend propuesto. | Conjunta del backend propuesto. |
| Complejidad operativa | Baja, en términos relativos. | Alta: Gateway, mensajería, despliegue, monitoreo y registro de actividad por servicio. | Baja en operación, con mayor abstracción en el código. | Baja en la variante de despliegue único. | Baja en operación, con mayor organización interna. |
| Facilidad de prueba | Media-alta, con integración sencilla y menor aislamiento. | Media, con pruebas de servicios y contratos distribuidos. | Alta, mediante la sustitución de adaptadores y las pruebas del núcleo. | Media-alta, con pruebas por capa. | Alta, con pruebas aisladas del dominio y los casos de uso. |
| Tiempo de entrega | Corto: menor esfuerzo inicial de integración y despliegue. | Largo: servicios, interfaces, mensajería y pruebas distribuidas. | Medio: definición de puertos y adaptadores. | Corto: separación convencional de responsabilidades. | Medio-largo: definición de anillos y contratos del dominio. |
| Costo | Bajo: menor complejidad inicial de desarrollo y operación. | Alto: mayor esfuerzo de integración, infraestructura y operación. | Medio: esfuerzo adicional de desarrollo de interfaces y adaptadores. | Bajo: estructura lógica y despliegue simplificados. | Medio: mayor esfuerzo inicial de diseño y organización del código. |

Los resultados son valoraciones cualitativas de las alternativas propuestas, considerando el mismo alcance funcional y condiciones comparables de implementación. El tiempo de entrega corresponde al esfuerzo relativo para desarrollar, integrar, probar y desplegar la plataforma SRM. El costo considera el desarrollo inicial, la infraestructura y la operación. Estas clasificaciones no representan plazos de implementación confirmados, mediciones de desempeño ni costos cotizados. Aunque los microservicios presentan mayor complejidad inicial en esta propuesta, sus despliegues independientes pueden agilizar las entregas posteriores de cada servicio. La escalabilidad conjunta no implica que una arquitectura sea incapaz de atender un volumen elevado de solicitudes, sino que requiere aumentar los recursos de toda la aplicación en lugar de hacerlo por módulo.

## 7. Recomendación arquitectónica

Se recomienda la arquitectura de microservicios como alternativa para el SRM, considerando la necesidad de atender cargas variables durante los cierres de eventos y las subastas, así como la evolución independiente de los módulos. Se propone aplicar los principios de puertos y adaptadores dentro de los servicios que concentran reglas de negocio complejas, sin modificar la organización distribuida del sistema. Esta combinación es compatible con la arquitectura 4+1 de referencia, que contempla un API Gateway y componentes diferenciados por responsabilidad.

La principal justificación corresponde a RNF-12 y RNF-08: el escalado independiente permite asignar recursos a Gestión de eventos, Gestión de documentos y Gestión de subastas según su demanda. Sin embargo, alcanzar los objetivos propuestos de disponibilidad mensual del 99,5 % y del 99,9 % durante las ventanas programadas requiere dimensionamiento, redundancia y pruebas de carga y recuperación. El estilo no garantiza estos valores automáticamente. También deben contemplarse los objetivos de recuperación propuestos de tiempo objetivo de recuperación (RTO) de cuatro horas y punto objetivo de recuperación (RPO) de una hora (RNF-09), sujetos a la confirmación indicada en el RFP.

La gestión de cotizaciones mantiene la decisión de cierre y la persistencia de las versiones bajo responsabilidad de Gestión de eventos, mediante una transacción local y la hora oficial del servidor (RF-04.5 y RNF-13). La mensajería asíncrona se utiliza para alimentar el modelo de lectura de reportería, no para delegar la decisión de aceptación de una cotización. Este modelo, respaldado por la decisión de incorporar RabbitMQ, constituye una variante respecto a la réplica de lectura de la arquitectura 4+1. Su adopción requiere asegurar que los cambios registrados por los servicios se reflejen posteriormente en reportería, que los mensajes se entreguen sin generar duplicados y que el acceso a los datos sea autorizado. Estas son medidas propuestas para la variante de microservicios.

El despliegue independiente facilita la evolución de los componentes, pero las actualizaciones sin interrupción deben planificarse y comprobarse, respetando las ventanas de eventos y subastas (RNF-20). Las interfaces REST y los mecanismos de integración deberán mantener contratos documentados y controles de autenticación, conforme a RNF-18. El RNF-20 se considera porque figura en el RFP completo, aunque el enunciado de la fase sintetiza los RNF hasta el 19.

La alternativa presenta un mayor costo inicial y operativo, asociado a la administración de servicios, mensajería, monitoreo y recuperación distribuida. Para reducir el riesgo se propone una implantación por etapas, priorizando los servicios que intervienen en la cotización y manteniendo la cobertura final de los ocho módulos. El plan de salida debe incluir la exportación coordinada de los datos y documentos en formatos abiertos, la preservación de identificadores y relaciones, y el borrado certificado posterior (RNF-15). Los modelos de despliegue que se ofrezcan deberán evaluarse y cotizarse por separado (RNF-16).

Si la evaluación económica y operativa determina que la complejidad de los microservicios no resulta sostenible, la arquitectura hexagonal con despliegue único constituye una alternativa razonable. Permite conservar la independencia de las reglas de negocio respecto a la infraestructura y facilita una separación posterior de componentes, aunque no proporciona por sí sola el escalado independiente de los módulos. La selección definitiva deberá sustentarse en la capacidad operativa, las pruebas de rendimiento y el cumplimiento de los requisitos del RFP.

## Documentos de referencia

- Enunciado del Proyecto Software Asistido por IA – Fase 1: Plataforma SRM, Actividad 5.
- RFP – Plataforma de Gestión de Relaciones con Proveedores (SRM), especialmente RF-01, RF-04, RF-05, RF-08 y secciones 13 y 14.
- Arquitectura 4+1 de la plataforma SRM, Actividad 4: vistas de desarrollo, procesos, física y escenarios.
- Glosario común y planificación del proyecto.
- Diagramas definitivos de componentes de la Actividad 5, archivo `Estilos arquitectonicos.drawio`.
