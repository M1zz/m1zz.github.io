---
title: Una app en inglés solo de nombre
description: Le puse a mi app de diario un nombre en inglés y notas de versión en inglés. Por dentro, cada palabra seguía en coreano, y no había nada que traducir.
---
A las 16:06 del 29 de julio hice que el nombre bajo el icono de mi app cambiara con el idioma del teléfono. Veintiséis minutos después había terminado de escribir sus notas de versión en inglés. Quien leyera esas notas, pusiera su teléfono en inglés y tocara el icono habría descubierto que el nombre era lo único en inglés que tenía la app.

La app es [Mochimo]({app}), un diario que llevas conversando con un pequeño personaje. Te pregunta cómo te fue con algo, tú respondes y él lo recuerda. En julio se llamaba ZinggumDol, una palabra coreana para las piedras con las que se cruza un arroyo, y el personaje era una piedrecita. Esto trata de cuánto se tardó en pasar de un nombre en inglés a una app que habla inglés, y de por qué esa distancia no se podía cubrir traduciendo.

## El nombre fue la parte fácil

El nombre llevó un solo commit. Una app de iPhone guarda dos nombres en su interior, y cambié los dos, porque algunas pantallas del sistema usan el segundo y habrían seguido mostrando el nombre antiguo. El widget es un paquete aparte que no hereda nada de la app, así que recibió su propia copia.

Después escribí las notas de versión en inglés. No traduje las coreanas. Las escribí de nuevo, porque expresiones como "lo que alcanzaste y lo que se quedó callado" necesitan explicación en cuanto salen del coreano.

Mientras lo hacía, me di cuenta de que estaba evitando algo. Las notas coreanas mencionan las pantallas por su nombre. En las inglesas describía lo que hace cada pantalla y dejaba fuera los nombres. El commit dice por qué: quien leyera en inglés vería esos nombres en coreano en la pantalla, así que un nombre en inglés en las notas sería un nombre imposible de encontrar.

Esa tarde añadí una línea a la lista de comprobación previa al lanzamiento. Abrir una ficha en inglés le dice a la gente que la app está en inglés, y ahora mismo solo lo está el nombre. Luego lo dejé ahí seis semanas.

## Dos imágenes en la carpeta de capturas

La noche del 9 de septiembre fusioné la app rehecha con la antigua. Las pantallas antiguas, cosas como los ajustes y el código de acceso, habían recibido el inglés media hora antes. La parte rehecha, que es toda la conversación, no.

Quince minutos después de la fusión hice las capturas coreanas para la tienda, seis en total. Luego abrí la app con el idioma forzado a inglés para hacer las inglesas, y guardé dos imágenes en la carpeta de inglés. La nota que las acompaña dice que no son capturas para la tienda. Son pruebas.

![La pantalla de inicio enteramente en coreano y una pantalla de ajustes mitad en coreano, mitad en inglés]({img}/evidence.png "Las dos imágenes que archivé el 10 de septiembre, rescatadas del historial del proyecto. Ambas se tomaron con el idioma de la app en inglés.")

La pantalla de inicio está en coreano de arriba abajo. La de ajustes es más rara. Su mitad superior, que venía de la app rehecha, está en coreano. Su mitad inferior, que venía de la antigua, dice "Set passcode" (configurar código) y "Daily reminders" (recordatorios diarios).

## No había nada que traducir

Las herramientas de Apple reúnen todos los textos de una app en un catálogo, con una fila por frase, y quien traduce rellena las demás columnas. Las frases de mi piedrecita no estaban en el catálogo. No había filas para ellas.

Eso es porque la piedrecita no tenía frases. Tenía piezas. Cuando te recuerda algo que escribiste, toma un momento ("hace unos días"), el nombre de tu meta y unas cuantas palabras tuyas, y lo pega todo en una línea. Y el coreano necesita una pieza más en medio, una partícula que marca la meta como aquello de lo que se habla. Tiene dos formas. Si el nombre de la meta termina en consonante es "eul", y si termina en vocal es "reul". La app no puede saber de antemano cómo llamarás a tu meta, así que una pequeña función mira la última letra y elige.

![La misma frase construida para tres metas en coreano y luego en inglés]({img}/particle.png "La regla de la partícula, copiada de la app a un pequeño script y aplicada a tres nombres de meta. Las líneas en inglés salen del catálogo tal como está hoy.")

Una frase montada así solo existe mientras la app está en marcha. El catálogo nunca la ve. Y aunque la hubiera visto, una frase en inglés no sigue el mismo orden.

![Las cuatro piezas encajan en una frase coreana y luego se reordenan para el inglés]({img}/assemble.gif "La línea coreana se pega de izquierda a derecha. La inglesa pone tus palabras antes de la meta y no le sirve de nada la cuarta pieza.")

Así que todavía no tocaba traducir. Primero la app tenía que dejar de construir frases coreanas cuando no estaba hablando coreano.

## Cuarenta y dos minutos

El segundo commit de esa noche llegó cuarenta y dos minutos después de las pruebas. Cambió tres lugares donde se montan frases.

La función de la partícula ahora no devuelve nada fuera del coreano. El comentario que dejé ahí dice que una partícula suelta en una frase en inglés se lee como una frase rota, y así es.

La piedrecita tiene dos voces en coreano, una cortés y otra informal, y cada frase se escribió dos veces a mano. El inglés no tiene esa división. Así que fuera del coreano la app toma siempre la frase cortés, la usa como clave para buscar una traducción y oculta el ajuste que te permite elegir.

