---
title: El mapa que no quería soltar
description: La gente cerraba mi mapa de restaurantes y él seguía trabajando a sus espaldas hasta que iOS lo mataba. Los pines que estaba contando ya estaban en el mapa.
---
Cuando cierras una app, iOS le da unos cinco segundos para recoger sus cosas. A la mayoría le basta con una parte mínima de ese tiempo. Si alguna sigue ocupada cuando se acaba, el sistema la detiene a la fuerza y guarda un informe de fallo.

Es un tipo de fallo extraño, porque puede que nunca lo veas. Ya te has ido. En noviembre yo tenía un montoncito de esos informes, y en todos mi app aparecía haciendo lo mismo en sus últimos cinco segundos. Estaba comparando pines en un mapa.

La app es [Insaeng Matjip]({app}), que en coreano significa «el mejor restaurante de tu vida». Llevas un mapa de los sitios donde has comido, les pones un sello cada vez que vuelves y apuntas a qué sabían. El mapa es su corazón. También era la parte que no sabía dejar de trabajar.

## Un pin para cada sitio de la ciudad

Los pines de esos informes no eran los que la gente había guardado. Pertenecían a una capa que añadí en el segundo día de la app, el 24 de noviembre de 2025.

Quería que el mapa mostrara lo que tenías alrededor, para que pudieras tocar un restaurante y añadirlo. Cada vez que movías el mapa y este se detenía, la app buscaba en Apple Maps la zona que había en pantalla. Y no buscaba una sola vez. Usaba quince palabras: restaurante, cafetería, bar, panadería, pizza, fideos, sushi y así sucesivamente. Todo lo que volvía recibía un pin redondo y blanco que había dibujado yo mismo.

Cuando seguías adelante, la tanda siguiente se sumaba a la anterior. No se quitaba nada.

Durante casi un año esto apenas importó. La app empezó buscando en un servicio de mapas coreano, y los pines de Apple solo aparecían si cambiabas a ellos desde un menú. Luego, en la madrugada del 25 de noviembre de este año, arreglé un problema de verdad. A alguien que miraba Berlín le salían sitios de Corea. Desde ese día la app eligió su fuente según dónde estuviera el mapa: el servicio coreano dentro de Corea, Apple en todo lo demás.

Era el arreglo correcto. También encendió mi vieja capa de pines para todos los que estaban fuera de Corea.

## El primer límite fue por el motivo equivocado

Esa misma mañana repasé toda la app buscando sitios donde pudiera fallar. Aún no podía leer los informes de fallos, así que trabajaba solo a partir del código, y lo dejé escrito en el commit.

El montón creciente de pines era fácil de ver. Decidí que acabaría usando demasiada memoria y puse un límite: conservar los 400 más recientes.

![Moviéndose por una ciudad inventada, con los pines propios de la app y sin ellos]({img}/pile.gif "Una ciudad inventada con 1700 sitios al azar, pasada por la regla antigua de la app. El marco negro es lo que hay en pantalla.")

Lo raro de ese número se ve cuando se dibuja. Un límite de 400 impide que el montón siga creciendo. Aun así deja que la app cargue con cientos de pines de calles de las que te fuiste hace rato, y el marco del dibujo nunca necesita más que una fracción de ellos.

Pero el problema no era la memoria. Los informes me lo dijeron dos días después.

## Cinco segundos comparando

Cuando pude leerlos, dejaban claro adónde se iba el tiempo. Un mapa en este tipo de app no se limita a guardar sus pines. Cada vez que cambia cualquier cosa en la pantalla, vuelve a recorrer los pines y comprueba cuáles son nuevos, cuáles han desaparecido y cuáles se han movido. Deslizas el mapa, comprueba. Abres un panel, comprueba. Escribes en el cuadro de búsqueda, comprueba.

Con diez pines no lo notarías nunca. Con cientos, cada uno un dibujito con su sombra, una comprobación tarda lo bastante como para notarse. Y todo eso ocurre en la única línea de trabajo que también tiene que responder cuando iOS dice que es hora de cerrar.

![iOS concede cinco segundos y la app los usó todos]({img}/five-seconds.png "Los informes sitúan a la app entre 5,0 y 5,4 segundos de trabajo, todo dedicado a los pines.")

Así que la app no estaba bloqueada, ni se había quedado sin memoria. Estaba haciendo exactamente lo que le había pedido, para restaurantes que ya nadie miraba, y necesitaba más tiempo del que le quedaba.

