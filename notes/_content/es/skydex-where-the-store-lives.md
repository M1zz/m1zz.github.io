---
title: Las fotos nunca estuvieron donde yo creía
description: Dos veces en un mes me equivoqué sobre dónde guardaba mi app su único archivo importante. Una vez el tablero apareció vacío. Otra, una red de seguridad vigilaba la carpeta equivocada.
---
El 12 de agosto abrí mi app y el tablero estaba vacío. Todos los cielos que había reunido habían desaparecido. Nada había fallado y nada se había borrado. Había cambiado una línea de ajustes que parecía un nombre, y resultó ser una dirección.

Hago [SkyDex]({app}), una app para coleccionar los colores del cielo. Cada foto que tomas se convierte en una bolita de un tablero, con una línea opcional que escribes sobre ella. Todo eso vive en un archivo de tu teléfono, más una carpeta con las fotos originales al lado. Ese archivo es lo único de la app que no se puede reconstruir. El resto son matemáticas.

Esto trata de cuántas veces me equivoqué sobre dónde estaba ese archivo, y de lo que cambió cada error.

![Una tabla de seis fechas, con dónde creía que estaba el archivo y dónde estaba de verdad]({img}/timeline.png "Tres de las seis columnas son rosas. Cada una es una racha de días en que el código acertaba en algo en lo que yo me equivocaba.")

## Una dirección, no un nombre

Toda app de iPhone tiene un identificador, algo como com.example.AppName. Yo había estado tratando el mío como una etiqueta. El primero era provisional, com.yourname.SkyDex, y el 12 de agosto lo cambié por uno propio para poder activar el servicio meteorológico de Apple.

iOS usa ese identificador para decidir qué carpeta pertenece a qué app. Un identificador nuevo es una app nueva, y una app nueva recibe una carpeta nueva y vacía. Los cielos seguían en el teléfono, en la carpeta de la app antigua, y la nueva no tenía forma de verlos.

![Cambiar el identificador de la app la dirige a una carpeta nueva y vacía, y la antigua conserva los cielos]({img}/new-id.gif "Los tres cielos no se movieron. La app, sí.")

En una cosa tuve suerte. La versión antigua de la app seguía instalada, y su carpeta seguía existiendo. Con las herramientas de desarrollo de Apple desde mi computadora, saqué una copia de la carpeta entera, integré los cambios recientes en el archivo principal y metí todo en la app nueva. Volvieron tres cielos: dos del 11 de agosto y uno del 12, con sus notas y dos fotos originales.

Ese mismo día escribí una regla al principio del readme, antes que cualquier otra cosa: no cambies el identificador de la app. Debajo están los pasos de recuperación, comando por comando, empezando por "haz esto antes de borrar la app antigua, porque al borrarla se borra también la carpeta". La misma entrada termina con una frase que me alegra haber escrito. Mientras la colección viva en una sola carpeta de un solo teléfono, este tipo de accidente puede volver a pasar, y esa parte todavía no estaba arreglada.

Cinco días después cambié el nombre que se muestra bajo el icono de la app. El commit deja claro que cambió el nombre visible y que el identificador no. El identificador no es un nombre. Es donde vive el almacén, y lo había mudado una vez y lo había perdido todo una vez.

## Una red de seguridad para la carpeta equivocada

El día antes del tablero vacío, el archivo ya me preocupaba de otra manera.

La forma habitual de abrir el almacén en SwiftData, de Apple, cierra la app a propósito si el archivo no se puede abrir. Para la mayoría de las apps eso está bien durante el desarrollo. Para una app cuyo valor entero es un archivo, una app que no arranca es una app que no puedes arreglar desde dentro. Así que el 11 de agosto pasé a abrir el almacén yo mismo, y si fallaba, apartaba el archivo en lugar de borrarlo.

El 20 de agosto añadí iCloud, para que la colección sobreviviera a un teléfono perdido. Eso convirtió un intento en cuatro.

![Los cuatro pasos por los que pasa la app para abrir su archivo]({img}/steps.png "El paso 3 es el único que toca el archivo. Durante día y medio no estuvo tocando nada.")

El paso nuevo era el segundo. Si iCloud falla, la app prueba el mismo archivo sin sincronizar antes de sospechar siquiera del archivo. Un permiso que falta o una compilación mal firmada son un motivo para no sincronizar, y nunca son un motivo para quitar de en medio las fotos de una persona. Sin ese paso, un solo ajuste equivocado en una compilación se habría abierto como un tablero vacío.

La noche siguiente estaba leyendo el registro de un primer arranque. Empezaba con cientos de líneas de errores de la base de datos. Resultaron ser inofensivos. iOS crea la carpeta compartida pero no las carpetas de dentro, así que el primer intento fallaba, y la base de datos creaba ella misma la carpeta que faltaba y volvía a intentarlo.

