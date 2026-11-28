# ArtLink - Portafolios y Red de Artistas

## Descripción General
ArtLink es una aplicación web diseñada para que artistas creen su propio perfil y portafolio, muestren sus obras, ofrezcan comisiones y compartan sus redes sociales. La plataforma conecta a artistas con clientes en un entorno seguro y moderado, permitiendo la publicación de propuestas y la gestión de contenido mediante roles específicos.

---

## A. Rama Descendente (Fase de Verificación)

### 1. Análisis de Requisitos
En esta fase se definen las necesidades del usuario y las funcionalidades del sistema ArtLink.

**Tipos de Usuarios y sus Necesidades:**
*   **Visitante:** Persona sin cuenta que puede explorar la galería pública, ver perfiles y leer la página de reglas.
*   **Usuario - Artista:** Persona registrada que desea mostrar su arte, organizar sus obras, ofrecer comisiones y compartir sus redes sociales.
*   **Usuario - Cliente:** Persona registrada que busca explorar artistas, ver obras y publicar propuestas de comisiones.
*   **Gestor (Curador/Moderador):** Encargado de revisar y aprobar las obras, perfiles y gestionar los reportes de contenido malicioso.
*   **Administrador:** Encargado de gestionar las cuentas de usuario, supervisar la plataforma y manejar el panel de administración.

**Requisitos Funcionales (Lo que el sistema debe hacer):**

*Cuentas y Acceso:*
1. El sistema debe permitir registrarse como Artista o como Cliente.
2. El sistema debe permitir iniciar y cerrar sesión.
3. El sistema debe permitir editar el perfil (foto, presentación/bio, redes y contacto).

*Visitante:*
4. El visitante debe poder ver perfiles de artistas y sus obras sin registrarse.
5. El visitante debe poder leer la página de reglas.

*Artista:*
6. El artista debe poder subir, editar y eliminar obras (imagen + título + descripción).
7. El artista debe poder organizar sus obras en carpetas/categorías (paisajes, adopts, animaciones, etc.).
8. El artista debe poder ofrecer comisiones (texto descriptivo; sin pago en línea en esta versión).

*Cliente:*
9. El cliente debe poder explorar artistas y obras.
10. El cliente debe poder publicar propuestas temporales buscando artistas.
11. El cliente debe poder contactar al artista a través de los enlaces a redes sociales o medios de contacto provistos en el perfil del artista.

*Moderación y Confianza:*
12. El sistema debe permitir reportar usuarios, perfiles y obras.
13. El gestor debe poder aprobar o rechazar obras y gestionar los reportes recibidos.
14. El sistema debe mostrar un indicador básico de confianza (ej. "confiable" / "en revisión") según los reportes.
15. El administrador debe poder suspender o eliminar cuentas (incluyendo casos de suplantación o plagio, detectados manualmente).
16. El administrador debe tener acceso al panel de administración para gestionar usuarios y datos.

*Contenido y Reglas:*
17. El sistema debe incluir una página de reglas con lo permitido y no permitido.
18. El sistema debe mostrar contenido distinto según el rol del usuario.

### 2. Análisis del Sistema
Esta sección describe el comportamiento general de ArtLink, los flujos de navegación y las reglas que garantizan el buen funcionamiento de la plataforma.

**Flujo del Visitante:**
Al ingresar a ArtLink, el visitante visualiza una galería pública con las obras de arte y los perfiles de los artistas. Puede explorar el arte y leer la información pública que los artistas deciden mostrar (como su biografía, texto de presentación y redes de contacto). Sin embargo, no puede interactuar (publicar propuestas o tener un perfil propio), debe registrarse.

**Flujo del Artista:**
Una vez que el usuario se registra como Artista, su primer paso es completar su perfil. Luego, puede subir sus obras organizándolas en carpetas y detallar la información sobre sus comisiones. El artista tiene control total sobre su portafolio, pudiendo editar o eliminar sus publicaciones.

**Flujo del Cliente:**
El cliente puede explorar la galería y ver el arte de la misma forma que un visitante. La diferencia es que, al estar registrado, tiene la capacidad de publicar "propuestas" o anuncios temporales en la plataforma, indicando qué tipo de artista o comisión está buscando. El contacto directo se realiza a través de los enlaces a redes sociales que el artista coloque en su perfil.

