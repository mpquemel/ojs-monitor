# OJS Monitor Reader — Manual de usuario

**Versión 1.0.0** · Autor: **Melhym Quemel** — [mpquemel@gmail.com](mailto:mpquemel@gmail.com) · [Página del proyecto](https://github.com/mpquemel/ojs-monitor)

## 1. Descripción

**OJS Monitor Reader** (`ojs_monitor`) es un complemento de NVDA que permite la lectura accesible, orientada al teclado, la supervisión y la búsqueda en revistas científicas basadas en la plataforma **Open Journal Systems (OJS)**.

Con un solo atajo, puede:

- Abrir un **Panel OJS** estructurado y adaptado a lectores de pantalla para cualquier revista configurada.
- Hacer seguimiento de sus **envíos privados de manuscritos** (mediante clave de API de OJS 3.x), agrupados por fase del flujo editorial, con estado editorial, fechas, DOI, páginas, palabras clave, materias, licencia, enlaces de galerada/PDF y resúmenes desplegables.
- Explorar los **números publicados de las revistas** y leer artículos recientes desde las API REST de OJS o canales RSS/Atom.
- Ejecutar una **búsqueda global en paralelo** en las revistas supervisadas o en todas las revistas registradas, con filtros opcionales de año y campos.
- Validar URL de revistas y claves de API directamente desde las Opciones de NVDA, así como importar o exportar su lista de revistas en formato JSON sin filtrar claves de API de forma predeterminada.

## 2. Requisitos

- **NVDA 2026.1 o posterior** (Python 3.13, 64 bits).
- **Windows 10 o posterior**.
- **Conexión activa a Internet** para acceder a las revistas OJS configuradas.
- Una **clave de API de OJS 3.x** (opcional — solo necesaria para ver envíos privados).

## 3. Instalación

1. Descargue el paquete `ojs_monitor-1.0.0.nvda-addon`.
2. Abra el archivo directamente o vaya a **Menú NVDA → Herramientas → Tienda de complementos → Instalar desde origen externo** y seleccione el archivo descargado.
3. Confirme el aviso de instalación y reinicie NVDA cuando se le solicite.

## 4. Órdenes y atajos de teclado

| Atajo | Categoría | Acción |
|---|---|---|
| **NVDA+Shift+O** | OJS Monitor | Abre el diálogo selector de revistas y acceso a la búsqueda global de OJS Monitor. |

Puede personalizar este gesto en cualquier momento en **Menú NVDA → Preferencias → Gestos de entrada → OJS Monitor**.

## 5. Configuración paso a paso

1. Abra las Opciones de NVDA pulsando **NVDA+N** y accediendo a **Preferencias → Opciones** (o pulse **NVDA+Control+G**).
2. En la lista de categorías, seleccione **OJS Monitor - Gestor**.
3. En **Opciones globales**, configure las preferencias de supervisión automática y el intervalo de comprobación (en minutos, de 1 a 1440).
4. En **Revistas registradas**, haga clic en **Añadir** (o pulse **Alt+A**) para registrar su primera revista.
5. Rellene los campos del diálogo:
   - **Nombre de la revista**: Un nombre descriptivo para la revista, por ejemplo: `Brazilian Journal of Information Science`.
   - **URL**: La dirección base de la revista OJS, empezando por `http://` o `https://`, por ejemplo: `https://revistas.example.edu/index.php/bjis`.
   - **Clave de API (Opcional)**: Pegue su clave personal de API de OJS si desea supervisar sus propios envíos. Déjelo vacío si solo necesita lectura pública.
   - **Supervisar actualizaciones**: Mantenga esta casilla marcada para incluir la revista al buscar en "Solo revistas supervisadas".
6. Haga clic en **Probar conexión / Validar clave de API** para comprobar inmediatamente que la revista es accesible y que la clave de API es aceptada.
7. Pulse **Aceptar** para añadir la revista y, después, pulse **Aceptar** en las Opciones de NVDA para guardar.

Puede seleccionar cualquier revista registrada en la lista y usar **Editar**, **Eliminar** (solicita confirmación con el nombre de la revista) o **Probar seleccionada** en cualquier momento.

## 6. Cómo obtener una clave de API de OJS

Una clave de API es **opcional** para leer números públicos y últimos artículos, y **obligatoria** para mostrar la sección **Mis envíos** en el Panel privado.

Para generar una clave de API en una revista OJS 3.x:

1. Inicie sesión en el sitio web de la revista desde su navegador con su cuenta de autor, revisor o editor.
2. Abra su perfil de usuario (normalmente en el menú superior derecho → **Editar perfil**).
3. Vaya a la pestaña **Clave de API** (*API Key*).
4. Marque la opción para habilitar el acceso a la API y haga clic en **Generar nueva clave de API** (o copie el secreto existente).
5. Guarde su perfil en el sitio web de la revista.
6. Pegue la clave en el campo **Clave de API (Opcional)** en **Opciones de NVDA → OJS Monitor - Gestor**.
7. Haga clic en **Probar conexión / Validar clave de API** para confirmar que el servidor devuelve una respuesta válida (sin error HTTP 401 ni 403).

## 7. Uso del Panel OJS

Pulse **NVDA+Shift+O** para abrir el diálogo **OJS Monitor - Lector**, elija una revista y pulse **Intro** (o haga clic en **Leer / Explorar**).

### 7.1 Lectura de una revista con clave de API (Panel privado)

Cuando la revista seleccionada tiene configurada una clave de API, OJS Monitor abre directamente el **Panel privado** en una ventana HTML navegable accesible de NVDA titulada `<Nombre de la revista> — Panel OJS`.

El panel está organizado con una jerarquía estricta de encabezados (`h1` para la revista, `h2` para cada sección, `h3` para cada elemento) y sin emojis decorativos:

- **Cabecera**: Nombre de la revista, URL interactiva, indicador de modo (`Panel privado`), fecha y hora de consulta formateadas en el idioma de su NVDA y descripción de la revista cuando está disponible.
- **Sección 1 — Mis envíos** (mostrada en primer lugar):
  - Muestra un resumen numérico por fase (por ejemplo: `3 envíos: 1 en Revisión externa, 2 en Producción`).
  - Enumera los envíos agrupados por fase del flujo editorial. Cada entrada incluye el `#id` del envío y el enlace al flujo de trabajo, autores, fase del flujo y etiqueta de estado, fecha de envío, fecha de última actividad, resumen desplegable (`Leer resumen completo`) y — siempre que OJS 3.x lo proporcione — fecha de publicación, DOI, páginas, idioma, palabras clave, materias, URL de publicación, enlace de licencia y enlaces directos de galerada/PDF.
- **Sección 2 — Últimos artículos de la revista** (mostrada después de los envíos):
  - Muestra el recuento de artículos y cada publicación reciente con título interactivo, autores, fecha de publicación, síntesis y resumen completo desplegable. (cuando los datos provienen de la API de OJS aparece un resumen completo desplegable; los feeds RSS/Atom suelen ofrecer solo la síntesis)

### 7.2 Lectura de una revista sin clave de API (Explorador de números y respaldo de canal)

1. El complemento consulta los números publicados de la revista mediante la API REST de OJS.
2. Si se listan números, se abre el diálogo **Seleccionar número para leer**. Elija un número y pulse **Intro** para cargar sus artículos en el panel.
3. Si la revista restringe la API de archivo de números (devolviendo una lista vacía sin error de red), NVDA anuncia *"Archivos restringidos. Cargando los artículos más recientes..."* y carga automáticamente los últimos artículos desde el canal RSS/Atom de la revista.
4. Si se produce un error real de red o del servidor (tiempo de espera agotado, fallo de DNS, HTTP 500), NVDA anuncia el error exacto en lugar de afirmar que los archivos están restringidos.

### 7.3 Navegación por el panel en el modo exploración de NVDA

Dentro de la ventana del panel, utilice las teclas estándar del modo exploración de NVDA:

- **H** / **Shift+H**: Desplazarse entre encabezados.
- **2**: Saltar entre secciones principales (*Mis envíos*, *Últimos artículos de la revista*).
- **3**: Saltar de un envío o artículo al siguiente.
- **K**: Saltar entre enlaces (páginas de artículos, páginas de flujo editorial, galeradas PDF, licencias).
- **Intro** o **Espacio** en **Leer resumen completo**: Desplegar o contraer el resumen.
- **Escape**: Cerrar la ventana del panel.

## 8. Búsqueda global y filtros

La búsqueda global permite consultar varias revistas en paralelo usando una única solicitud de red ligera por revista.

### Ejemplo paso a paso

1. Pulse **NVDA+Shift+O**.
2. Haga clic en **Búsqueda global...** (o pulse **Alt+G**).
3. En **Motor de búsqueda OJS**:
   - **Término a buscar**: Escriba una palabra clave o frase, por ejemplo `accesibilidad`.
   - **Filtro de año (opcional, p. ej., 2026)**: Déjelo vacío para todos los años o introduzca un año de cuatro dígitos como `2026`.
   - **Alcance de la búsqueda**: Elija **Solo revistas supervisadas** o **Todas las revistas registradas**.
   - **Buscar en los campos**: Marque o desmarque **Título**, **Autores**, **Síntesis** y **Resumen** (los cuatro están marcados por defecto).
4. Pulse **Intro**. NVDA anuncia el inicio de la búsqueda y permanece en silencio hasta que finaliza; entonces anuncia el total de coincidencias y cualquier error en las revistas.
5. Los resultados se abren en una ventana HTML accesible:
   - La cabecera muestra el término buscado, los filtros activos, el total de coincidencias y la hora de la consulta.
   - Cada revista tiene una sección `h2` que informa de su estado exacto: `N encontrados`, `0 encontrados` o `error de red: <motivo>` — las revistas con error nunca se ocultan en silencio.
   - Los artículos coincidentes se ordenan cronológicamente (los más recientes primero) con enlaces `h3`, autores, fechas, síntesis y resúmenes desplegables.

## 9. Importación y exportación de listas de revistas

En **Opciones de NVDA → OJS Monitor - Gestor**:

- **Exportar lista...**: Guarda sus revistas registradas en un archivo `.json` e informa de cuántas revistas se exportaron.
  - **Seguridad predeterminada**: Las claves de API se **excluyen** de los archivos exportados por defecto para que pueda compartir su lista de revistas con seguridad. Marque **Incluir claves de API al exportar** únicamente cuando cree una copia de seguridad privada o cifrada.
- **Importar lista...**: Carga revistas desde un archivo `.json`, valida las URL, omite duplicados e informa de cuántas revistas nuevas se importaron.

Ejemplo de estructura JSON:

```json
[
    {
        "name": "Brazilian Journal of Information Science",
        "url": "https://revistas.example.edu/index.php/bjis",
        "enabled": true
    }
]
```

## 10. Privacidad y uso de la red

- El complemento solo se conecta a las URL de revistas OJS que usted configure explícitamente.
- Cuando se configura una clave de API para una revista, se envía exclusivamente al servidor de esa revista mediante la cabecera HTTP `Authorization: Bearer <clave>`.
- No se realiza ninguna telemetría, analítica ni seguimiento externo de terceros.
- La configuración local se guarda en su directorio de configuración de usuario de NVDA (`ojs_monitor_storage.json`). En modo seguro de NVDA o cuando la escritura en disco no está permitida (`shouldWriteToDisk()` devuelve `False`), el complemento evita escribir en disco.

## 11. Limitaciones

- El **Panel privado** y el **Explorador de números** dependen de la API REST de OJS 3.x (`/api/v1/submissions` y `/api/v1/issues`). Las instalaciones antiguas de OJS 2.x o las revistas con la API REST desactivada recurrirán a canales RSS/Atom para los artículos públicos.
- La **Búsqueda global** realiza una solicitud ligera por revista (canal RSS2 para revistas públicas o `/api/v1/submissions` cuando hay una clave de API configurada), por lo que la cobertura depende de los elementos expuestos por el canal o la API de cada revista.
- Las **notificaciones automáticas de actualización en segundo plano** están reservadas en las opciones globales para una futura versión y todavía no muestran alertas emergentes en segundo plano.

## 12. Solución de problemas

- **Error de autenticación (HTTP 401)**: Su clave de API no es válida o ha caducado. Genere una nueva clave de API en su perfil de OJS y actualícela en las Opciones de NVDA.
- **Acceso denegado (HTTP 403)**: Su cuenta de OJS o su clave de API no tienen permiso para acceder al recurso solicitado.
- **URL no válida. Utilice http:// o https://**: Asegúrese de que la dirección de la revista empiece por `https://` (o `http://`) e incluya un nombre de dominio válido.
- **No se encontró el canal RSS**: Algunas revistas desactivan *WebFeedGatewayPlugin*. Pruebe a apuntar la URL de la revista directamente a la dirección de su canal RSS o Atom si solo necesita lectura pública, o configure una clave de API si tiene cuenta.
- **Error de conexión / Tiempo de espera agotado**: Compruebe su conexión a Internet o verifique en un navegador si el servidor de la revista está disponible.

## 13. Licencia y autor

- **Versión**: 1.0.0
- **Autor**: Melhym Quemel ([mpquemel@gmail.com](mailto:mpquemel@gmail.com))
- **Repositorio**: [https://github.com/mpquemel/ojs-monitor](https://github.com/mpquemel/ojs-monitor)
- **Licencia**: GNU General Public License v2.0 (GPL-2.0)
