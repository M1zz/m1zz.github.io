---
title: Un día en la pantalla de elegir
description: Cuando le quité el marco de la perforadora a mi cámara de stickers, hizo falta una pantalla que preguntara qué quieres conservar. La cambié doce veces en 23 horas.
---
Pon el dedo sobre una foto y dibuja un círculo. ¿Dónde termina el círculo? No donde empezó. El dedo se queda un poco corto, o se pasa un poco, o cae unos milímetros a un lado. Un teléfono que espere a que los dos extremos se junten exactamente esperará para siempre.

Mi app tenía que decidir cuánto es lo bastante cerca. Esa decisión es una de las doce que tomé sobre la misma pantalla entre las diez de la noche del 20 de noviembre y las nueve de la noche siguiente.

Hago [Punching]({app}), una cámara que recorta stickers de lo que ve. Hasta el 20 de noviembre apuntabas con una ventanita en medio de la pantalla, y lo que hubiera dentro se convertía en el sticker. Esa noche quité la ventana. Tomas la escena completa, y después la app te muestra lo que encontró y te pregunta cuáles quieres. Esto trata de esa pantalla que pregunta, y del día que tardó en asentarse.

## Doce versiones en 23 horas

Estos son todos los cambios de la pantalla de elegir en esas 23 horas, según los commits.

![Doce cambios en la pantalla de elegir entre la noche del 20 de noviembre y la noche del 21]({img}/day.png "Los puntos de color son las dos cosas que dieron la vuelta: qué se ilumina y cómo dibujas.")

La mayoría añadió algo pequeño. Una marca verde en lo que has elegido. Una papelera a la que arrastrar las sugerencias. Una forma de elegir a qué libro de stickers van, justo al lado del botón de añadir. Dos cosas no se fueron sumando así. Fueron en una dirección y luego volvieron, y de ellas trata esto.

## Qué se ilumina

Cuando se abre la pantalla, la foto está atenuada y algunas partes brillan. La pregunta es qué partes.

A las 23:54 de la primera noche, solo brillaba lo que habías elegido. El sticker elegido aparecía además en grande en el centro de la pantalla, con su forma recortada real, para que vieras exactamente lo que ibas a obtener.

Dos horas después, a la 01:56, las dos cosas habían desaparecido. El commit dice que la imagen grande del centro tapaba la foto. Con ella fuera, brillaba cada objeto que la app había encontrado, y el que habías elegido tenía un borde luminoso.

A las 20:35 de esa noche volvió a lo anterior. Todo lo que no has marcado vuelve a estar oscuro. Solo brilla lo elegido.

![La misma escena iluminada de tres maneras: solo el objeto elegido, todo lo encontrado y el objeto elegido brillante con contornos en el resto]({img}/light.png "Un dibujo de las tres reglas. En la app, la atenuación es una capa negra al 60% sobre la foto.")

Los commits registran qué cambió y no por qué. Pero el orden de los commits muestra algo. Entre la segunda versión y la tercera, a las 15:44, yo había añadido un fino contorno blanco alrededor de todo lo que la app había reconocido. El commit dice que estaba ahí para mostrar hasta dónde llegaba cada cosa que se podía tocar. Con los contornos haciendo ese trabajo, el brillo no tenía que hacerlo. Podía volver a significar una sola cosa: esto lo elegiste tú.

Antes de los contornos, una foto oscura no te decía nada de lo que podías tocar, así que todo tenía que brillar. Después de los contornos, una foto brillante no te decía nada de lo que habías elegido. La tercera versión le da a cada uno de esos trabajos su propia marca.

## El botón que añadí y quité

La app no siempre encuentra lo que quieres. Quizá encontró al perro y tú quieres la pelota del perro. Así que a las 22:42 de la primera noche había un botón llamado Draw (dibujar). Lo pulsabas, rodeabas algo con el dedo y esa forma se convertía en un sticker.

El corte seguía tu dedo al pie de la letra. Si dibujabas un círculo holgado alrededor de una taza, obtenías un sticker redondo con una taza dentro y un anillo de mesa alrededor.

Dos horas después, a las 00:43, cambié lo que pasa con una forma dibujada. Ahora la app busca un objeto dentro de tu trazo, usando el mismo mapa de objetos que usaba para iluminar las cosas. Lo que conserva depende de cuánto del objeto hayas abarcado.

