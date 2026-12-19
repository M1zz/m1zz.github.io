---
title: Tomar prestada la forma de un río de una captura
description: Mi mapa en blanco necesitaba ríos y colinas impresos, y los mapas de Apple no entregan sus formas. Así que la app le toma una foto al mapa y la calca por color.
---
En el mapa de Apple de Seúl, el río Han es de un solo color. En el estilo pálido, con los nombres atenuados, es rojo 189, verde 232, azul 249, de una orilla a la otra. Las placas azules con el número de las autopistas son de otro azul, 183, 210, 255. Puestos uno al lado del otro parecen primos. Durante dos meses mi app no supo distinguirlos, y después, durante dos días, sí supo, pero solo a costa de tirar lagos.

Hago [Buktu Buktu]({app}), una app para iPhone cuyo mapa empieza como una hoja de papel en blanco. Por donde caminas aparecen puntos. No se dibuja nada más, y esa es la gracia, y también el problema. En una hoja vacía no puedes saber dónde está nada.

Así que el 23 de agosto decidí que dos cosas estarían impresas en el papel antes de que dieras un paso: el agua y las colinas. No se puede caminar sobre un río, y caminar por una colina no dibuja su contorno. Si la app esperara a que las pisadas las mostraran, no aparecerían nunca. El antiguo mapa coreano del que sigo tomando ideas, el Daedongyeojido, también ponía primero sus ríos y sus cordilleras.

![Una foto del mapa que se convierte en un río impreso en cuatro pasos]({img}/print.gif "Los cuatro pasos, ejecutados de nuevo para este artículo con las reglas de la app. La foto se tomó en un Mac con los ajustes de la app.")

## Pedir una forma y recibir una foto

El mapa de un iPhone viene de MapKit, de Apple. Te dibuja un río. No te dice dónde está el río. No hay ninguna llamada que devuelva el contorno del Han.

Lo que sí hace es tomar una foto de la zona que le indiques. Así que la app pide una, y luego la lee como leerías una lámina de pintar por números. El agua es ese único azul cielo. El bosque es más difícil, porque el verde bosque de Apple (233, 240, 225) está muy cerca de su gris de ciudad (249, 249, 244). Lo que los separa es pequeño y fiable. En el color de la ciudad, el rojo y el verde son el mismo número. En el bosque, el verde va una o dos muescas por delante. Mi nota de esa noche dice que, en un barrio sin agua, la proporción de píxeles equivocados fue cero.

La foto sale siempre de la versión clara del mapa, porque en la oscura todo es azul marino y no hay forma de separar el agua. No importa, porque la foto nunca llega a la pantalla. La app se queda con la forma y la pinta con su propia tinta pálida, una para el modo claro y otra para el oscuro.

## Un río con agujeros

Una forma calcada por color tiene agujeros allí donde se dibujó otra cosa encima. Los puentes cruzan el río en blanco. Los nombres y los números de las carreteras se sientan en medio.

![Un tramo de río antes y después del remiendo]({img}/bridge.png "Parte de la foto de arriba, ampliada. Mapa: Mapas de Apple.")

Para los huecos finos, la app hincha la forma unos píxeles y luego la encoge la misma cantidad. Un hueco más estrecho que eso se cierra al hincharse y no se vuelve a abrir. Las orillas regresan a donde estaban.

Para lo que quedaba, como un nombre flotando en mitad del río, usé el área. Cualquier mancha de no agua completamente rodeada de agua, y menor del 0,3% de la foto, se rellena. Una isla tan grande como Yeouido está muy por encima de esa línea y se queda.

Recuerda que ahí eché mano del área. Funcionó, y la volví a usar más adelante donde no funcionaba.

## La montaña que no estaba

Lo primero que falló fueron las colinas. Una montaña grande, de las de parque nacional, salía sin nada de bosque.

Mi primera idea fue que tenía que ver con lo lejos que la miras. El comentario al principio del archivo todavía lo dice: las montañas grandes solo se ponen verdes cuando te has alejado unos cuatro kilómetros.

La medición dijo otra cosa. Lo que lo decide es cuántos metros cubre cada píxel. Mi nota del 23 de agosto tiene los números: a 7 metros por píxel, el 0% de la montaña salía verde, y a partir de 14 metros por píxel, el 96%.

![Bukhansan fotografiada con tres niveles de detalle]({img}/hills.png "La misma prueba, repetida en un Mac en diciembre con la regla de color de la app. Mapa: Mapas de Apple.")

Mira de cerca una montaña grande y Apple le quita el verde. La zona es la misma en las tres fotos. Solo cambia el detalle.

Así que el agua y las colinas se fotografían por separado. El agua se toma con el zoom que tengas en ese momento. Las colinas se toman a propósito a 22 metros por píxel, sobre al menos cinco kilómetros. Una montaña es una forma grande y suave, y una foto gruesa no le quita nada. El borde salía escalonado, así que la app lo difumina unos píxeles. De todos modos, eso le sentaba mejor al papel.

## Cancelar una foto

Eso entró a las 12:52 de la noche. A las 2:10 hubo un segundo commit, porque alejar el mapa y volver a acercarlo enseguida cerraba la app.

