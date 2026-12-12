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

<table>
  <tr>
    <td valign="top" width="600">
      <p><b>Interfaz</b></p>
      <picture><source media="(prefers-color-scheme: dark)" srcset="assets/iconos/react-oscuro.svg"><img src="assets/iconos/react-claro.svg" width="38" height="38" alt="" title="React"></picture>
      <picture><img src="assets/iconos/ts.svg" width="38" height="38" alt="" title="TypeScript"></picture>
      <picture><img src="assets/iconos/js.svg" width="38" height="38" alt="" title="JavaScript"></picture>
      <picture><source media="(prefers-color-scheme: dark)" srcset="assets/iconos/angular-oscuro.svg"><img src="assets/iconos/angular-claro.svg" width="38" height="38" alt="" title="Angular"></picture>
      <picture><source media="(prefers-color-scheme: dark)" srcset="assets/iconos/tailwind-oscuro.svg"><img src="assets/iconos/tailwind-claro.svg" width="38" height="38" alt="" title="Tailwind CSS"></picture>
      <picture><img src="assets/iconos/html.svg" width="38" height="38" alt="" title="HTML"></picture>
      <picture><img src="assets/iconos/css.svg" width="38" height="38" alt="" title="CSS"></picture><br>
      React, TypeScript, JavaScript, Angular, Tailwind, HTML y CSS<br>
      <sub>Ciclo Finca 4, Cine Manager y proyectos universitarios</sub>
    </td>
    <td valign="top" width="600">
      <p><b>Servidor</b></p>
      <picture><source media="(prefers-color-scheme: dark)" srcset="assets/iconos/laravel-oscuro.svg"><img src="assets/iconos/laravel-claro.svg" width="38" height="38" alt="" title="Laravel"></picture>
      <picture><source media="(prefers-color-scheme: dark)" srcset="assets/iconos/php-oscuro.svg"><img src="assets/iconos/php-claro.svg" width="38" height="38" alt="" title="PHP"></picture>
      <picture><img src="assets/iconos/dotnet.svg" width="38" height="38" alt="" title=".NET"></picture>
      <picture><img src="assets/iconos/cs.svg" width="38" height="38" alt="" title="C#"></picture>
      <picture><source media="(prefers-color-scheme: dark)" srcset="assets/iconos/spring-oscuro.svg"><img src="assets/iconos/spring-claro.svg" width="38" height="38" alt="" title="Spring Boot"></picture>
      <picture><source media="(prefers-color-scheme: dark)" srcset="assets/iconos/java-oscuro.svg"><img src="assets/iconos/java-claro.svg" width="38" height="38" alt="" title="Java"></picture>
      <picture><source media="(prefers-color-scheme: dark)" srcset="assets/iconos/nodejs-oscuro.svg"><img src="assets/iconos/nodejs-claro.svg" width="38" height="38" alt="" title="Node.js"></picture>
      <picture><source media="(prefers-color-scheme: dark)" srcset="assets/iconos/express-oscuro.svg"><img src="assets/iconos/express-claro.svg" width="38" height="38" alt="" title="Express"></picture><br>
      Laravel, PHP, .NET, C#, Spring Boot, Java, Node.js y Express<br>
      <sub>Ciclo Finca 4, ZoneTask, StreetSignal y proyectos universitarios</sub>
    </td>
  </tr>
  <tr>
    <td valign="top" width="50%">
      <p><b>Móvil</b></p>
      <picture><source media="(prefers-color-scheme: dark)" srcset="assets/iconos/kotlin-oscuro.svg"><img src="assets/iconos/kotlin-claro.svg" width="38" height="38" alt="" title="Kotlin"></picture>
      <picture><source media="(prefers-color-scheme: dark)" srcset="assets/iconos/androidstudio-oscuro.svg"><img src="assets/iconos/androidstudio-claro.svg" width="38" height="38" alt="" title="Android"></picture>
      <picture><source media="(prefers-color-scheme: dark)" srcset="assets/iconos/react-oscuro.svg"><img src="assets/iconos/react-claro.svg" width="38" height="38" alt="" title="React"></picture><br>
      Kotlin, Jetpack Compose, React Native y PWA<br>
      <sub>ZoneTask, StreetSignal e Indexa</sub>
    </td>
    <td valign="top" width="50%">
      <p><b>Datos</b></p>
      <picture><source media="(prefers-color-scheme: dark)" srcset="assets/iconos/mysql-oscuro.svg"><img src="assets/iconos/mysql-claro.svg" width="38" height="38" alt="" title="MySQL"></picture>
      <picture><source media="(prefers-color-scheme: dark)" srcset="assets/iconos/firebase-oscuro.svg"><img src="assets/iconos/firebase-claro.svg" width="38" height="38" alt="" title="Firestore"></picture><br>
      MySQL, SQL Server y Firestore<br>
      <sub>Ciclo Finca 4, ZoneTask, Indexa y proyectos universitarios</sub>
    </td>
  </tr>
  <tr>
    <td valign="top" width="50%">
      <p><b>Despliegue</b></p>
      <picture><img src="assets/iconos/docker.svg" width="38" height="38" alt="" title="Docker"></picture>
      <picture><source media="(prefers-color-scheme: dark)" srcset="assets/iconos/githubactions-oscuro.svg"><img src="assets/iconos/githubactions-claro.svg" width="38" height="38" alt="" title="GitHub Actions"></picture>
      <picture><img src="assets/iconos/nginx.svg" width="38" height="38" alt="" title="Nginx"></picture><br>
      Docker, GitHub Actions y Nginx<br>
      <sub>Cine Manager, Ciclo Finca 4 y StreetSignal</sub>
    </td>
    <td valign="top" width="50%">
      <p><b>Pruebas</b></p>
      <picture><img src="assets/iconos/jest.svg" width="38" height="38" alt="" title="Jest"></picture><br>
      PHPUnit, xUnit, Jest y PHPStan<br>
      <sub>Ciclo Finca 4 y StreetSignal</sub>
    </td>
  </tr>
  <tr>
    <td valign="top" width="50%">
      <p><b>Herramientas</b></p>
      <picture><img src="assets/iconos/git.svg" width="38" height="38" alt="" title="Git"></picture>
      <picture><source media="(prefers-color-scheme: dark)" srcset="assets/iconos/github-oscuro.svg"><img src="assets/iconos/github-claro.svg" width="38" height="38" alt="" title="GitHub"></picture>
      <picture><source media="(prefers-color-scheme: dark)" srcset="assets/iconos/linux-oscuro.svg"><img src="assets/iconos/linux-claro.svg" width="38" height="38" alt="" title="Linux"></picture><br>
      Git, GitHub, Jira y Linux<br>
      <sub>Trabajo en equipo y proyectos propios</sub>
    </td>
    <td valign="top" width="50%">
      <p><b>Otros lenguajes</b></p>
      <picture><img src="assets/iconos/cpp.svg" width="38" height="38" alt="" title="C++"></picture>
      <picture><img src="assets/iconos/c.svg" width="38" height="38" alt="" title="C"></picture>
      <picture><source media="(prefers-color-scheme: dark)" srcset="assets/iconos/python-oscuro.svg"><img src="assets/iconos/python-claro.svg" width="38" height="38" alt="" title="Python"></picture><br>
      C++, C y Python<br>
      <sub>Proyectos universitarios y Análisis de comentarios</sub>
    </td>
  </tr>
</table>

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
