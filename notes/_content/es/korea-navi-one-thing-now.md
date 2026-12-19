---
title: Borré el viaje entero y me quedé con la siguiente estación
description: Mi guía del metro de Seúl mostraba un viaje en diez recuadros. Una tarde lo reduje a un solo bloque, y entonces descubrí en qué no podía equivocarse ese bloque.
---
A las 5:35 de la tarde del 26 de mayo, mi app de metro te mostraba un viaje de Seoul Station a Gangnam en diez recuadros. A las 9:59 el mismo viaje era un recuadro y un botón.

En esas cuatro horas no había cambiado nada de la ruta. Línea 4 hasta Sadang, transbordo, línea 2 hasta Gangnam. Yo solo había dejado de mostrar la mayor parte.

![La pantalla de guía en cuatro momentos de una misma tarde, de una lista de diez recuadros a un solo bloque]({img}/evening.gif "Redibujada a partir del código tal como estaba en cada uno de los cuatro guardados de esa tarde. Entonces los textos estaban en japonés y aquí están traducidos.")

[Korea Navi]({app}) es una guía para iPhone del metro de Corea, pensada para quien está de visita. La había empezado el día anterior, el 25 de mayo, para turistas japoneses en Seúl. Busca la ruta, como cualquier app de metro. La parte que me importaba viene después, cuando estás en un andén con un tren a cada lado y los nombres de las estaciones en un alfabeto que no sabes leer.

## Diez recuadros

La primera guía era una lista, porque un viaje es una lista. Toma este tren. Aquí es donde está ese tren ahora mismo. La próxima parada será esta. Cambia aquí. Toma aquel tren, y así hacia abajo hasta un botón gris al final para cuando hubieras llegado.

Todo era correcto, y en un andén casi todo habla de más tarde. El transbordo en Sadang queda a siete paradas. El segundo tren es un problema para otro andén. Lo que necesitas está en el primer recuadro o en los dos primeros, y tiene el mismo aspecto que los otros ocho.

Mi primera idea fue dejarte despejar la lista sobre la marcha. Deslizarías un trayecto para quitarlo en cuanto estuvieras a bordo. Duró un guardado. Una lista que se desplaza arriba y abajo tiene su propia opinión sobre lo que significa un dedo que se mueve sobre ella, y el desplazamiento ganó todas las veces. El siguiente guardado cambió el gesto por un pequeño botón de «a bordo» en cada trayecto.

A las 9:13 añadí una barra en la parte inferior que decía qué hacer en ese momento: toca cuando estés en el tren, y vuelve a tocar cuando te bajes. El trayecto actual seguía brillante y los demás se atenuaban.

Así que ahora la pantalla tenía una barra que te decía la única cosa que debías hacer, colocada debajo de una lista con todo lo demás.

## Un tren, un bloque

Veinticinco minutos después la lista había desaparecido. La nota que dejé con ese cambio dice que la pantalla ya solo muestra lo que hay que hacer ahora mismo. Los trayectos terminados desaparecían, y los que quedaban por delante ni se dibujaban. Con ella se fueron unas 480 líneas de código que dibujaban la lista.

Esa versión contaba pasos. Dos trenes eran cuatro pasos: esperar el primero, ir en él, esperar el segundo, ir en ese. Arriba había una filita de cuatro rayas para mostrar por dónde ibas.

Desapareció 21 minutos más tarde. En un andén no piensas en pasos. Piensas en trenes. Así que un viaje con un transbordo pasó a ser dos bloques, uno por tren, y cambiar de línea dejó de ser un paso aparte. Es simplemente donde el primer bloque te dice que te bajes.

El viaje entero sí volvió, diez días después, en otro sitio. El 5 de junio añadí una pantalla entre elegir el destino y empezar: las dos estaciones, las líneas, dónde cambias, cuántas paradas. La lees una vez, antes de salir, cuando tienes tiempo de leer. Luego pulsas empezar y se quita de en medio.

## Un tren que no existe

Con un solo bloque en la pantalla, todo lo que hay en él se cree. El mío empezaba por el tren que había que buscar, en las letras más grandes: línea 4, el tren con destino a Oido. Eso es lo que pone el cartel del andén, así que comparas los dos y subes.

Luego cambias en Sadang, y el segundo bloque dice que busques el tren de la línea 2 con destino a Gangnam.

No lo hay. La línea 2 es un círculo. Sus trenes no terminan en ninguna parte, y los carteles dicen circular interior o circular exterior. Mi código averiguaba el sentido preguntando dónde acaba el tren, y en un círculo se rendía y usaba la estación en la que te bajas.

![Lo que la app decía a los viajeros que buscaran en dos trayectos de la línea 2, antes y después del 28 de mayo]({img}/loop.png "Ejecuté el código de rutas de cada uno de esos días con los mismos dos viajes.")

