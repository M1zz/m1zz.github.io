---
title: Cinco cosas a las que eché la culpa antes de dar con el ajuste que yo mismo había puesto
description: Mis apps de Mac y iPhone dejaron de compartir tareas. En una hora encontré cinco problemas reales. La raíz era un ajuste que había elegido cinco semanas antes para arreglar otro error.
---
La noche del 1 de septiembre, mi Mac tenía una tarea y mi iPhone tenía cuatro. Los dos estaban conectados a la misma cuenta de iCloud y ejecutaban apps pensadas para compartir una sola lista. Ninguno mostraba un error. Cada uno creía, sin más, que su lista era la lista completa.

Hago [Rainbow of Desire]({app}), una app para iPhone que dibuja qué tan llenas están tus semanas, con una lista de tareas al lado. En aquel momento tenía una hermana para Mac que era una app aparte, y las dos debían pasarse planes y tareas a través de iCloud. Esto trata de la hora que pasé averiguando por qué no lo hacían, y de cuántas cosas ciertas encontré antes de dar con la que importaba.

## Una lista que gana y una lista que pierde

Los planes sí llegaban. El registro del iPhone decía que había bajado del Mac 4 rutinas y 8 bloques planificados, justo las cantidades que el Mac había enviado. Solo las tareas estaban atascadas, y en ambas direcciones.

La primera causa que encontré era real. En el iPhone había separado los datos en dos almacenes locales, uno para los planes y otro para las tareas, y los dos apuntaban a la misma base de datos privada de iCloud. El motor de sincronización de Apple admite varios almacenes en una app solo cuando cada uno va a un tipo distinto de base de datos. Pon dos en la misma y uno de ellos pierde en silencio. Sin error, sin una línea en el registro. Los planes habían ganado. Las tareas habían perdido.

El Mac había estado construido igual durante un tiempo breve, y ya lo había devuelto a un solo almacén a las 22:55 de esa noche. A las 23:04 hice lo mismo en el iPhone y dejé una nota en mayúsculas: no vuelvas a separar esto.

Ahí debería haber terminado. No terminó. Al unir los almacenes, las dos apps pasaron a escribir los mismos registros, y los registros no coincidían.

## Veintisiete casillas que el iPhone no tenía

Piensa en cada tarea como una fila de una hoja de cálculo que vive en iCloud. Cada app tiene su propia idea de qué columnas hay en esa hoja. En agosto había añadido al Mac una función que permitía que una tarea llevara un plan de aviso: quién tiene que enterarse y para cuándo. Sumó 13 columnas a las tareas, 13 a los bloques planificados y una a las categorías. Veintisiete en total. El iPhone no tenía ninguna.

Eso era peligroso de una manera callada. La lista de tareas guarda constantemente. Si el iPhone guardaba una fila sin esas columnas, podía borrar lo que el Mac había escrito ahí, y nunca se enteraría. Así que el mismo commit añadió las 27 al iPhone, solo como almacenamiento. El iPhone no las mostraría. Simplemente dejaría de borrarlas.

Aun así, nada se movió. Peor: cuando por fin encontré el error de verdad, el iPhone mostraba 0 rutinas y 0 bloques. Los planes que antes cruzaban también se habían detenido.

![La noche del 1 de septiembre, paso a paso]({img}/night.gif "Cada paso es un commit de esa noche, con su hora real. Cada uno encontró algo cierto. Solo el último era la raíz.")

## Preguntarle al servidor y quedarse sin respuesta

La siguiente idea fue que el servidor no conocía en absoluto los tipos de registro. iCloud tiene dos salas para los datos de una app, Development (desarrollo) y Production (producción). En Development, el servidor crea por su cuenta las columnas y los tipos de registro nuevos la primera vez que una app los escribe. En Production, donde viven las versiones del App Store, no lo hace. Alguien tiene que pulsar un botón en una consola web para copiar la estructura.

Así que a las 23:18 añadí una comprobación a los ajustes de la app. Le preguntaba al servidor por cada uno de los seis tipos de registro, una consulta por tipo. Si faltaba alguno, el servidor lo diría.

Cuatro minutos después, los seis volvieron con el mismo error, "invalid arguments" (argumentos no válidos). La comprobación necesitaba un índice de búsqueda que el servidor nunca había creado, porque el motor de sincronización no busca. Solo pregunta qué ha cambiado. Una prueba que falla igual tanto si la respuesta es sí como si es no, no es una prueba.