**Reglas del Sistema y Validaciones:**
1. **Políticas de contenido:** No se permite la publicación de arte NSFW (contenido para adultos) en la plataforma, aunque los artistas puedan ofrecer comisiones de ese tipo por fuera. Tampoco se permite el plagio, el uso de IA para generar los dibujos presentados como propios, ni contenido discriminatorio.
2. **Seguridad de cuentas:** El sistema no debe permitir la creación de dos cuentas con el mismo correo electrónico.
3. **Moderación:** Ninguna obra o perfil será visible públicamente hasta que el Gestor lo apruebe. Las estafas o comportamientos maliciosos serán reportados y gestionados por el Administrador.
4. **Roles claros:** Un cliente no puede subir obras de arte (no tiene la función de portafolio), y un artista no puede publicar propuestas de búsqueda de la misma forma que un cliente.

### 3. Diseño de Software / Arquitectura
Esta sección define los componentes principales y las tecnologías que conforman el Stack de desarrollo.

**Tecnologías (Stack):**
*   **Backend:** Python + Django (Framework para la lógica y seguridad).
*   **Frontend:** HTML, CSS y Vite.js (Para la interfaz visual y la experiencia de usuario).
*   **Base de Datos:** MySQL (Para el almacenamiento relacional de usuarios, obras y reportes).
*   **Entorno de Desarrollo:** Docker (Para aislar el entorno y facilitar el despliegue).
*   **Control de Versiones:** GitHub (Para el seguimiento de cambios y trabajo colaborativo).

**Arquitectura:**
El sistema utilizará una arquitectura Cliente-Servidor. El cliente (navegador web) solicitará los recursos, y el servidor (Django) procesará las peticiones, aplicará las reglas de negocio y consultará la base de datos MySQL para devolver la información correspondiente. Todo el entorno estará contenedorizado con Docker para asegurar que funcione igual en cualquier máquina.

### 4. Diseño de Módulos
El proyecto se dividirá en los siguientes módulos lógicos dentro de Django:

1.  **Módulo de Usuarios y Seguridad:** Gestión de registro, inicio/cierre de sesión, asignación de roles (Visitante, Artista, Cliente, Gestor, Admin) y edición de perfil.
2.  **Módulo de Portafolio (Artistas):** Gestión de subida de imágenes de obras, creación de carpetas/categorías y edición de textos de comisiones.
3.  **Módulo de Propuestas (Clientes):** Gestión de publicación y expiración temporal de anuncios de búsqueda de artistas.
4.  **Módulo de Moderación y Reportes (Gestor):** Panel para aprobación de obras, gestión de reportes, aplicación de reglas y asignación de indicadores de confianza.
5.  **Módulo de Administración (Admin):** Panel de control general (Django Admin) para gestionar cuentas, suspender usuarios y supervisar toda la plataforma.

---

## B. Punto de Inflexión
**Codificación:** (Fase de construcción del código fuente y desarrollo del proyecto, a realizarse en los próximos módulos).

---

## C. Rama Ascendente (Fase de Validación)
*(Se completará en futuras fases: pruebas de integración, pruebas de sistema y pruebas de aceptación).*

## Cómo ejecutar el proyecto

1. Instalar Docker Desktop.
2. Copiar `.env.example` como `.env` y ajustar los valores.
3. Ejecutar `docker compose up --build`.
4. Aplicar migraciones: `docker compose run --rm web python manage.py migrate`.
5. Crear administrador: `docker compose run --rm web python manage.py createsuperuser`.
6. Abrir http://localhost:8000

## Roles y acceso

| Rol | Cómo se obtiene | Panel |
|---|---|---|
| Visitante | Sin cuenta | Página de inicio |
| Artista / Cliente | Registro público | `/usuarios/panel/artista/` y `/usuarios/panel/cliente/` |
| Gestor | Lo asigna el administrador desde `/admin/` | `/usuarios/panel/gestor/` |
| Administrador | Superusuario | `/usuarios/panel/administrador/` |