---
title: Una hoja, dos columnas
description: Mi app para clases sabía el minuto exacto de cada pregunta y lo mostraba como un punto. Poner las palabras junto a los apuntes me llevó hasta diciembre.
---
«¿Cómo de grande debe ser cada paso? ¿Quién lo decide?»

Es una pregunta estupenda si estabas en el aula. Encuéntrala en una lista una semana después y podría ir de subir escaleras. Se escribió a las 10:18 en una clase sobre aprendizaje automático, justo después de las palabras «da pasos pequeños en contra del gradiente», y sin esas palabras no queda gran cosa de ella.

[LectureQ]({app}) es una app para ese tipo de pregunta. Estás escuchando una clase, algo no te cuadra, pulsas un atajo, lo escribes con las palabras más sencillas que tengas y vuelves a escuchar. Más tarde encuentras la respuesta y la anotas con tus propias palabras. La pregunta de arriba sale de la clase de ejemplo que uso para las capturas de pantalla de la app.

Desde la primera versión, el 25 de julio de 2026, cada pregunta tenía un lugar para su momento. El momento importaba lo bastante como para tener un campo desde el primer día. Tardé hasta diciembre en ponerlo donde se pudiera leer.

## El campo que nadie tiene tiempo de rellenar

Un momento es fácil de querer y difícil de recoger. En la primera versión había una casilla pequeña bajo la pregunta que decía «Momento de la clase, por ejemplo 12:34, opcional». Estaba vacía.

Piensa en quién tenía que rellenarla. Estás en una clase. Ya has dejado de escuchar para escribir una línea. Ahora se supone que debes buscar un reloj, leerlo y teclear cuatro cifras y dos puntos, mientras quien habla sigue adelante sin ti.

![El campo de la hora en julio y en agosto]({img}/moment.png "Un dibujo de la casilla que había bajo la pregunta. Sus palabras están traducidas de la primera versión, que solo estaba en coreano.")

El 5 de agosto hice que la app rellenara la hora actual al abrirse la casilla. Puedes cambiarla, o borrarla si no quieres ninguna. Si guardas y sigues escribiendo, la siguiente pregunta recibe su propia hora nueva. La computadora había sabido qué hora era desde el principio, y durante once días yo le había estado pidiendo a la gente que se lo dijera.

## El bloque que no se dejaba borrar

Los apuntes de LectureQ se guardan en bloques. Un bloque tiene un comienzo, una duración y lo que hayas escrito durante ese tiempo, de modo que de diez a once es un bloque y la hora después del descanso es otro. Las preguntas van en una línea a un lado, a la altura del minuto en que se hicieron.

Eso solo funciona si hay un bloque junto al que colocarse, así que yo había escrito un ayudante. Cuando una pregunta caía fuera de todos los bloques, la app creaba un bloque a su alrededor. Si se te ocurría algo a las 3:11 de la tarde, mucho después de clase, te salía un pequeño bloque de tarde con tu pregunta en él. Cubría el espacio anterior al primer bloque, el que queda entre dos bloques y el posterior al último.

Entonces intenté borrar un bloque, y no se fue.

Sí que se fue, por un instante. El bloque desapareció, las preguntas de esa hora se quedaron sin sitio, el ayudante se dio cuenta y les construyó una casa. Lo que volvió parecía el mismo bloque, salvo que los apuntes que tenía ya no estaban.

![Borrar un bloque en julio y en agosto]({img}/block-came-back.gif "La regla de julio aplicada a la clase de ejemplo de la app. Al borrar de 11:10 a 12:00 vuelve un bloque vacío de 11:00 a 11:52.")

Cada mitad estaba haciendo su trabajo. Borrar quitaba el bloque. El ayudante cuidaba de las preguntas sueltas. Lo que faltaba era alguna noción de que una persona había querido que ese bloque desapareciera. Desde el 5 de agosto, una vez que borras un bloque en una clase, el ayudante deja de actuar en esa clase para siempre, y las preguntas que se quedaron sin bloque esperan al final del último que hayas conservado.

Había además un obstáculo más pequeño. La única forma de borrar un bloque era hacer clic derecho sobre él, y casi todo el bloque es un cuadro de texto, que se quedaba el clic derecho para sí. Así que ahora también hay un botón de borrar en los ajustes del bloque, con una pregunta previa, porque los apuntes se van con él.

## Acierta con el minuto, calla las palabras

Para el otoño todas las preguntas estaban en el minuto correcto. Podría haberlo dado por terminado. Esta es la pantalla principal, y sigue siendo la que te sale hoy si no cambias nada.

![La pantalla principal con la misma pregunta marcada en tres sitios]({img}/three-places.png "Una pantalla real con la clase de ejemplo, de octubre. Una pregunta, tres sitios.")

