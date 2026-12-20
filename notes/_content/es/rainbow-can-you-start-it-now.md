---
title: ¿Puedes empezarlo ahora? Tardé cuatro intentos en preguntarlo
description: Mi app de tareas preguntaba qué porcentaje del trabajo era cada paso. Nadie que esté dividiendo un trabajo puede responder eso, así que pasé una semana buscando una pregunta mejor.
---
Tienes que escribir un informe, así que lo divides en pasos. Decidir el esquema, reunir los archivos, escribirlo, enviarlo. Ahora bien, ¿qué porcentaje del total es "reunir los archivos"?

Yo tampoco lo sé. Pero durante un día de agosto, eso era lo que preguntaba mi app.

Hago [Rainbow of Desire]({app}), una app para iPhone que muestra qué tan llenas están tus semanas, con cada compromiso dibujado como una franja de color. También tiene una lista de tareas, y una tarea se puede dividir en pasos. Esto trata de esa única función, y de la semana que pasé averiguando qué debía preguntarte.

## Cinco minutos, doce veces

La razón para dividir algo era un problema mío. Había estado quitando de mi día pequeñas tareas repetidas, y el tiempo que recuperé era real. Lo quería para escribir. Seguía sin tener tiempo para escribir.

El tiempo volvía en migajas. Cuarenta segundos aquí, dos minutos allá. Cinco minutos doce veces no son una hora, porque escribir exige unos minutos solo para recordar por dónde ibas, y para entonces los cinco minutos se acabaron. Los míos se iban casi siempre en deslizar la pantalla.

Así que hay trabajo que cabe en una migaja y trabajo que no, y necesitas saber cuál es cuál antes de que aparezca la migaja. Si te pones a elegir cuando te quedan cinco minutos libres, elegir se los come. Ese fue el trabajo que le di a la app. Tomar una tarea grande, dividirla y tener algo listo para agarrar.

## Primer intento: ¿qué parte es?

El 23 de agosto lo construí de arriba abajo. Decías cuánto iba a llevar todo, y eso era el cien por ciento. Los pasos se lo repartían. Cuatro pasos recibían un cuarto cada uno, y si cambiabas uno, los demás se movían para que el total siguiera cuadrando.

![Cambiar la parte de un paso hace que se muevan todos los demás]({img}/percent.gif "La aritmética del 23 de agosto, repetida con un ejemplo. El negro significa que esa parte la fijaste a mano.")

Fui cuidadoso con las cuentas. Divide una hora en siete partes de minutos enteros y sobran cuatro. Me aseguré de que también se repartieran, para que el total fuera siempre exactamente cien.

La aritmética era correcta y la pregunta era inútil. Si no has escrito el informe, no puedes saber que el esquema es el 10% de él. Y supón que lo supieras. Nada en el número 10 te ayuda a empezar.

## Segundo intento: ¿qué se interpone?

Lo tiré al día siguiente.

Lo que decide si haces un paso, escribí entonces, es lo que todavía falta antes de que puedas ponerle las manos encima. Así que cada paso recibió una de cinco palabras en lugar de un número. Traducidas más o menos, eran "enseguida", "una vez desplegado", "muy concentrado", "decidir primero" y "en espera".

Cada palabra te decía además cuándo. Algo que necesita sus papeles desplegados es para un momento en que puedas desplegarlos. Algo que espera una respuesta no es problema tuyo hasta que la respuesta llega.

Las horas también se dieron la vuelta. En vez de derramarse desde arriba, se sumaban desde los pasos. Hasta la barra de progreso tuvo que cambiar. Un paso que está esperando a alguien no te quita nada de tiempo, así que con las cuentas antiguas podías terminarlo y la barra no se movía. Pasé a contar pasos.

Tenía una mala costumbre, que arreglé un día después. La app también hacía su propia conjetura a partir de las palabras del nombre de un paso, y la conjetura ganaba. Podías marcar un paso como "enseguida" y que te dijeran, en la misma pantalla, que no tenías nada que pudieras hacer en cinco minutos. Si te pregunto algo, no debería pasar por encima de la respuesta.

## El tercer intento duró 36 minutos

Elegir una palabra también rellenaba un tiempo, y los dos se mostraban juntos. "Enseguida, 15 min". "Desplegado, 30 min".

¿Eso es una condición o una duración? Se leía como un solo bloque, y cada mitad hacía más difícil entender la otra.

La noche del 28 de agosto me puse a reparar la redacción. Las cinco palabras se volvieron frases en regla: listo ahora, necesita preparación, necesita concentración, necesita una decisión, esperando una respuesta. Saqué el tiempo de la etiqueta. Añadí una línea de explicación debajo de cada opción.

![Cuatro commits entre las 21:03 y las 21:39 del 28 de agosto]({img}/evening.png "Horas tomadas de los commits.")

Diecisiete minutos después quité las etiquetas de la lista, porque anotar una línea no debería significar tomar tres decisiones. Siete minutos después de eso las quité de la página de detalle, donde estaban tapando los pasos. Quedaban un filtro y unos cuantos rincones sueltos, y a las 21:39 borré la idea entera.

