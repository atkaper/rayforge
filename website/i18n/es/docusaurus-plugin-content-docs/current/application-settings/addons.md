# Addons

![Ajustes de Addons](/screenshots/app-settings-addons.webp)

La página de Addons muestra los addons de extensión instalados y te permite gestionarlos.

## Resumen

Los addons son extensiones que añaden funcionalidad a Rayforge. Pueden proporcionar:

- Nuevas operaciones
- Filtros de importación/exportación
- Controladores de máquina
- Mejoras de interfaz de usuario
- Bibliotecas de materiales

## Servicios en línea

La opción **Habilitar servicios externos de addons** controla el acceso al registro en línea, la
instalación remota y los servicios de licencias de Gumroad y Patreon. Cuando está deshabilitada, los
addons integrados y los ya instalados localmente siguen disponibles, pero Rayforge no realiza
solicitudes a servicios externos de addons.

## Addons Instalados

La lista de addons muestra todos los addons instalados con:

- **Nombre**: El nombre para mostrar del addon
- **Versión**: Versión instalada actualmente
- **Descripción**: Breve descripción de la funcionalidad
- **Estado**: Si está habilitado o deshabilitado
- **Interruptor de activación**: Activa o desactiva el addon

## Addons integrados

Rayforge incluye addons integrados ya instalados. Aparecen en la lista de addons instalados con un
icono de addon integrado y no es necesario descargarlos ni instalarlos. Los addons integrados no se
pueden desinstalar, pero puedes activarlos o desactivarlos con el interruptor de su fila.

Algunos addons requieren otro addon. Si un addon requerido está desactivado, al activar el addon se
abre un diálogo **¿Activar dependencias?** que enumera los addons faltantes; elige **Activar todos**
para activar el addon junto con sus requisitos.

## Detalles del Addon

![Vista de detalle del addon](/screenshots/app-settings-addons-detail.webp)

Haz clic en la fila de un addon — en la lista de addons instalados o en el diálogo del Registro de
Addons — para abrir su vista de detalle. La vista de detalle muestra:

- **Capturas de pantalla**: Una galería deslizable, cuando el autor del addon proporciona capturas
- **Descripción**: Una descripción más larga de lo que hace el addon, con formato Markdown
- **Autor, versión y licencia**
- Un enlace al repositorio del addon
- La acción **Instalar**, **Actualizar** o **Desbloquear**, según el estado del addon

Las capturas de pantalla y la descripción larga se cargan desde el registro en línea. Cuando los
servicios externos de addons están desactivados o no se puede acceder al registro, la vista de
detalle sigue mostrando la información local del addon.

## Gestionando Addons

### Activando y desactivando addons

Cada fila de addon instalado tiene un interruptor a la derecha. Actívalo para activar el addon y
desactívalo para desactivarlo. Los cambios se aplican de inmediato. Si el addon requiere
dependencias desactivadas, confirma el aviso **¿Activar dependencias?** con **Activar todos**.

### Instalando Addons

Los addons integrados ya están instalados; omite esta sección para ellos.

1. Abre la página **Addons** en los ajustes de la aplicación
2. Haz clic en **Instalar nuevo complemento...**
3. En el diálogo **Registro de complementos**, explora los addons disponibles. Haz clic en la fila
   de un addon para abrir su vista de detalle o haz clic en **Instalar** en su fila
4. Confirma la instalación (los addons de la comunidad muestran un aviso de confianza)
5. Espera a que se complete la instalación; el addon aparece en la lista de addons instalados

Para instalar un addon que no está en el registro, haz clic en **Instalar desde URL...**, introduce
la URL del repositorio Git en el diálogo **Instalación manual** y haz clic en **Instalar**.

Instalar desde el registro o desde una URL remota requiere **Habilitar servicios externos de
addons**. Cuando los servicios externos están desactivados, los addons integrados e instalados
localmente siguen disponibles.

### Actualizando Addons

Cuando hay actualizaciones disponibles, un indicador aparece en el diálogo del Registro de Addons.
Haz clic en **Actualizar** para instalar las actualizaciones disponibles.

### Eliminando Addons

1. Busca el addon en la lista de addons instalados
2. Haz clic en el botón de desinstalación de su fila
3. Confirma la eliminación haciendo clic en **Desinstalar**

Los addons integrados no se pueden desinstalar; desactívalos con el interruptor en su lugar.

<!-- prettier-ignore-start -->
:::warning
Eliminar un addon puede afectar documentos que usan sus características.
:::
<!-- prettier-ignore-end -->

## Addons de la Comunidad

Los addons que no fueron creados por el equipo de Rayforge se marcan como addons de la comunidad con
un icono dedicado en las listas de addons.

Al instalar un addon de la comunidad, un diálogo de confirmación explica que el addon no lo
proporciona el propio Rayforge y muestra un enlace al repositorio del addon. Abre el enlace en tu
navegador para revisar el código y su autor antes de continuar.

<!-- prettier-ignore-start -->
:::warning
Los addons tienen el mismo acceso a tu ordenador y a tus archivos que el propio Rayforge. Instala
addons de la comunidad solo si confías en sus autores.
:::
<!-- prettier-ignore-end -->

## Fuentes de Addons

Los addons pueden instalarse desde:

- **Repositorios**: Repositorios Git que contienen addons
- **Registro oficial**: Addons curados por el equipo de Rayforge

## Temas Relacionados

- [Generador de Piezas por IA](../addons/ai-workpiece-generator.md) - Generar diseños a partir de
  descripciones de texto
- [Máquinas](machines) - Configuración de máquina
- [Materiales](materials) - Bibliotecas de materiales
- [Recetas](recipes) - Recetas de operaciones
