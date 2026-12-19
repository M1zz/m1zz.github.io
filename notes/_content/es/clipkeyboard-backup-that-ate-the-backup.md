---
title: El arreglo de la copia de seguridad que podía borrar la copia
description: Mi app guardaba toda tu copia en un único registro de iCloud y lo sobrescribía cada vez. Al arreglar la copia automática, ese registro quedó a un paso de perderse, y cerrar el agujero me llevó cuatro reglas en una tarde.
---
A las 12:26 del 19 de junio arreglé la copia de seguridad automática para que se ejecutara de verdad. A las 12:42, el siguiente commit dice que ese arreglo había agrandado un problema peor: un teléfono sin nada dentro podía ahora escribir esa nada encima de tu copia buena. El resto de la tarde se fue en cerrar ese agujero, y los dos primeros intentos no lo cerraron.

Hago [ClipKeyboard]({app}), un teclado para los textos que escribes una y otra vez: direcciones, números de cuenta, la respuesta que mandas cada semana. Esas notas son toda la razón de ser de la app, así que perderlas es lo peor que puede hacer. Este artículo trata de la copia de seguridad, que durante la mayor parte de este año fue un solo registro en tu iCloud, sobrescrito cada vez.

## Un registro y dos apps que lo leían distinto

La copia era un único registro con un nombre fijo en tu base de datos privada de iCloud. Cada copia reemplazaba su contenido. No había historial.

El 29 de enero, las copias del iPhone fallaban con un error al guardar el registro. Un solo campo de un registro de iCloud admite alrededor de 1 MB, así que saqué las notas de los campos normales y las pasé a archivos adjuntos, que no tienen ese límite. Desde entonces el iPhone escribía sus notas en un campo llamado `memosAsset` y, al restaurar, miraba primero ahí y, si no había nada, recurría al campo antiguo, `memos`.

La app de Mac tenía su propia copia del código de las copias de seguridad, y esa no se tocó. Siguió escribiendo en `memos` y leyendo solo de `memos`.

![Qué campo escribía y leía cada app, del 29 de enero al 23 de abril]({img}/two-keys.png "Sacado de los dos archivos de copia tal como estaban antes del 23 de abril.")

Así que, durante casi tres meses, el Mac no podía ver nada de lo que guardaba el iPhone. Miraba en el campo que el iPhone ya no usaba. Y como era el mismo registro, cuando el Mac guardaba, rellenaba `memos` y dejaba ahí el `memosAsset` del iPhone. Leyendo ahora los dos archivos uno al lado del otro, un iPhone que restaurara después habría mirado primero en `memosAsset` y habría encontrado su propia copia, más antigua. Además, una copia grande del Mac podía fallar por completo, porque seguía usando el campo de 1 MB.

El 23 de abril pasé el Mac a los mismos campos, con el mismo recurso para las copias antiguas y los mismos tres reintentos que tenía el iPhone. Ese commit arregló otra cosa: pulsar Back Up (hacer copia) justo después de abrir la app a veces no hacía nada. La app le preguntaba a iCloud al arrancar si habías iniciado sesión, y la respuesta llegaba un momento después. Si pulsabas en ese intervalo, te trataba como si no hubieras iniciado sesión. Ahora cada copia, restauración y borrado vuelve a preguntar y espera la respuesta.

## Activar la copia automática

El 1 de junio quise que las notas del iPhone aparecieran en el Mac sin que nadie hiciera nada. La copia automática pasó a estar activada por defecto para quien nunca la hubiera configurado, y el iPhone hacía una copia poco después de arrancar, salvo que ya hubiera hecho otra en la última hora. El Mac solo restauraba por su cuenta cuando no tenía ninguna nota, así que nunca escribía encima de nada.

Esa copia del iPhone vivía dentro del servicio de copias, y el servicio solo se creaba cuando algo lo pedía. Lo que solía pedirlo era la pantalla de copia en iCloud. Si nunca la abrías, el temporizador no empezaba, la vigilancia de cambios tampoco, la copia del arranque no se ejecutaba y «Last backup» (última copia) se quedaba congelado. Eso es lo que arreglé a las 12:26 del 19 de junio: crear el servicio cuando se abre la app.

## Un registro que cualquier cosa puede sobrescribir

Este es el problema que describe el commit de las 12:42. Borras la app, la vuelves a instalar y las notas del teléfono ya no están, que es justo para lo que sirve una copia. Pero ahora la copia automática se ejecuta al arrancar. El teléfono tiene una lista vacía. Guarda la lista vacía encima del único registro que lo tenía todo. Luego pulsas Restaurar y no recuperas nada.

