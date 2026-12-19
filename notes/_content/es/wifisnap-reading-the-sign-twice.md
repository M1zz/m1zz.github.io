---
title: Leer dos veces un cartel de wifi
description: Traté la lectura de un cartel de wifi como un problema de letras y ajusté mi app para esperar inglés. Los carteles reales me enseñaron el coreano en el nombre, el código QR de al lado y un pulgar que no podía arrastrar.
---
El cartel de una cafetería coreana da el nombre del wifi como `KT_GIGA_3` seguido de un carácter coreano, la palabra que significa planta. Es la red de la tercera planta. Apúntale con un teléfono que tenga el inglés como idioma esperado, y el teléfono lee `KT_GIGA_3%`.

Parece un desliz pequeño. No lo es, porque el nombre de una red tiene que ser exacto. Tres por ciento es una red que no tiene nadie, y el teléfono la buscará para siempre.

Yo hago [MyFi]({app}). Le tomas una foto al cartel del wifi que hay en la pared, la app rellena por ti el nombre y la contraseña, y se conecta. En julio decidí que lo difícil era leer bien las letras, y pasé el resto del mes mejorando la app en eso. En agosto la probé con carteles reales y descubrí que el problema estaba casi siempre en otra parte.

## Un problema de letras

El razonamiento era este. Los nombres y las contraseñas de wifi se escriben casi siempre con letras latinas y números. Los rótulos que los rodean, como "contraseña", suelen estar en coreano. Así que la app debía leer el cartel esperando primero inglés, y al elegir qué trozo de texto es la contraseña, preferir con fuerza el que esté en letras latinas.

El 30 de julio hice las dos cosas. Al lector de texto le dije que probara el inglés antes que el coreano. Cada candidato a nombre o contraseña recibía 10 puntos extra si no tenía coreano, chino ni japonés. Eso era más que todo el rango del resto de la puntuación de contraseñas, así que un valor con aspecto de inglés ganaría siempre.

El mismo día arreglé un filtro que estaba tirando nombres buenos. Su misión era quitar los adornos, palabras como "WiFi" y "guest" que los carteles imprimen alrededor del valor real. Eliminaba cualquier texto que contuviera una de esas palabras. Así que `MOMO_GUEST` y `KT_WiFi` se trataban como adorno y se borraban enteros. Ahora el filtro quita la palabra de adorno y mira lo que queda.

También añadí una forma de corregir a mano. Cada trozo de texto que leía la app se convertía en una pequeña ficha debajo de las casillas de nombre y contraseña, y podías arrastrar una ficha a una casilla.

Todo eso iba de letras. Nada de ello se había probado con el cartel de una cafetería real.

## Carteles reales

El 17 de agosto tenía fotos de carteles reales que me habían enviado, y las pasé por la app. Había tres cosas mal, y las reglas de letras no eran una de ellas.

La primera era el orden de idiomas que yo había elegido. El lector del iPhone trata cada línea de texto con un solo modelo de idioma a la vez, y el orden que le das decide cuál utiliza. Pon primero el inglés y ese nombre de la tercera planta se lee como inglés, y el carácter coreano del final sale como un símbolo. Poner primero el coreano lo arregla, pero de vez en cuando empeora una línea que es solo inglés.

No se podía descartar ninguno de los dos órdenes sin perder algunos carteles. Así que la app lee cada foto dos veces, una en cada orden, empareja las líneas que están en el mismo lugar y, de cada pareja, se queda con la que tenga mayor proporción de letras y números de verdad. Las líneas mal leídas tienden a convertirse en un montón de símbolos, así que esa proporción es una buena señal de qué lectura está mal. Con las fotos que tenía, el inglés primero acertó 8 de 13 líneas y la lectura combinada, 10.

Esas fotos siguen siendo privadas, así que para mostrarlo aquí hice cinco carteles míos y los pasé por las mismas llamadas de lectura en mi Mac.

![Cinco carteles hechos para este artículo]({img}/signs.png "Compuestos, y un poco inclinados y desenfocados para que parezcan una foto. No son carteles de cafeterías reales.")

![Cada línea de esos carteles, leída con el coreano primero, con el inglés primero y con los dos]({img}/lines.png "Resultados reales de las mismas llamadas de lectura que hace la app, ejecutadas en un Mac. El verde coincide exactamente con lo impreso.")

