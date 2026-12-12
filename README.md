<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/portada-oscuro.svg">
  <img src="assets/portada-claro.svg" width="100%" alt="Arturo Chavarría, desarrollador web full stack. Plano con seis cuartos: Móvil, Interfaz, Servidor, Datos, Pruebas y Despliegue.">
</picture>

Desarrollo aplicaciones web y móviles de punta a punta: la pantalla, el servidor, la base de datos y las pruebas. Trabajo sobre todo con **Laravel**, **React**, **Kotlin** y **.NET**. Soy de Costa Rica y tengo un diplomado de la Universidad Nacional (UNA).

<a href="https://www.linkedin.com/in/arturo-chavarr%C3%ADa-755132322/"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/boton-linkedin-oscuro.svg"><img src="assets/boton-linkedin-claro.svg" height="44" alt="LinkedIn"></picture></a>&nbsp;
<a href="#proyectos"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/boton-proyectos-oscuro.svg"><img src="assets/boton-proyectos-claro.svg" height="44" alt="Ver proyectos"></picture></a>&nbsp;
<a href="https://github.com/search?q=author%3AArturo2607+is%3Apr+is%3Amerged+repo%3ADeibisGM%2Fzonetask-mobile+repo%3ADarwin-Nunez-10%2FCiclo_Finca_4_App+repo%3ADeibisGM%2FStreetSignal-MobileApp+repo%3ADarwin-Nunez-10%2FAnalysis_Feedback_Feelings&type=pullrequests"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/boton-pull-requests-oscuro.svg"><img src="assets/boton-pull-requests-claro.svg" height="44" alt="Mis pull requests"></picture></a>

## Proyectos

Los tres primeros son trabajos en equipo con código público. En cada uno detallo qué hice yo.

### ZoneTask

Aplicación Android para repartir las tareas de un espacio compartido y darles seguimiento sobre un plano dividido en zonas. Equipo de cinco personas.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/zonetask-oscuro.svg">
  <img src="assets/zonetask-claro.svg" width="100%" alt="Plano de una oficina con seis zonas y sus tareas. Las vencidas salen de cada zona y se suman en un reporte.">
</picture>

<sub>La distribución y los colores son los de una plantilla que programé para la app. Las tareas son de ejemplo.</sub>

**Qué hice, en la app y en la API**