Cuando cambia el zoom, la app necesita una foto nueva, y la petición anterior ya no sirve. Yo había hecho lo pulcro, que era cancelarla. Pero cancelar a medias una foto del mapa le quitaba la superficie de dibujo al sistema gráfico mientras todavía la estaba usando, y la app entera se caía con ella. Alejar y acercar deprisa es justo la manera de que llegue una petición nueva mientras la anterior aún se está dibujando.

El arreglo es menos pulcro. A todas las peticiones se las deja terminar. Cada una lleva un número, y cuando llega una tardía con un número viejo, su resultado se descarta.

## Patos en la autopista

En octubre añadí un segundo aspecto para el mapa, un estilo de libro ilustrado. Dentro de las formas de las colinas planta pequeños picos y árboles. En el agua dibuja olas y, de vez en cuando, un velero o un pato.

Menos de tres horas después de que entrara hubo un arreglo de un cierre inesperado. La app pide su foto del mapa a un píxel por punto. En un iPhone de verdad volvía a tres, así que había nueve veces más píxeles que leer, y la memoria de trabajo para una sola foto llegaba a cientos de megabytes. Deslizabas el mapa de un lado a otro y varias de esas corrían a la vez. Cuando el teléfono no podía dar esa memoria, la app se detenía en seco. El arreglo, de poco después de la medianoche del 16 de octubre, lee la foto al tamaño que se pidió y se ocupa de una cada vez.

El estilo nuevo había llegado además con una regla sobre las placas de las autopistas. Desde agosto, la prueba de color para el agua aceptaba cualquier azul entre 185 y 235 grados del círculo cromático. Una placa de autopista es un hexágono azul, y pasaba. En el estilo de tinta eso era una mancha pálida en el papel. En un estilo que le pone orilla y olas al agua, sería un estanque diminuto encima de una carretera.

Volví a echar mano del área. Cualquier mancha de agua sola en tierra, menor del 0,06% de la foto, se borraba. Escribí un comentario junto a ese número: también se irán los charcos del tamaño de una uña, pero a ese tamaño de todos modos no se leen en un mapa.

Dos días después, la lista de cambios tiene esta línea: los lagos que habían desaparecido se dibujan de nuevo, distinguidos por el color.

![La misma vista con las reglas de agosto, del 15 de octubre y del 17 de octubre]({img}/lake.png "El este de Seúl, 20 km de ancho, pasado por las tres versiones de la regla para este artículo. El naranja son placas y líneas de carretera azuladas. El rosa es agua real que borró la regla del área.")

Cuando pasé las tres versiones por una vista amplia del este de Seúl, la regla de agosto imprimió 14 placas de carretera como si fueran agua. La regla del área las quitó todas, junto con 37 trozos de agua real. Uno de ellos es el lago Seokchon, que tiene un parque de atracciones encima. En un mapa, una placa y un lago pequeño miden lo mismo. El lago es pequeño porque está lejos, y la placa tiene el tamaño que tiene porque alguien debe poder leerla.

Pero no son del mismo color. Había tenido esa información desde el principio y no la había mirado.

![Píxeles azules de la foto contados por tono]({img}/hue.png "Tonos medidos en la misma foto. El agua está en 197 grados y las placas en 217.")

El agua está en unos 197 grados. Las placas, en unos 217. El rango de agosto llegaba hasta 235 y se tragaba las dos. Ahora se detiene en 210. La regla del área sigue ahí, pero ha bajado a 12 píxeles, lo justo para atrapar el borde que deja una placa.

## Guardar lo calcado

El último cambio de esa semana tuvo que ver con el tiempo. Tomar una foto y leer unos cientos de miles de píxeles hacía que el papel se quedara vacío un rato cada vez que abrías la app, y que luego los ríos llegaran tarde. Pero la gente casi siempre abre el mapa en el barrio por el que camina siempre, y los ríos no se mueven.

Así que el 16 de octubre las formas calcadas empezaron a guardarse en el teléfono. Un día después, el mapa se cortó en cuadrados fijos, de modo que el mismo cuadrado es siempre el mismo archivo. Una forma guardada se usa durante un mes y luego se calca otra vez, por si han reconstruido una orilla. Si el teléfono necesita recuperar el espacio puede borrarlas todas, y la app vuelve a empezar.

![El mapa en la app, con un río tenue abajo y colinas detrás de los paseos]({img}/app.png "Una captura del App Store con paseos de muestra. El azul pálido de abajo y la bruma verde son las partes impresas.")

En el estilo de tinta, el predeterminado, el resultado se pasa por alto con facilidad, y así debe ser. El agua es una aguada pálida, y las colinas son todavía más tenues. Una colina es un sitio al que aún puedes ir a rellenarlo, así que no debería parecer terminado.

El mapa y el diario de [Buktu Buktu son gratis]({app}), ríos impresos incluidos. El estilo de libro ilustrado forma parte del plan de pago Plus. La foto del mapa de Apple de la que se calca todo esto sigue sin haberse mostrado nunca en la pantalla de nadie.