El tercer cambio fue decidir qué significa "hablar coreano". Lo obvio es mirar el idioma del teléfono, y es un error. Un teléfono en francés, con una app que no tiene francés, muestra la app en su idioma de origen, que aquí es el coreano. Si le hubiera quitado las partículas a esa persona, le habría estropeado el coreano. Por eso la app pregunta qué idioma ha cargado en realidad.

![Horas de los commits de la noche del 9 de septiembre]({img}/night.png "Del registro de commits. El punto naranja es cuando entraron las pruebas y el verde, cuando salieron.")

Después de eso por fin hubo algo que traducir. Setenta y cuatro frases con huecos entraron en el catálogo como plantillas. Otras 106 frases normales se buscan mientras la app está en marcha, donde las herramientas de Apple no pueden verlas, así que las registré a mano. Al final había 559 filas, todas con coreano e inglés, y el inglés estaba escrito con la voz de la piedrecita: no te mete prisa y nunca dice "fracasar".

Borré las dos imágenes de prueba y puse en su lugar seis capturas de verdad.

## Lo que seguía haciendo en coreano

Ahí no acabó la cosa, y cada resto era un poco más difícil de ver que el anterior.

El 27 de septiembre encontré que la pantalla de edición seguía mostrando etiquetas en coreano, igual que el botón de cerrar al final de una conversación. Esos eran descuidos corrientes. Lo otro que encontré ese día no lo era. Puedes contestarle a la piedrecita en voz alta, y un modelo de lenguaje en el teléfono ordena lo que dijiste en una o dos frases. Sus instrucciones pedían un coreano natural. Así que podías hablarle en inglés a una app en inglés y recibir tu propia respuesta en coreano. Ahora las instrucciones dicen que se mantenga el idioma en que habló la persona y que no se traduzca.

Ese mismo día noté que el nombre en inglés bajo el icono había vuelto a un nombre anterior de la app. Lo había puesto en julio, y en algún punto del camino se había deshecho.

Un día después, Xcode reescribió el catálogo y marcó algunas de mis frases más recientes como obsoletas, es decir, sin uso. Eran de las registradas a mano, que se buscan con la app en marcha, así que desde donde mira Xcode nada las usa. Un clic en "eliminar las no usadas" habría borrado las traducciones. No se habría cerrado nada. Cuando falta una fila, la app recurre al coreano que le servía de clave, así que la piedrecita simplemente habría vuelto a decir algunas de sus frases en coreano. Las frases así ahora llevan una marca de conservadas a mano. Hoy, 248 de las 636 filas del catálogo tienen esa marca.

## "Leave it for now"

El 22 de octubre la app pasó de dos idiomas a veinticuatro en un día. Tres semanas después volví a leer el inglés, esta vez en serio, y no era bueno.

El coreano tiene un verbo, "namgida", que significa dejar algo tras de sí, y es la palabra cotidiana para escribir una nota o un comentario. El inglés que había escrito en septiembre lo había trasladado como "leave" (dejar) una y otra vez.

![Siete textos en inglés antes y después del 14 de noviembre]({img}/words.png "Tomados del cambio de ese día en el catálogo. La columna izquierda es lo que la app decía hasta entonces.")

"I'll leave it for now" es lo que la piedrecita te ofrecía para decir que hoy no. Es gramaticalmente correcto y no suena a nadie. Lo mismo pasa con "left 3 days ago" en una nota que escribiste el lunes. Nada de eso me había parecido mal, porque leía el inglés con la frase coreana todavía en la cabeza.

Los otros idiomas tenían el mismo problema, ya que se habían traducido del mismo original. Veinticinco minutos después del commit del inglés llegó otro que cambió 1,839 textos en 21 idiomas. Corregía las traducciones de "leave", botones de respuesta que no decían lo que hacían y al menos un error claro: el botón que detiene tu dictado se había traducido, en alemán, francés y japonés, como el botón que detiene la lectura en voz alta.

## Una esquina, volteada dos veces

El árabe llegó el 22 de noviembre, y con él la primera pantalla que va de derecha a izquierda. Los globos de diálogo tienen una esquina afilada que apunta a quien habla. En árabe el personaje pasa al lado derecho, así que escribí código para mover la esquina con él.

![Tres globos de diálogo con la esquina a la derecha, a la izquierda y de nuevo a la derecha]({img}/bubble.png "Lo que hicieron los dos commits, con once minutos de diferencia.")

Entonces miré la pantalla. La esquina estaba en el lado equivocado. El sistema ya refleja las formas recortadas en un diseño de derecha a izquierda, así que mi volteo y el suyo se anulaban. El arreglo, once minutos después, fue borrar lo que había añadido. En cierto modo es el mismo error que el de la partícula. Había dado por hecho que ocuparme del idioma era tarea mía en todos los rincones, y aquí la cantidad correcta de trabajo era ninguna.

## Veinticinco

El catálogo tiene ahora 25 idiomas. La piedrecita se ha convertido en un animal con forma de mochi y la app ha vuelto a cambiar de nombre, pero esa es otra historia.

![La misma pantalla de conversación en inglés, coreano y árabe]({img}/now.png "Las capturas actuales de la tienda. La árabe está reflejada, amigo incluido.")

Las pantallas ya tienen nombres en inglés, así que las notas de versión pueden mencionarlos y tú puedes encontrarlos. La función que elige entre "eul" y "reul" sigue en el código. Trabaja para el coreano, donde hace falta, y en los otros veinticuatro idiomas devuelve un texto vacío y se queda fuera de la frase.

[Mochimo se puede descargar gratis]({app}), con espacio para tres metas antes de necesitar Pro.