- **Reportes de cumplimiento.** Historial de tareas completadas, estadísticas por persona y por espacio, y tendencia de tareas vencidas por zona o por usuario, con filtros de fecha.
- **Espacios y permisos.** Lista, detalle y eliminación de espacios, con tres roles y las acciones que permite cada uno.
- **Invitaciones.** Envío por correo, fecha de vencimiento y respuesta desde la app.
- **Plantillas de planos.** Cuatro distribuciones con vista previa que se abren en el editor para ajustarlas.
- **Investigación técnica.** Comparé opciones para dibujar planos interactivos en Compose y [documenté la decisión](https://github.com/DeibisGM/zonetask-mobile/blob/main/docs/spike-decision-recomendada.md).

`Kotlin` `Jetpack Compose` `Retrofit` `C#` `ASP.NET Core 8` `Entity Framework Core` `MySQL`

[Código de la app](https://github.com/DeibisGM/zonetask-mobile) · [Mis commits](https://github.com/DeibisGM/zonetask-mobile/commits/main/?author=Arturo2607)

### Ciclo Finca 4

Tienda en línea y sistema de administración para un negocio de ciclismo: catálogo, pedidos, ventas, inventario y proveedores. Equipo de cuatro personas.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/ciclo-finca-oscuro.svg">
  <img src="assets/ciclo-finca-claro.svg" width="100%" alt="Plano de la tienda: los productos salen del inventario al mostrador y al cliente, y vuelven si el pedido vence o se devuelve.">
</picture>

**Qué hice**

- **Devoluciones.** Registro con motivo y reingreso de los productos al inventario.
- **Pedidos sin retirar.** Una tarea diaria los cancela al vencer el plazo, devuelve los productos al inventario y avisa al cliente por correo.
- **Precios de proveedores.** Lectura de facturas XML, aviso cuando el costo se desvía y sugerencia de un precio de venta que conserva el margen.
- **Reporte semanal.** Indicadores del negocio enviados por correo.
- **Carrito.** Se guarda en la cuenta y se combina al iniciar sesión.
- **Pruebas.** Automaticé las de devoluciones, cancelaciones, precios de proveedores y reporte semanal.

`Laravel 13` `React 19` `TypeScript` `Inertia` `MySQL` `Docker` `PHPUnit`

[Código](https://github.com/Darwin-Nunez-10/Ciclo_Finca_4_App) · [Mis commits](https://github.com/Darwin-Nunez-10/Ciclo_Finca_4_App/commits/main/?author=Arturo2607)

### StreetSignal

Aplicación móvil para reportar problemas en la vía pública, como baches o fugas de agua, y seguir cada caso hasta que se resuelve. Equipo de cinco personas.

**Qué hice**

- **API.** La primera versión completa a partir del contrato OpenAPI: usuarios, reportes, archivos y notificaciones, con autenticación JWT.
- **Calidad.** Pruebas unitarias y de integración, y un flujo de GitHub Actions que revisa formato, compila y ejecuta las pruebas.
- **App.** Cliente HTTP, sesión y borradores guardados en el dispositivo, y navegación según el tipo de usuario.

`React Native` `TypeScript` `C#` `.NET 8` `MySQL` `xUnit` `Jest`

[Código de la app](https://github.com/DeibisGM/StreetSignal-MobileApp) · [Mis commits](https://github.com/DeibisGM/StreetSignal-MobileApp/commits/main/?author=Arturo2607)

### Cine Manager

Sistema para administrar un cine: películas, géneros, personas y cuentas. Proyecto individual, con código privado.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/cine-manager-oscuro.svg">
  <img src="assets/cine-manager-claro.svg" width="100%" alt="Plano de cuatro cuartos: cliente, cajero, administrador y propietario. Cada persona llega hasta el cuarto de su nivel.">
</picture>

- **Permisos.** Cuatro niveles. Cada ruta pide el mínimo necesario y bloquea al resto.
- **Acceso.** Registro con verificación por correo, recuperación de contraseña y entrada con Google.
- **Carga masiva.** Películas, géneros y personas desde archivos JSON, con validación.
- **Entornos.** Una imagen de Docker para desarrollo y otra para producción.

`Laravel 13` `Tailwind CSS` `MySQL` `Docker` `Nginx`

### Indexa

Mi espacio personal para listas, tareas y documentos. Se instala como una aplicación, abre sin conexión y sincroniza entre dispositivos. Proyecto individual, con código privado.

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/indexa-oscuro.svg">
  <img src="assets/indexa-claro.svg" width="100%" alt="Plano de tres cuartos: un cambio hecho sin conexión espera en el teléfono, pasa por la nube y aparece en la computadora.">
</picture>

- **Sin conexión.** La app y los datos quedan guardados en el dispositivo.
- **Sincronización.** Cada cambio se copia en Firestore y llega a los demás equipos.
- **Privacidad.** Reglas de seguridad que limitan a cada cuenta a sus propios datos.

`JavaScript` `HTML` `CSS` `Firebase` `PWA`

### Otros

- **[Análisis de comentarios](https://github.com/Darwin-Nunez-10/Analysis_Feedback_Feelings).** Clasifica el sentimiento de comentarios en español. Desarrollé la evaluación de precisión del modelo, con `Python` y `Next.js`.
- **[Lote San Bernardino](https://lote-san-bernardino.web.app).** Sitio publicado para la venta de un terreno, con `HTML`, `CSS` y `JavaScript`.

## Tecnologías

| Área | Con qué trabajo y dónde lo he usado |
| --- | --- |
| **Móvil** | <picture><source media="(prefers-color-scheme: dark)" srcset="assets/iconos-movil-oscuro.svg"><img src="assets/iconos-movil-claro.svg" height="38" alt=""></picture><br>Kotlin, Jetpack Compose, React Native, PWA<br><sub>ZoneTask, StreetSignal, Indexa</sub> |
| **Interfaz** | <picture><source media="(prefers-color-scheme: dark)" srcset="assets/iconos-interfaz-oscuro.svg"><img src="assets/iconos-interfaz-claro.svg" height="38" alt=""></picture><br>React, TypeScript, JavaScript, Angular, Tailwind CSS, HTML, CSS<br><sub>Ciclo Finca 4, Cine Manager, proyectos universitarios</sub> |
| **Servidor** | <picture><source media="(prefers-color-scheme: dark)" srcset="assets/iconos-servidor-oscuro.svg"><img src="assets/iconos-servidor-claro.svg" height="38" alt=""></picture><br>Laravel, PHP, .NET, C#, Spring Boot, Java, Node.js, Express<br><sub>Ciclo Finca 4, ZoneTask, StreetSignal, proyectos universitarios</sub> |
| **Datos** | <picture><source media="(prefers-color-scheme: dark)" srcset="assets/iconos-datos-oscuro.svg"><img src="assets/iconos-datos-claro.svg" height="38" alt=""></picture><br>MySQL, SQL Server, Firestore<br><sub>Todos los proyectos anteriores y proyectos universitarios</sub> |
| **Pruebas** | <picture><source media="(prefers-color-scheme: dark)" srcset="assets/iconos-pruebas-oscuro.svg"><img src="assets/iconos-pruebas-claro.svg" height="38" alt=""></picture><br>PHPUnit, xUnit, Jest, PHPStan<br><sub>Ciclo Finca 4, StreetSignal</sub> |
| **Despliegue** | <picture><source media="(prefers-color-scheme: dark)" srcset="assets/iconos-despliegue-oscuro.svg"><img src="assets/iconos-despliegue-claro.svg" height="38" alt=""></picture><br>Docker, GitHub Actions, Nginx, Linux, Git<br><sub>Cine Manager, Ciclo Finca 4, StreetSignal</sub> |
| **Otros** | <picture><source media="(prefers-color-scheme: dark)" srcset="assets/iconos-otros-oscuro.svg"><img src="assets/iconos-otros-claro.svg" height="38" alt=""></picture><br>C++, C, Python<br><sub>Proyectos universitarios, Análisis de comentarios</sub> |

## Cómo trabajo

- **Una rama por tarea.** Cada función entra con su propio pull request, ligado a la tarea que la origina. Llevo [más de 50 fusionados](https://github.com/search?q=author%3AArturo2607+is%3Apr+is%3Amerged+repo%3ADeibisGM%2Fzonetask-mobile+repo%3ADarwin-Nunez-10%2FCiclo_Finca_4_App+repo%3ADeibisGM%2FStreetSignal-MobileApp+repo%3ADarwin-Nunez-10%2FAnalysis_Feedback_Feelings&type=pullrequests) en repositorios públicos.
- **Contratos de API.** Documento rutas, datos y errores para que la app y el servidor avancen a la par.
- **Revisión automática.** Formato, análisis estático, compilación y pruebas antes de unir un cambio.
- **Decisiones por escrito.** Cuando hay varias opciones, las comparo y dejo anotado el porqué.

## Formación y certificaciones

- **Diplomado.** Universidad Nacional de Costa Rica (UNA)
- **Scrum Fundamentals Certified.** SCRUMstudy, 2026
- **Claude 101.** Anthropic, 2026

## Contacto

Si tienes un proyecto o una vacante, escríbeme por [LinkedIn](https://www.linkedin.com/in/arturo-chavarr%C3%ADa-755132322/).

<details>
<summary><b>English summary</b></summary>
<br>

Full stack web developer from Costa Rica. I build web and mobile applications end to end, mostly with Laravel, React, Kotlin and .NET.

- **ZoneTask** (Kotlin, Jetpack Compose, .NET): completion reports, roles and permissions, email invitations and floor plan templates.
- **Ciclo Finca 4** (Laravel, React, TypeScript): sale returns, automatic cancellation of expired orders, supplier price checks and weekly reports.
- **StreetSignal** (React Native, .NET): first full version of the API from its OpenAPI contract, with tests and CI.

More than [50 merged pull requests](https://github.com/search?q=author%3AArturo2607+is%3Apr+is%3Amerged+repo%3ADeibisGM%2Fzonetask-mobile+repo%3ADarwin-Nunez-10%2FCiclo_Finca_4_App+repo%3ADeibisGM%2FStreetSignal-MobileApp+repo%3ADarwin-Nunez-10%2FAnalysis_Feedback_Feelings&type=pullrequests) in public repositories.

</details>