Sigue la pregunta sobre los pasos. Sus palabras están en la lista de la izquierda. Su momento es una marca redonda en la línea del centro. Su respuesta está a la derecha, bajo las mismas palabras otra vez. Los apuntes que explican qué es un «paso» también están en el centro, junto a la marca, y la marca no dice nada. Para leer la pregunta junto con lo que se estaba diciendo tienes que emparejar un punto de una columna con una línea de otra, o señalar el punto y esperar a que salga una etiqueta.

Las vistas adicionales no ayudaban con eso. Había un resumen, un grafo de qué pregunta llevó a cuál, una página con todos los bloques en orden cronológico y otra sobre lo que esperabas aprender. En julio eran una fila de diez iconos en la parte superior de la ventana. En agosto metí la mayoría en un solo menú, y en septiembre quité los colores, las insignias y los degradados. Cada vez la ventana quedaba más tranquila, y la pregunta seguía sin estar junto a los apuntes.

Había estado ordenando la pantalla alrededor del problema. A la app se le daba bien saber que una pregunta pertenecía a las 10:18, y trataba como cosa tuya la tarea de mostrarte cómo eran las 10:18.

## Alguien ya lo resolvió en papel

Hay una manera antigua de tomar apuntes a mano que todavía se enseña a los estudiantes, llamada método Cornell. Trazas una línea de arriba abajo, hacia la izquierda de la página. Los apuntes van en la columna ancha de la derecha. Las preguntas y las pistas van en la estrecha, a la altura de los apuntes a los que se refieren. Abajo dejas sitio para resumir lo que has aprendido.

Yo tenía las tres cosas. Estaban en tres sitios distintos, y una de ellas era una ventana emergente.

El 7 de diciembre construí la página. En el Mac hay una línea azul pálido que recorre la hoja. A su derecha están tus apuntes, bloque a bloque. A su izquierda, las preguntas de ese bloque, escritas enteras, en el orden en que las hiciste, cada una con su hora. Las preguntas de seguimiento van con un poco de sangría. Lo que aprendiste está abajo.

![Las preguntas pasan de una lista a su sitio junto a los apuntes]({img}/into-place.gif "Un dibujo hecho a partir del código de maquetación, con la clase de ejemplo. Empieza como una lista sin más, y luego cada pregunta va al bloque en el que se hizo.")

No hubo que cambiar ningún dato. La pregunta que era un punto a las 10:18 es una línea de texto a las 10:18, y el cálculo que decide a qué bloque pertenece es el mismo que antes colocaba el punto. Un iPhone es demasiado estrecho para dos columnas de texto, así que ahí el lado izquierdo conserva las horas y las marcas, y los apuntes y las preguntas se van turnando por la derecha.

## Dos casillas para una sola idea

Con la hoja en su sitio, algunas cosas empezaron a verse raras, y las casillas de verificación fueron las primeras.

Cuando dabas con una respuesta, la escribías y marcabas «Resolved» (resuelta). Entonces aparecía una segunda casilla, «Include in What I Learned» (incluir en lo que aprendí), ya marcada. La había añadido porque no todas las respuestas merecen guardarse. Pero eso significaba que cerrar una pregunta te consultaba sobre cómo archivarla, justo en el momento en que acababas de entender algo.

En la hoja nueva hay un solo botón, y dice «Answer and Resolve» (responder y resolver). Si no has escrito una respuesta, no te regaña, pone el cursor donde va la respuesta. Si la has escrito, la pregunta se vuelve verde y cae en lo que aprendiste, abajo. Si prefieres no conservar alguna, puedes quitarla más tarde, cuando repases.

![La hoja entera, con las pistas a la izquierda, los apuntes a la derecha y las respuestas aprendidas debajo]({img}/one-sheet.png "Un dibujo de la hoja del Mac con la clase de ejemplo. Se muestran dos de sus cuatro respuestas aprendidas.")

Las seis vistas con las que había acabado se han quedado en dos. Una es el cuaderno. La otra es el repaso, donde primero salen las preguntas que aún no has respondido y después lo que has aprendido. El grafo y lo demás no se han tirado. Están en un menú, adonde vas si los quieres.

## Por ahora, detrás de un interruptor

Todavía no he hecho de esto la pantalla normal. Por ahora es una vista previa, en iPhone y en Mac. Abre Ajustes, luego la página de próximas funciones, y activa el nuevo diseño. Lee las mismas clases y las mismas preguntas y, si lo desactivas, la pantalla antigua sigue ahí con todo dentro. En iPad y en Vision Pro no está listo, así que ahí no verás el interruptor.

Las diez primeras clases son gratis, con las preguntas, los apuntes con hora y el resumen. [LectureQ está en el App Store]({app}) para Mac, iPhone y iPad.

En cuanto a los pasos del primer párrafo, la clase de ejemplo tiene la respuesta. Lo decides tú, se llama tasa de aprendizaje, y alrededor de 0,01 es un buen punto de partida.
