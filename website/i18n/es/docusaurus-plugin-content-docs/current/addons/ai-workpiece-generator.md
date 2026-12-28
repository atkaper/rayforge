# Generador de Piezas por IA

Crea diseños para corte láser a partir de descripciones de texto usando inteligencia artificial.

## Descripción General

El addon Generador de Piezas por IA te permite crear diseños simplemente describiendo lo que
quieres. Escribe una descripción como "una forma de estrella simple" o "un engranaje con 8 dientes"
y la IA generará una pieza lista para tu cortadora láser.

El Generador de Piezas por IA es un addon integrado: ya está instalado con Rayforge y no es
necesario descargarlo. Normalmente está activado de forma predeterminada. Si está desactivado o no
aparece en el menú **Herramientas**, actívalo en los ajustes de la aplicación.

![Diálogo del Generador de Piezas por IA](/screenshots/addon-ai-workpiece-generator.webp)

## Activar el addon

1. Abre los ajustes de la aplicación y selecciona **Addons**
2. Busca **Generador de Piezas por IA** en la lista de addons instalados
3. Activa el interruptor de su fila
4. Si aparece el diálogo **¿Activar dependencias?** porque **Dibujante** está desactivado, haz clic
   en **Activar todos**

El comando **Generar pieza de trabajo con IA...** aparecerá entonces en el menú **Herramientas**.

## Requisitos

Antes de usar este addon, necesitas configurar un proveedor de IA en **Proveedores de IA** dentro de
los ajustes de la aplicación. Consulta [Proveedor de IA](../application-settings/ai-provider.md)
para instrucciones de configuración.

## Usar el Generador

1. Abre **Herramientas → Generar pieza de trabajo con IA...**
2. Introduce una descripción de la forma que quieres crear
3. Especifica las dimensiones en milímetros
4. Haz clic en **Generar** para crear tu diseño
5. La pieza generada aparecerá en tu lienzo

## Consejos para Mejores Resultados

- **Sé específico**: "una estrella de 5 puntas con puntas afiladas" funciona mejor que "una
  estrella"
- **Mantenlo simple**: La IA funciona mejor con diseños geométricos sencillos
- **Especifica detalles**: Incluye detalles importantes como número de dientes, esquinas o simetría
- **Usa descripciones físicas**: Describe la forma, no los parámetros de corte

## Ejemplos de Prompts

- "una forma de corazón simple"
- "un engranaje con 12 dientes"
- "un hexágono con un agujero circular en el centro"
- "una flecha apuntando a la derecha"
- "un copo de nieve con 6 brazos"

## Temas Relacionados

- [Proveedor de IA](../application-settings/ai-provider.md) - Configurar proveedores de IA
- [Dibujante](../features/sketcher/index.md) - Dibujar formas manualmente