La reescribí para que leyera todos los registros de la zona y los contara por tipo. De todos modos resultó ser una pregunta mejor. "¿Existe este tipo?" importa menos que "¿qué hay de verdad ahí arriba?". Cero tareas en el servidor significa que el Mac nunca logró enviar ninguna. Algunas en el servidor y ninguna en pantalla significa que el iPhone no puede leer lo que llegó. Eso se arregla en lugares completamente distintos, y en la app las dos cosas se veían como una lista vacía.

## Abrir el sobre

A las 23:28 empecé a anotar lo que el motor de sincronización cuenta de sí mismo. Anuncia cada intento de prepararse, de bajar y de subir, y si funcionó. El fallo de subida decía `CKErrorDomain Code=2 "(null)"`.

El código 2 significa "fallo parcial". Es un sobre. Los motivos de verdad están dentro, uno por cada registro que falló. Yo había estado imprimiendo el sobre. A las 23:39 la app empezó a abrirlo y a contar los motivos por tipo.

Seis minutos después, el registro decía esto:

> Cannot create or modify field 'CD_isManualWeight' in record 'CD_BacklogItem' in production schema

y justo debajo:

> Never successfully initialized and cannot execute request

## El campo que me habían dicho que no tocara

`isManualWeight` era una sola columna de sí o no en una tarea. La añadí el 23 de agosto para una función que te dejaba fijar qué parte de un trabajo era cada paso. Al día siguiente reemplacé esa función y la columna quedó inútil. La dejé ahí, con esta nota encima:

> Ya no se usa. Está en el esquema de CloudKit ya desplegado y compartido con los usuarios y con la app de Mac, así que no se puede borrar. No leerla ni escribirla.

Esa nota era la razón por la que nunca la había vuelto a mirar. También era falsa. El servidor jamás había oído hablar de `isManualWeight`. Nunca se había desplegado. La nota era una suposición sobre el servidor, escrita como si fuera un hecho, y yo la había creído durante ocho días porque sonaba prudente.

La segunda línea del registro fue la sorpresa mayor. Yo esperaba que el servidor rechazara la única fila con la columna desconocida y siguiera con el resto. No lo hace. Una sola columna desconocida impide que arranque todo el motor de sincronización. No sube nada y no baja nada. Planes, rutinas y tareas, todo detenido por una columna que no usaba ninguna pantalla.

![Cómo una columna desconocida lo detiene todo]({img}/one-field.png "A la izquierda, lo que esperaba. A la derecha, lo que pasó. El error solo aparece si abres el sobre.")

## El juego de los topos

A las 23:45 construí una herramienta para encontrar de una vez todas las columnas como esa. Bajaba lo que el servidor tenía para cada tipo de registro, leía lo que la app creía que tenía cada tipo y restaba. Luego empecé a borrar.

A las 23:51, en el iPhone, quité `isManualWeight` y las 27 columnas del plan de aviso que había añadido 47 minutos antes. Tampoco estaban en el servidor. A las 23:54, en el Mac, quité también `isManualWeight`. El Mac sí usaba las 27, así que ahí no podía borrarlas. Las marqué como no guardadas, de modo que las pantallas seguían funcionando, pero un plan de aviso desaparecía al cerrar la app. Estaba rompiendo una función para recuperar la sincronización.

Míralo con un poco de distancia. Cada vez que cambiaba las columnas de la app, editaba mi lado de una hoja de cálculo cuyo otro lado solo cambiaba cuando una persona pulsaba un botón en una consola. Podía borrar hasta que coincidieran. La siguiente columna nueva volvería a romperlo.

## El ajuste de julio

A las 23:57 escribí el commit que dice qué estaba mal de verdad. Las dos apps tenían un ajuste que las obligaba a usar Production, incluso en las versiones de prueba que ejecutaba en mi propio escritorio.

Lo había puesto yo mismo el 27 de julio. La app de Mac de la tienda escribía en Production. Mi versión de prueba del iPhone leía de Development. Eran el mismo contenedor pero salas distintas, así que el iPhone no veía ni un solo plan del Mac. Fijar la versión de prueba a Production hizo que se encontraran. Arregló aquel error a la 1:37 de la madrugada y pasé a otra cosa.