En la lista de diez recuadros era una etiqueta rara entre muchas. Como titular del único bloque de la pantalla, manda a alguien andén arriba y andén abajo buscando una palabra que no está en ningún cartel. Lo arreglé el 28 de mayo, el cuarto día, para que en la línea circular diga en qué sentido gira.

La segunda línea de ese bloque había estado bien todo el tiempo. Próxima parada, Bangbae. Se llame como se llame un tren, solo puede ir a una estación siguiente, y la pantalla de dentro del vagón la muestra en cuanto arrancas.

## La palabra más grande

Ya había empezado a fiarme más de la próxima parada que del nombre del tren. Hacia la una de la madrugada del 27 de mayo la convertí en lo principal del bloque.

Hasta entonces había sido una fila pequeña: dónde estás, una flecha, la estación siguiente. La estación iba escrita en grande en japonés, puesto que la app estaba en japonés, con el coreano debajo en letras grises diminutas. Eso es justo al revés. La pantalla del tren está en hangul. Quien viene de visita compara formas, y yo había impreso las formas que necesita al tamaño de una nota al pie.

![La tarjeta de próxima parada en tres momentos, con el nombre en coreano creciendo de 12 puntos a 44 y quedándose en 32]({img}/hangul.png "Los tamaños de letra salen del código. Las tarjetas están dibujadas a escala entre sí, no copiadas de la pantalla.")

Así que el coreano subió a 44 puntos, el texto más grande de la pantalla, y la lectura en tu propio idioma pasó debajo como ayuda. Cuarenta minutos después había vuelto a encoger la tarjeta, porque ahora llenaba la pantalla y venía con dos frases de consejo que nadie iba a leer en un andén. El consejo se convirtió en una sugerencia que aparece una sola vez. El orden se quedó: el hangul primero y en grande, tu idioma después y en pequeño. Hoy son 32 puntos.

## Cuando se cierran las puertas

En cuanto tocas que ya estás a bordo, el bloque tiene otro trabajo. El tren que había que buscar ya no importa. Lo que importa es dónde te bajas, y cuánto falta.

Esa misma noche el bloque aprendió a cambiar con la distancia. Cuando falta mucho, la estación donde te bajas está ahí, tranquila, en gris. Con tres paradas por delante se pone naranja y dice que te prepares. A una parada es roja, y cuando llegas es verde y grande.

![La tarjeta para bajarse a cuatro distancias de la estación]({img}/countdown.png "La regla es del 27 de mayo. Los colores, las palabras y los tamaños son los de hoy.")

Una pantalla tan segura de sí misma tiene un riesgo, y lo encontré en junio. La app cuenta las paradas en parte con el reloj y con la sensación que tiene el propio teléfono de que el tren se mueve, y puede adelantarse al tren. Si lo hace, un gran «próxima parada» en rojo es la manera de que alguien acabe en el andén equivocado una estación antes. Desde el 19 de junio la versión llamativa solo salta cuando la posición la ha confirmado algo ajeno a la cuenta del propio teléfono, como los datos de trenes en tiempo real de la ciudad, el GPS o el anuncio dentro del vagón. Cuando no es así, la tarjeta dice que compruebes el nombre de la estación antes de bajarte.

## Que siga siendo uno

El archivo que dibuja esta pantalla tenía 1389 líneas la noche en que borré la lista.

![La longitud del código de la pantalla de guía en cinco momentos, de 1389 líneas a 4570]({img}/size.png "Recuento de líneas de un solo archivo. También contiene la búsqueda de estaciones y la pantalla de ruta, así que léelo como una tendencia.")

Todo lo que se ha añadido desde entonces ha querido un sitio en ese bloque. Una cámara que lee el cartel por ti. Una pista para quien va con equipaje. El nombre del tren salió el 19 de junio, cuando decidí que era más seguro mostrar el sentido de tu propia parada, y volvió el 22 de junio como una línea pequeña arriba, para que puedas compararlo con el cartel del andén.

Así que borrar resultó ser una tarea que vuelve cada cierto tiempo. El 29 de noviembre repasé las pantallas con una sola regla: una pantalla dice cada cosa una vez. Del dibujo de progreso salió un título que repetía el destino. Los nombres en coreano que aparecían dos veces seguidas perdieron la segunda copia.

![La pantalla de ruta, el bloque antes de subir y el bloque dentro del tren]({img}/app.png "De las imágenes del App Store, tomadas en octubre. Desde entonces se han movido algunos textos.")

Las rutas, el sentido que hay que tomar y la comprobación con la cámara son gratis en [Korea Navi]({app}). Los avisos para bajarte son gratis en tus tres primeros viajes y después se pagan una sola vez. La pantalla de ruta sigue mostrando el viaje entero, cada transbordo y cada número de paradas. Está ahí antes de que pulses empezar, que es el último momento en que tendrás tiempo de leerla.
