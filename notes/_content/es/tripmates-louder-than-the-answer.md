---
title: Letras grandes para lo que ya está decidido
description: Mi planificador de viajes sabía hacer preguntas y era tímido con las respuestas. Luego dos teléfonos se pusieron de acuerdo, muy educadamente, en que un viaje decidido no tenía fechas.
---
A las ocho y cuarto de la tarde del 11 de diciembre, lo más grande que había en la tarjeta más importante de mi planificador de viajes era la palabra «Decided» (decidido). Estaba dentro de una gruesa insignia verde. Debajo, en las mismas letras pequeñas que todo lo demás en la app, estaban las cosas que se habían decidido: las fechas, la isla, el aeropuerto.

Acababa de agrandar esa insignia a propósito, para que fuera más fácil notar que un viaje estaba cerrado. Dos horas después los tamaños estaban al revés.

La app es [Tripmates]({app}). Unas cuantas personas planean juntas un viaje. Proponen lugares, se responden entre sí, se reparten las reservas y terminan con un horario que comparten todas. No hay registro y no mantengo ningún servidor. Hice el primer commit el 20 de noviembre. Esto va de lo que ocurre en ella después de que una pregunta ha recibido respuesta, que resultó necesitar más cuidado que el preguntar.

## La insignia hablaba más alto que las fechas

La app se había construido alrededor de las preguntas abiertas. Cada propuesta tenía botones debajo, una barra que mostraba quién había respondido y una fila de caras con las personas que aún no. Es razonable, porque las preguntas abiertas dan trabajo. Pero cuando una pregunta se cerraba, su respuesta se encogía hasta ser una línea de texto cualquiera.

Mi primer arreglo fue gritar que estaba cerrada. Una etiqueta más grande, blanco sobre verde, y una tarjeta verde alrededor.

![Tres versiones de la misma tarjeta en una sola tarde]({img}/louder.png "Redibujadas a partir de los tamaños de letra del código de esa tarde. El contenido nunca cambia, solo lo que se ve grande.")

Mira la del medio como alguien que abre la app en el aeropuerto. No necesitas que te digan que existe una decisión. Necesitas saber qué aeropuerto.

Así que a las diez y veinticinco los tamaños habían intercambiado sus puestos. La palabra «Decided» volvió a ser una pequeña línea verde. Las fechas, el destino y el punto de salida pasaron a ser el texto más grande de la pantalla. También quité los pequeños rótulos que decían When, Where y From. Un símbolo de calendario junto a una fecha no necesita la palabra «When» (cuándo) encima.

Esa misma tarde, un paso terminado dejó de mostrar su lista de tareas. Cuando todo lo de una lista está marcado, la lista estorba, así que la app la aparta y sube la respuesta arriba del todo.

## Nadie está a cargo de la respuesta

Para explicar lo que salió mal después, tengo que contar cómo llegan siquiera a ponerse de acuerdo los teléfonos.

Cada teléfono guarda su propia copia completa del viaje. Las copias viajan como archivos, o a través de iCloud de Apple una vez que has compartido un código de invitación, y cuando dos de ellas se encuentran, la app las fusiona. El viaje se guarda como muchos registros pequeños: uno por cada persona, por cada lugar, por cada respuesta. Para cualquier registro, gana la versión más reciente. La gente casi siempre escribe solo sus propios registros, así que rara vez se estorban.

Ahí dentro nada dice «este lugar está confirmado». La app nunca guarda un veredicto sobre un lugar. Mira las respuestas y vuelve a calcular el veredicto cada vez, de modo que dos teléfonos cualesquiera con las mismas respuestas llegan al mismo resultado, sea cual sea el orden en que llegaron las copias.

Todo lo que la gente vota funciona con esa regla, y al principio eso incluía las fechas del viaje.

## Tres días votando fechas

El 10 de diciembre había añadido una forma de empezar un viaje antes de que nadie supiera cuándo era. Proponías un rango de días, y todos respondían con yes (sí), I'll follow (me adapto) o no. Cuando todas las personas habían respondido a un rango y nadie estaba en contra, podías pulsar un botón para hacerlo oficial. El destino funcionaba igual.

Sobre el papel queda ordenado. Ahora piensa en lo que quiere decir la gente cuando dice no a una fecha. Una tiene que estar de vuelta un día antes. Otro no puede salir hasta el 31. No se están oponiendo al viaje. Te están diciendo cuándo pueden estar, y la app solo les había dado un botón rojo para decirlo.

![Las mismas tres personas como votación y como días escritos]({img}/days.png "Tres rangos de fechas del viaje de ejemplo de la app. A la izquierda supuse que cada persona dice yes solo a sus propios días. El verde de la derecha significa que están todos.")

El 13 de diciembre quité la votación. Ese commit elimina más del triple de líneas de las que añade. En Tripmates ya no se acuerdan las fechas. Escribes los días en que vas, y el destino simplemente se teclea. La primera persona que lo hace le da al viaje sus fechas, y si las tuyas son distintas, se quedan distintas y ya está. Dos días después la app empezó a dibujar los días de cada uno unos debajo de otros, así que el tramo en el que están todos juntos aparece solo.