![Cuatro trazos cerrados sobre el mapa de prueba y lo que conserva cada uno]({img}/inside.png "Son los cuatro casos de las pruebas de la app, pasados por las mismas reglas. El naranja es el trazo, el verde oscuro es el sticker.")

Si la mayor parte de un objeto está dentro de tu trazo, más del 60%, te llevas el objeto entero, incluso el trozo que se le escapó a tu dedo. Si rodeaste mucho fondo, el fondo se descarta. Si solo rodeaste una parte de algo, te llevas esa parte, cortada por el borde del propio objeto donde lo hay y por tu línea donde no. Y si no hay nada dentro, vuelve a la forma antigua y corta lo que dibujaste.

Eso hizo que dibujar fuera lo bastante indulgente como para dejar de ser un modo. Treinta y cinco minutos después, a la 01:18, el botón Draw ya no estaba.

## Cuándo una línea es un trazo cerrado

Sin botón, la app tiene que averiguar qué quiere decir tu dedo. Sobre una foto puedes tocar, puedes deslizar o puedes rodear algo. Todo eso empieza como un dedo que toca el cristal.

La regla en la que me quedé es corta. Un toque rápido elige el objeto bajo tu dedo. Una línea solo cuenta como trazo cerrado si mide al menos 36 puntos de ancho y 36 de alto, y su final vuelve cerca de su principio. "Cerca" significa a 44 puntos o menos, o a un tercio más o menos del lado corto del trazo si eso es más. Todo lo demás se descarta.

Mientras dibujas, la línea te muestra de qué lado de esa regla estás.

![Un dedo dibuja un círculo que pasa de blanco discontinuo a amarillo continuo al cerrarse, y luego se descartan un deslizamiento recto y un semicírculo]({img}/loop.gif "La regla de la app, ejecutada con trazos dibujados. La línea se vuelve continua cuando los extremos están lo bastante cerca.")

Es blanca y discontinua hasta que el final se acerca a donde empezaste. Entonces se vuelve amarilla y continua, lo que significa que, si levantas el dedo ahora, esto es una forma. En el círculo que usan las pruebas, de 160 puntos de ancho, eso ocurre cuando aún falta más o menos la última novena parte. Las pruebas comprueban cuatro casos: un círculo completo cuenta, 330 grados cuentan, 200 grados no, y una línea recta tampoco. Una quinta prueba dice que un círculo muy pequeño no es un trazo cerrado en absoluto, porque quien dibuja tan pequeño intentaba tocar.

## Mostrarlo una vez

Una regla así tiene un problema. Nadie sabe que existe. Antes la pantalla tenía un botón con una palabra. Ahora no tenía nada.

A las 15:44 la indicación de arriba se reescribió para decirlo claramente: toca algo que esté iluminado, o rodea lo que quieras con el dedo. Y si nunca has dibujado un trazo que funcionara, una manita aparece durante unos segundos en la parte más vacía de tu foto y dibuja allí un círculo de puntos. La app mira ocho sitios posibles y elige el que tiene menos objetos encontrados debajo, para que la mano no dibuje encima de lo que viniste a fotografiar.

La primera vez que cierras un trazo tú, se detiene. No vuelve.

## La tarjeta que lo tapaba todo

Ese día desapareció una cosa más, y era más antigua que la pantalla de elegir. Desde junio, una tarjeta salía por encima de todo para mostrarte el sticker que acababas de hacer.

A las 15:17 también se fue. Ahora, cuando pulsas añadir, cada sticker que marcaste salta y vuela al libro, uno tras otro, y nada tapa la pantalla.

![La pantalla de elegir en la app de hoy, con dos stickers elegidos]({img}/pick.png "De las capturas de la tienda de la app. La foto es de ejemplo.")

## Lo que no he comprobado

Las pruebas pasaron de 100 a 118 y a 130 en esos dos días, y cubren las reglas de este artículo. No cubren a una persona con prisa.

Mi lista de pendientes todavía tiene líneas abiertas de esa noche. ¿Elige bien el dibujo cuando dibujas sin cuidado? ¿Tiene el pincel el grosor adecuado cuando borras un borde? Son preguntas para un dedo sobre un teléfono de verdad, y aún no las he marcado. Las reglas de arriba son lo que hace la app. Cómo se siente sigue en la lista.

Si quieres ver cómo la manita dibuja su círculo, abre [Punching]({app}), toma una foto con unas cuantas cosas y espera un momento antes de tocar la pantalla. Seguirá apareciendo hasta que dibujes un trazo cerrado tuyo.