Con el inglés primero, todas las palabras coreanas de mis carteles se deshicieron, incluidos los rótulos que le dicen a la app cuál es la contraseña. Acertó por completo 3 de 11 líneas. El coreano primero y la versión combinada acertaron 9 cada uno.

Pero mira la segunda fila. En ese cartel, incluso el coreano primero leyó el último carácter como otra letra coreana. Combinar dos lecturas hace que la app elija mejor entre ellas. No puede crear una respuesta correcta que ninguna de las dos vio. Por eso importa el resto de esta historia.

## La respuesta impresa al lado

Lo segundo era casi gracioso. Algunos de esos carteles tenían un código QR impreso al lado del texto. Un código QR de wifi contiene el nombre y la contraseña exactos, escritos con precisión, sin nada que adivinar.

Mi app pasaba de largo e intentaba leer las letras.

Ahora busca un código QR de wifi en la foto antes de leer ningún texto. Si hay uno, esa es la respuesta, y el lector de texto no llega a ejecutarse.

## Cinco formas de escribir un rótulo

Lo tercero era la parte de la app que decide qué palabras son el nombre y cuáles la contraseña. La gente escribe los carteles como quiere, y los carteles usaban formas que yo no había previsto. Un rótulo coreano podía estar partido en dos palabras. El rótulo podía estar en mitad de una línea, sin nada alrededor, como en `CAFE_MOMO PW 1234`. Una partícula coreana podía ir pegada al final, de modo que el cartel dice el equivalente de "la contraseña es". El rótulo podía ir después del valor, entre paréntesis. O el nombre podía estar dentro de una frase, como "elige CAFE_MOMO en Ajustes".

![Cinco líneas de carteles, leídas por el analizador antes del 17 de agosto y ahora]({img}/parser.png "Las dos versiones del analizador, compiladas tal como eran y ejecutadas con las mismas líneas.")

El arreglo trataba sobre todo de dónde mirar. Ahora la app compara los rótulos con una copia de la línea sin espacios, así que un rótulo partido en dos también cuenta. Sigue usando la línea original para saber dónde termina una palabra y empieza la siguiente. En octubre el analizador recibió sus propias pruebas unitarias para las formas habituales de colocar un rótulo, así que esas ya no pueden romperse otra vez en silencio.

## Un pulgar no es un ratón

Ese mismo día descubrí que la herramienta de corrección a mano no servía casi para nada.

Las fichas solo se podían arrastrar. Estaban dentro de una tarjeta que se desplaza. Levantar una ficha pequeña dentro de una tarjeta que se desplaza, con el pulgar de la mano que sostiene el teléfono, es algo que se consigue a duras penas con el teléfono apoyado en una mesa. Casi siempre lo que se desplaza es la tarjeta, y la ficha vuelve a su sitio.

![Arrastrar una ficha y tocarla]({img}/tap.gif "Una ilustración de las dos formas de colocar una ficha, no una grabación de pantalla.")

Ahora un toque pone la ficha en la primera casilla vacía. Si las dos casillas están llenas, o si quieres elegir, mantienes pulsada la ficha y escoges adónde va. Quienes usan VoiceOver tienen esa misma elección como una acción, sin arrastrar nada.

## Desde entonces

En noviembre la app recibió un modo en vivo que lee el cartel mientras apuntas la cámara, para que no tengas que tomar antes una foto. También puedes elegir palabras directamente de la foto pasando el dedo por encima, para las veces en que la app eligió las que no eran. Y cuando una contraseña puede contener letras que se parecen, como un cero y una O mayúscula, la app te ofrece las otras versiones para probar.

Lo que saco de agosto es más estrecho de lo que suena. Tenía una teoría sobre qué hacía difíciles los carteles, y escribí mucho código bueno para esa teoría antes de mirar un cartel. Las fotos tenían tres problemas que mi teoría no incluía. Uno de ellos era un código QR, que no necesita lectura alguna.

![MyFi hoy: leer un cartel y un código QR para compartir]({img}/app.png "La app de hoy, con redes de ejemplo.")

[MyFi se descarga gratis]({app}). Si el cartel que tienes delante lleva un código QR, tómale una foto al cartel entero y la app usará el código.