También había un par de informes más leves, en los que la app se había quedado congelada alrededor de un segundo y luego se había recuperado. Uno de ellos apuntaba justo a la línea que dibuja mi pin redondo y blanco.

## El mismo restaurante, dibujado dos veces

Lo obvio era poner un límite más pequeño. Doscientos, quizá, o cien.

Un cambio del día anterior lo había vuelto inútil. Habían llegado dos mensajes que pedían una forma más rápida de guardar sitios desde el mapa. Uno preguntaba, más o menos, por qué no se podía tocar sin más el restaurante que ya estaba ahí. El mapa de Apple tiene sus propias marcas pequeñas para restaurantes y cafeterías, y en mi app no hacían nada cuando las tocabas. Solo funcionaban mis pines. Así que el 26 de noviembre hice que las marcas de Apple se pudieran tocar. Tocas una y te salen el nombre, la dirección y el teléfono, listos para guardar.

![Lo que hacían mis pines y lo que hacían las marcas de Apple]({img}/twice.png "La última fila hace todo lo que hace la primera, y la app no tiene nada que mantener.")

Eso dejaba en el mapa dos capas que mostraban los mismos restaurantes y abrían el mismo panel. Una la dibujaba Apple, que lo hace muy bien. La otra la dibujaba yo, y estaba haciendo fallar la app.

Habían estado una encima de la otra desde el primer día. Yo había activado las dos en el mismo cambio, en noviembre de 2025. Durante un año la única razón para conservar la mía fue que las de Apple no se podían tocar, y desde la tarde anterior esa razón ya no existía.

Quité la capa un poco antes de la una de la madrugada del 27 de noviembre. Las quince búsquedas, el límite, el pin y sus seis colores se fueron con ella. El mapa se veía más o menos igual después, porque Apple había estado mostrando esos sitios todo el tiempo.

## Buscando a sus parientes

Un día después repasé el resto de los informes. Todos contaban la misma historia, y todos venían de versiones que aún tenían la capa. Así que la causa había desaparecido. La costumbre que había detrás, no.

En Corea, el botón de restaurantes cercanos traía hasta 30 sitios del servicio coreano, y cada pulsación añadía 30 más a los que ya había. Era el mismo error con una mecha más lenta. Ahora una pulsación sustituye la tanda anterior.

Luego venían los restaurantes que has guardado. Tres días antes había añadido una forma de traer de una vez tus sitios guardados en Google Maps, y eso pueden ser varios cientos. A cada uno le tocaría un pin. Ahí los pines son la razón de ser, así que no podía quitarlos sin más. Ahora el mapa pone 150 como máximo, empezando por los más cercanos a donde estás mirando, y vuelve a elegir cuando te mueves.

![Los 150 más cercanos de 600 sitios guardados, en dos partes de un mapa]({img}/nearest.png "600 puntos al azar pasados por la regla de la app. La cruz es el centro de la pantalla. Los grises no tienen pin en ese momento, pero siguen en tu lista.")

Si tienes menos de 150 sitios, no cambia nada. Si tienes más, solo te faltan pines de sitios que quedan lejos de donde estás mirando.

El 5 de diciembre incluso recuperé una capa de sitios cercanos fuera de Corea, porque allí el botón movía el mapa y no mostraba nada nuevo. Esta vez espera a que lo pulses, busca una sola vez en un radio de un kilómetro y se detiene en 40.

![Cuántos pines podía alcanzar cada tipo antes y después]({img}/limits.png "Ahora cada tipo de pin tiene un techo, y nada se acumula mientras mueves el mapa.")

Volví a comprobarlo el 7 de diciembre. Los fallos del mapa eran todos de las versiones antiguas. Había aparecido un informe más reciente, y en ese la app estaba parada, sin hacer nada.

## Lo que el mapa dibuja por su cuenta

Había tratado el mapa como una hoja en blanco que yo tenía que llenar. Nunca estuvo en blanco. Los sitios estaban impresos en él antes de que yo llegara, y lo que le faltaba era una manera de tocarlos.

Así que ahora la app dibuja solo lo que Apple no puede saber. Es decir, un sello con el número de veces que has ido, una estrella dorada para los sitios que más te gustan, un marcador en los que todavía no has visitado.

![El mapa con sellos, y el mapa de sabores]({img}/app.png "Restaurantes de ejemplo en el mapa a principios de diciembre. Las marcas naranjas pequeñas son de Apple. Los sellos son de la app.")

[Insaeng Matjip es gratis]({app}) para tus primeros 30 restaurantes, y el mapa forma parte de eso. Muévelo todo lo que quieras. Ahora, cuando lo cierras, se cierra.