También significaba que mis versiones de prueba corrían ahora contra un servidor que nunca añade una columna por su cuenta. Cada columna que añadía mientras construía una función era una columna que Production no conocía, hasta que yo me acordaba de la consola. La sincronización no se rompió el día que puse el ajuste. Se rompió la primera vez que una versión de prueba escribió una columna que yo había olvidado. `isManualWeight` era una de ellas, añadida el 23 de agosto.

La nota de julio hasta me advertía, solo que de lo que no era:

> Por este ajuste, las versiones de depuración leen y escriben datos reales de los usuarios.

![Dos salas, y la versión que había fijado a la equivocada]({img}/rooms.png "Las versiones del App Store siempre usan Production. El ajuste solo decide adónde van mis propias versiones de prueba.")

Así que lo devolví a Development. Ahora las columnas nuevas aparecen en el servidor en cuanto una versión de prueba las escribe. Mis versiones de prueba dejan de tocar datos reales, que era lo que preocupaba a la nota antigua. En el Mac, las 27 columnas volvieron a guardarse, y en el iPhone también regresaron, seis minutos después de que las borrara.

![Veintisiete columnas, puestas y quitadas, en dos apps]({img}/fields.png "Cada celda es un commit. En el Mac duraron un mes. En el iPhone aparecieron y desaparecieron dos veces en unas dos horas.")

## La parte que un ajuste no puede arreglar

Quedaba la tienda. Las versiones del App Store siempre usan Production. Cambiar mi ajuste no alteraba eso. Solo trasladaba el problema de mi escritorio al día del lanzamiento.

Una hora después encontré la siguiente trampa. El servidor solo crea una columna después de que una app haya escrito de verdad un valor en ella. Un campo opcional vacío, como una fecha límite que nadie ha puesto, ni siquiera se envía. Así que nunca aparece en Development, y cuando copio Development a Production no está ahí para copiarse. Luego, meses más tarde, la primera persona que pone una fecha límite hace que su app envíe una columna que Production nunca ha visto, y su sincronización se detiene. En silencio, y solo para ella.

![Un campo con valor crea una columna, uno vacío no]({img}/sample.png "Usar la app a mano no detecta esto. Tendrías que acordarte de rellenar cada campo una vez, a propósito.")

Probar a mano todas las funciones antes de publicar no lo detectaría. Es demasiado fácil saltarse una, y la que te saltas no la ves. Así que a las 00:54 añadí un botón, solo para depuración, que crea una muestra de cada tipo de registro con todos los campos opcionales rellenos, espera a que suba y la borra. Los registros se van. Las columnas se quedan. Entonces el botón de la consola copia una estructura completa.

## Tres semanas después

El 28 de septiembre estaba otra vez leyendo registros.

> Cannot create or modify field 'CD_sessionStartsRaw' in record 'CD_Routine' in production schema

La versión de Mac de la tienda tenía una columna nueva para las horas predeterminadas de las comidas. Production no la tenía. Fallaron 146 registros en un solo lote, y el Mac había dejado de enviar y de recibir. La tarea más reciente del Mac en mi iPhone era del 22 de septiembre a las 9:36 de la mañana.

El mismo problema de columnas, el mismo silencio. La diferencia era que yo ya sabía qué línea buscar, y la lista de pendientes que escribí esa tarde tenía cuatro líneas: pulsar el botón de muestras, desplegar en la consola, abrir la versión de la tienda y revisar el registro, y añadir a mi lista de comprobación de lanzamiento un paso que pregunte si desplegué el esquema.

El ajuste de julio había sido un buen arreglo para el error que tenía delante. Lo que escondía era cómo trata el servidor una columna que no conoce. La nota sobre `isManualWeight` había sido prudente con lo que no era.

El 13 de octubre añadí una columna a los bloques planificados para el tiempo que una tarea llevó de verdad. Nueve minutos después, el registro de commits dice que la columna se había creado a mano en la consola y se había desplegado en Production. Ese es el hábito que me dejó la noche del 1 de septiembre. No tiene nada de ingenioso. Es un botón, pulsado antes del lanzamiento y no después del silencio.

[Rainbow of Desire está en el App Store]({app}). El ajuste sigue hoy en Development. La nota que tiene encima termina con la línea que más me habría gustado que leyera mi yo de julio: si te saltas el despliegue, la app de la tienda sufre el mismo accidente.