Para acallar ese ruido tuve que escribir exactamente dónde estaba el archivo. Ahí fue cuando vi que no estaba en la carpeta propia de la app. Estaba en la compartida.

El 18 de agosto había añadido widgets. Un widget es un pequeño programa aparte, y para compartir cualquier cosa con la app necesita una carpeta compartida, que se llama grupo de apps. En cuanto la app tiene un grupo de apps, SwiftData pone su archivo ahí por defecto. Yo no me había dado cuenta. El paso que apartaba un archivo roto seguía mirando en la carpeta propia de la app. Un día en que el almacén no se abriera, no habría movido nada, y la app habría caído directamente al último paso.

Así que durante día y medio tuve un cuidadoso plan de cuatro pasos en el que un paso vigilaba una habitación vacía.

## Un cierre que la compilación no veía

El mismo cambio de iCloud tenía una trampa más silenciosa, y es de la que avisaría a cualquiera.

La sincronización de iCloud despierta a la app con notificaciones silenciosas, y la app tiene que decir en su archivo de ajustes que las acepta. Sin esa línea, iCloud no deja una advertencia en el registro. Detiene la app en cuanto arranca.

Hay una manera cómoda de poner entradas del archivo de ajustes en la configuración de compilación del proyecto, y la usé. Para esta entrada en concreto no existe. Xcode vio un nombre que no conocía y lo descartó sin decir nada. La compilación salió bien y la app murió al arrancar. Solo me enteré porque la ejecuté en el simulador y abrí el informe del fallo. Ahora hay un archivo de ajustes de verdad en el proyecto. La nota que lo acompaña dice que la única prueba es abrir los ajustes de la app ya terminada y leerlos. Una compilación correcta no demuestra nada.

## Lo que dice el último paso

El cuarto paso, abrir en memoria, fue siempre el último recurso. La app funciona, pero nada de lo que añades se guarda. Hasta el 2 de noviembre lo hacía en silencio. Podías pasar una tarde tomando fotos y escribiendo notas que a la mañana siguiente ya no estarían.

Ahora te lo dice, una vez, en todos los idiomas que habla la app: "No se pudieron abrir tus registros. Tus registros guardados no se han borrado. Lo que añadas ahora no se guardará, así que cierra la app y ábrela de nuevo". No es una pantalla alegre. Es mejor que una tarde que pierdes sin saberlo.

## Llevarlo de vuelta

En diciembre el archivo se movió una vez más, y esta vez a propósito.

Compartir una carpeta trae una regla consigo. Si una app se duerme en segundo plano mientras todavía tiene bloqueado un archivo de una carpeta compartida, iOS la cierra. En los informes de fallos aparece como el código 0xdead10cc. Los widgets, de todos modos, nunca abrían el almacén. Solo leen un pequeño resumen que la app les deja en la carpeta compartida. Así que no había ninguna razón para que el almacén estuviera ahí.

El 7 de diciembre volvió a la carpeta propia de la app. Después de lo de agosto no quería hacerlo moviéndolo sin más.

![Cómo se mueve el archivo de la carpeta compartida a la carpeta de la app]({img}/move.png "El archivo principal es el último en llegar, así que si está, es que todo lo demás ya llegó.")

La mudanza ocurre una sola vez, antes de abrir el almacén. Primero se copia todo a un sitio temporal junto a la nueva ubicación, los cambios recientes, las fotos originales y el archivo principal, y solo entonces se renombra para dejarlo en su lugar. El archivo principal va al final, de modo que si está ahí, la mudanza terminó. Si falla alguna copia, se borran las piezas a medio hacer, la app abre la ubicación antigua en ese arranque y lo intenta de nuevo la próxima vez. Los archivos antiguos no se borran. Se quedan donde estaban como respaldo. Tres pruebas automáticas lo cubren: un archivo antiguo que se copia, una instalación nueva sin nada que copiar y un segundo arranque que no debe volver a copiar.

El ajuste de iCloud no cambia. Si tenías la sincronización activada, sigue activada.

## Dónde está ahora

Mientras escribo esto, el archivo vive en la carpeta propia de la app. El identificador no ha cambiado desde el 12 de agosto, y el readme sigue empezando con la misma regla.

La pregunta que me llevo de todo esto es "¿adónde manda mis datos este ajuste?" y no "¿qué hace este ajuste?". Un identificador de app, la carpeta compartida de un widget y un ajuste de compilación que no existía parecían, cada uno, no tener nada que ver con el almacenamiento. Cada uno movió el archivo, o lo habría hecho.

[SkyDex está en el App Store]({app}), y el tablero es gratis. Con iCloud activado, que es parte de Pro, un teléfono nuevo recupera tu colección. El identificador sigue siendo el del 12 de agosto, y no pienso tocarlo.