Todo el diseño descansaba en que hubiera una sola cosa que elegir. Tenía que ser evidente, y si necesitaba una línea de explicación debajo de cada opción, no lo era.

Durante el día y medio siguiente, lo único que la app preguntaba sobre un paso era cuánto iba a llevar.

## Cuarto intento: dejar de preguntar primero

Seguía necesitando saber qué pasos caben en cinco minutos. Lo que había hecho mal era más grande que la redacción. Con una etiqueta, la app te entrega un veredicto. Si el veredicto falla, no tienes manera de ver por qué, así que no puedes distinguir si la app se equivoca o si tú la entendiste mal.

Así que el 30 de agosto puse en la pantalla el razonamiento, en forma de dos preguntas que cualquiera puede comprobar.

- **¿Arranca sin calentamiento?** Si tienes que releer hasta donde ibas, en eso se van los cinco minutos.
- **¿Puedes terminarlo en cinco minutos?** Si no, se te queda a medio abrir en la cabeza y se filtra en lo siguiente.

Dos síes lo convierten en un paso de cinco minutos. Cualquier otra cosa necesita tiempo reservado.

![Lo que preguntaba la app, en cuatro versiones]({img}/asks.png "Las preguntas están abreviadas y traducidas. Las fechas son de los commits.")

El otro cambio fue quién va primero. Ahora la app responde las dos preguntas por su cuenta, a partir del nombre del paso y de su duración. "Llamar a la clínica" arranca en frío y termina cuando cuelgas. "Escribir el informe", no. Tú solo intervienes cuando ha conjeturado mal, y entonces tu respuesta se mantiene.

Anotar una línea volvió a ser solo eso. La escribes y sigues adelante.

## Y entonces todo llevaba cinco minutos

Había un hueco en esto, y se vio al día siguiente.

Si escribías solo un nombre, sin tiempo, la app trataba el tiempo ausente como ningún tiempo. Algo que no lleva ningún tiempo cabe en cinco minutos, desde luego. De modo que casi todo lo que escribías recibía un pequeño rayo verde, la marca de "agarra esto ahora".

![Seis tareas con solo un nombre, juzgadas por dos versiones de la app]({img}/bolts.png "Las dos versiones del código que juzga, ejecutadas de nuevo para este artículo. Escribí los nombres en coreano, el único idioma de la app en aquel momento.")

Mudarse de casa: cinco minutos.

Se arregló el 31 de agosto, y el arreglo fue enseñarle a la app una tercera respuesta. Sin un tiempo, y sin ninguna palabra conocida en el nombre, ahora dice que todavía no lo sabe. Un rayo vale algo solo si puedes fiarte de él, y uno en cada línea es lo mismo que ninguno.

Por eso también la parte más alta de la lista está cerrada a las conjeturas de la app. Ahí solo van los pasos que marcaste tú.

## Pasos que no se esperan unos a otros

Una vez que la app supo qué pasos estaban listos, asomó otra vieja suposición. Siempre había tratado los pasos como una fila y te ofrecía el primero sin terminar.

Para borrador, revisión y publicación, eso está bien. Para una mudanza, no. Puedes contratar a los de la mudanza, cambiar tu dirección o llenar una caja en cualquier orden, y la app te estaba mostrando una de las tres cosas y escondiendo las otras.

![Una cadena muestra un paso, un conjunto suelto muestra tres]({img}/order.png "Un dibujo del interruptor, con los dos ejemplos con los que estaba trabajando.")

Podría haberte dejado conectar los pasos entre sí con flechas. Pero alguien que divide un trabajo a mano termina con cuatro o cinco líneas, y esas casi siempre van todas en orden o ninguna. Así que hay un solo interruptor para todo el conjunto: en orden, o en cualquier orden.

## Lo que queda del porcentaje

Sigue ahí, en cierto modo. Si les pones tiempos a tus pasos, la app muestra qué parte del total ocupa cada uno. Es útil, ya que el paso que sale en un 60% es el que hay que volver a dividir.

Era el mismo número desde el principio. Te lo había estado pidiendo a ti, cuando era algo que la app podía calcular y decirte.

![Las dos preguntas y una tarea dividida en la app]({img}/app.png "Pantallas de las imágenes de la app en la tienda, con tareas de muestra.")

Las conjeturas siguen sin ser ingeniosas. Se guían por palabras. Escribe hoy "File the taxes" (presentar los impuestos) en inglés y la app le pone un rayo, porque "file" está en su lista de trabajos rápidos. Así que abre el paso, mira cuál de las dos respuestas es absurda y dale la vuelta. Puedo vivir con una app que se equivoca con tus impuestos, siempre que puedas ver por qué y que acepte tu palabra.

[Rainbow of Desire se descarga gratis]({app}), y dividir tareas y las dos preguntas forman parte de la app gratuita. Toma algo que hayas estado posponiendo y busca en ello el único paso que no necesita calentamiento.