Los lugares tenían una versión más leve de lo mismo. Una sola persona a la que no le apetecía un lugar podía bloquearlo para todo el grupo. Eso también cambió el día 13. Las respuestas son ahora «I'm in» (me apunto), «I'll tag along» (los acompaño) y «I'll skip» (paso), y si pasas, los demás pueden ir igualmente. Si un lugar solo tiene sentido con todo el mundo, puedes marcarlo así, y entonces basta con que una persona pase para frenarlo.

## Dos teléfonos de acuerdo, y los dos equivocados

Sin la votación, las fechas de un viaje eran un simple dato que alguien había tecleado. Uno pensaría que un dato es más fácil de conservar que una votación. El 15 de diciembre estaba arreglando una forma en que la app podía perderlo.

Así ocurre. El nombre del viaje, su destino y sus fechas se guardaban todos juntos en un mismo registro. Pongamos que Minji anota sus días, así que el viaje ya tiene fechas. El teléfono de Junho aún no se ha enterado. Él teclea el destino, y su teléfono guarda ese registro entero, incluida la parte que dice que no hay fechas. Su versión es más reciente. Cuando las dos copias se encuentran, gana la suya, entera.

![Dos teléfonos fusionándose con la regla antigua y con la nueva]({img}/merge.gif "Una ilustración de las dos reglas de fusión, con nombres del viaje de ejemplo.")

Ahora los dos teléfonos dicen que el viaje todavía no tiene fechas. La fusión hizo exactamente lo que prometía. Todos acabaron con la misma respuesta, y era la equivocada. Me había pasado una tarde haciendo enormes las cosas decididas, y aquí podían volver calladamente a estar sin decidir.

También podía pasar en un solo teléfono, si los detalles del viaje se guardaban desde una copia más antigua.

## Mirar lo que la gente escribió

Podría haber partido ese registro en trozos más pequeños. Lo que hice en cambio, el 15 de diciembre, fue devolver las fechas a la regla en la que ya confiaba: no dependas de un veredicto guardado cuando puedes calcularlo.

Los días de Minji también están en su propio registro, y ese no lo había tocado la edición de nadie más. Así que ahora, después de cada cambio, de cada carga y de cada fusión, la app lo comprueba. Si el viaje afirma no tener fechas, pero alguien que va en él ha anotado cuándo va, entonces tiene fechas, y se rellenan a partir de esa persona. Todos los teléfonos recorren la lista en el mismo orden, así que todos eligen a la misma persona.

![Tres situaciones pasadas por las dos reglas]({img}/merge-rules.png "Copié las dos versiones de la regla en un pequeño script y pasé tres situaciones por ellas, fusionando en los dos órdenes.")

La última fila no está en mis notas de aquel día. Solo apareció cuando ejecuté las dos reglas una junto a la otra para este artículo. El código antiguo sellaba el registro compartido como recién modificado cada vez que rellenaba las fechas, así que una persona que anotaba sus días también podía borrar un destino del que aún no tenía noticia. El código nuevo no toca ese sello, porque las fechas siempre se pueden volver a encontrar. Un solo arreglo había tapado dos agujeros.

Ahora hay una prueba para esto, y su nombre es una frase: las fechas escritas nunca vuelven a quedar sin decidir.

## Lo que hoy lleva las letras grandes

La primera pantalla de un viaje sigue abriéndose con esa tarjeta verde. Desde el 14 de diciembre muestra tu propia versión: tus días y tu punto de salida, aunque el resto del grupo viaje de otra manera. Hay un lápiz en la esquina, porque decidido no quiere decir bloqueado.

![La tarjeta de lo decidido, los lugares y el horario en el viaje de ejemplo]({img}/app.png "El viaje de ejemplo tal como se veía el 13 de diciembre. El botón de la tarjeta ha cambiado desde entonces, y los pasos de arriba ahora son cinco.")

Más abajo, todo lo que sigue abierto lo dice. Un lugar te cuenta que tiene dos respuestas de cinco, o que todos se apuntan y le falta una hora. El horario completo, que puedes enviar a la gente como imagen, dice arriba que las cosas todavía se están decidiendo y pueden cambiar. Lo sigue diciendo hasta que deja de ser cierto.

Un chat de grupo es bueno para discutir un viaje. Lo que no sabe hacer es quedarse quieto después. Sube lo suficiente y las fechas están ahí en alguna parte, entre la foto del almuerzo de alguien y un pulgar hacia arriba.

[Tripmates es gratis]({app}), sin compras dentro. Hay un viaje de ejemplo a Jeju que puedes abrir y toquetear por tu cuenta. Tiene cinco personas, tres juegos de fechas y ocho lugares sobre los que discutir, y una tarjeta arriba que ya ha dejado de discutir.