El arreglo de las 12:42 era sencillo: si no hay notas, no hay nada que copiar, así que se salta.

Diez minutos después, a las 12:52, un commit dice que eso no bastaba. Desde finales de mayo, una instalación nueva pone cuatro notas de ejemplo en la app, para que veas lo que hace antes de escribir nada. Una app reinstalada es una instalación nueva. La lista no está vacía. Tiene cuatro ejemplos, y la copia cambiaría tus notas por esos cuatro. La nueva regla: contar solo las notas que no son ejemplos y, si no hay ninguna, saltarse la copia.

A las 13:41 llegó una tercera regla, porque la segunda aún dejaba un hueco. Reinstalas, ves los cuatro ejemplos y escribes una nota nueva antes de acordarte de restaurar. Ahora hay una nota de verdad. La regla de los ejemplos deja pasar la copia, y tu copia se queda en cinco notas. La tercera regla dice que una copia automática nunca puede reducir la copia a menos de la mitad de lo que ya contiene, siempre que contenga al menos cuatro notas. Una copia iniciada por ti todavía podía hacerlo. El mismo commit añadió tres pruebas: un teléfono vacío, un teléfono solo con ejemplos y una caída repentina.

![Una reinstalación pasada por cada regla]({img}/rules.png "Calculado a partir de las reglas de cada commit. El 120 es un ejemplo.")

La tabla muestra lo que hacen esas reglas con una reinstalación, calculado con un script corto que copia cada una. Partimos de una copia de 120 notas. Cada fila es la regla vigente a esa hora del 19 de junio. Solo la última conserva las 120 en los dos pasos.

![El 19 de junio, del primer arreglo a las copias con fecha]({img}/june-19.png "Horas de los commits del 19 de junio.")

## Guardar más de una copia

A las 14:35 cambié lo que había debajo. Ahora cada copia que sale bien guarda además otra con fecha, y la app conserva las quince más recientes. En la pantalla de copias apareció la lista «Restore from a previous version» (restaurar desde una versión anterior), con la fecha de cada copia y cuántas notas tenía. Si alguna vez una copia mala se cuela por las tres reglas, la de antes sigue ahí.

![Un registro sobrescrito, comparado con las reglas y las copias con fecha]({img}/overwrite.gif "Un dibujo de lo que hace el código, no una grabación.")

La tarde siguiente, el 20 de junio, la copia que inicias tú también dejó de poder encogerse en silencio. Si fuera a dejar la copia vacía, o por debajo de la mitad, la app pregunta antes y dice cuántas notas hay ahora y cuántas quedarían. La copia automática simplemente se la salta, como antes. La pantalla de copias empezó a mostrar cuántas notas contiene la copia actual.

El 21 de junio, la versión 4.3.4 añadió una salida que no depende para nada de iCloud: exportarlo todo a un solo archivo y volver a importarlo. Al importar se combina nota por nota y nunca se borra nada. Todos los lugares donde la app guarda sus notas pasaron a escribir en un archivo temporal y a intercambiarlo después, para que un cierre inesperado a mitad del guardado no deje un archivo a medias. Y el botón Back Up dejó de decir «hecho» cuando no había pasado nada. Ahora dice cuántas notas ha copiado, o que no había nada que copiar, o que se la ha saltado para proteger la copia que ya existe.

## Lo que miraría primero

Leyendo el código para este artículo descubrí que el mismo camino hacia una copia de la lista vacía existía antes de las 12:26. El 15 de junio la app había empezado a ofrecer la restauración al abrirse en un teléfono sin notas. Preguntar si había una copia que restaurar creaba el servicio de copias, y crear el servicio ponía en marcha la copia del arranque. En un teléfono reinstalado, la oferta de restaurar y la copia que podía vaciar el registro empezaban en el mismo momento. El arreglo de las 12:26 no creó el riesgo. Hizo que alcanzara a todo el mundo.

Lo que se me queda es lo razonable que era cada paso. Pasar a archivos adjuntos arregló un error real. Activar la copia por defecto ayudó a quien tiene dos dispositivos. Crear el servicio al arrancar arregló un fallo real. Cada cambio hizo que la copia se ejecutara más a menudo, y una copia que se ejecuta más a menudo escribe más a menudo encima del único ejemplar. Las reglas llegaron después. Las quince copias son lo que haría primero la próxima vez.

Si guardas en [ClipKeyboard]({app}) algo que odiarías volver a escribir, Export to File (exportar a un archivo), en la pantalla de copias, te da una copia que vive donde tú la pongas.
