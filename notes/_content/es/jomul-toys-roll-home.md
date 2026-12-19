---
title: Gira el teléfono y los juguetes ruedan de vuelta a casa
description: En mi aldea de juguetes para niños pequeños, nada salta cuando la pantalla gira. Las cosas caen, ruedan y se asientan. Hacerlas rodar fue la parte fácil.
---
Pon un castillo de juguete en una bandeja e inclina la bandeja hasta dejarla de lado. El castillo no aparece, derecho, en un sitio mejor. Se cae y resbala.

Las pantallas hacen lo otro. Giras el teléfono, la imagen da la vuelta, y todo está ya de pie donde le corresponde.

[Jomul Jomul]({app}) es una aldea de juguetes de madera para niños pequeños. Tocas una casa y entras, golpeas un tambor, das de comer a un conejo. Cuando giras el teléfono ahí, las casas se quedan por un momento donde estaban en tu mano, tumbadas de lado. Luego caen, ruedan por la pantalla y se ponen de pie en sus nuevos sitios.

![Un teléfono se pone de lado y los juguetes ruedan a sus nuevos sitios]({img}/roll.gif "Un dibujo, con formas sencillas en lugar de los juguetes reales. Los sitios, la espera y la rodadura usan los números de la propia app.")

Dura poco más de un segundo. Empecé la tarde del 8 de diciembre y lo tenía funcionando en todas partes a la tarde siguiente, y la mayor parte de esas horas se fue en cosas que no salen en ese dibujo.

## Dos mapas de la misma aldea

El primer commit es del 5 de diciembre. Desde el principio la aldea principal tuvo dos mapas, uno para el teléfono en vertical y otro para el teléfono de lado. En vertical, el castillo está en una colina con todo lo demás por debajo. De lado no hay sitio para eso, así que el castillo va en el centro y las casas se reparten a lo largo de la parte de abajo.

Así que cada casa tiene dos direcciones. Girar el teléfono significa ir de una a otra, y la única pregunta es qué ves entre medias.

Hasta el 8 de diciembre no veías nada entre medias. Después, quise que la respuesta fuera lo que haría una cosa de verdad en una bandeja de verdad.

## ¿Dónde estaba hace un momento?

Un juguete que rueda necesita un sitio desde el que rodar, y eso resultó ser una pregunta en serio. La gelatina roja vive cerca de la esquina inferior izquierda de la pantalla en vertical. Cuando giras el teléfono, debería seguir bajo el mismo trozo de cristal, junto al mismo dedo.

La pantalla no lo ve así. Su idea de «a lo ancho» y «hacia abajo» acaba de cambiar. El mismo punto del cristal tiene una dirección completamente distinta.

![La gelatina antes del giro, justo después y ya en casa]({img}/hand.png "Números del iPhone más grande, girado hacia la izquierda.")

Así que, antes de que un juguete se mueva lo más mínimo, la app calcula hacia atrás. Toma la dirección antigua, deshace el giro y averigua cómo llama la pantalla nueva a ese punto. Pone ahí el juguete, tumbado de lado, porque así se ve cuando el mundo se ha inclinado y el juguete todavía no se ha enterado.

Para ti, nada se ha movido. Por lo que a la app respecta, ha llevado el juguete de una punta a otra de la habitación.

## Cuántas vueltas dar

Desde ahí tiene que llegar a casa. El movimiento lateral y el movimiento hacia abajo se hacen por separado. El lateral es una rodadura suave. Hacia abajo es un muelle, así que aterriza y rebota.

La rodadura tiene que encajar con la distancia o parece que patina. Una pelota que recorre una distancia igual a su contorno ha dado exactamente una vuelta. La gelatina tiene que recorrer 497 puntos, y su contorno mide 495, así que da una vuelta y aterriza boca arriba.

La mayoría de las cosas no tiene tanta suerte. El quiosco de música necesitaría unas seis décimas de vuelta, y un quiosco que se para tras seis décimas de vuelta está boca abajo. Todo tiene que acabar de pie, así que la app redondea a vueltas enteras.

![Cuánto giraría cada juguete y cuántas vueltas enteras da]({img}/turns.png "Calculado con la fórmula de la app para el mismo giro de arriba. Cero vueltas sigue significando levantarse desde la posición tumbada.")

Debo reconocer que no todo cae. Cuando giras el teléfono hacia la izquierda, el estanque, el quiosco y el castillo acaban más arriba de donde empezaron, así que suben a rebotes. Se acaba enseguida, y cada juguete arranca en un momento ligeramente distinto, así que no hay ninguno en el que quedarse mirando.

Todo esto eran unas sesenta líneas, y a las 18:15 ya estaba dentro.

## Todo lo que rodea a la rodadura

Luego vinieron los problemas, uno detrás de otro.

![Los commits desde la tarde del 8 de diciembre hasta la tarde siguiente]({img}/hours.png "En naranja, lo que seguía mal después de ese commit.")

El primero fue una aldea que no debería haber estado ahí. Te mueves entre aldeas deslizando el dedo, así que la siguiente estaba siempre plantada justo fuera del borde de la pantalla, preparada. Cuando un teléfono gira, el sistema le saca una foto a la app y hace girar la foto. Las vecinas salían en ella. Así que ahora la aldea siguiente solo está ahí mientras deslizas, y nada que quede fuera de la pantalla tiene permiso para rodar.

Después, mientras la foto giraba, no cubría toda la pantalla, y los huecos se veían blancos. Puse el color del suelo de cada aldea detrás de todo.

El tercero fue un error mío. La pantalla no se asienta en su nueva forma de una sola vez. Pasa por varios tamaños por el camino, y en cada uno todos los juguetes reciben una dirección nueva. Tenía que seguir sujetando los juguetes en el sitio antiguo hasta que llegara el momento de caer. Pero para sujetar un juguete medía dónde estaba, y ese dónde ya incluía el empujón que le había dado un instante antes. Estaba corrigiendo mi propia corrección. El arreglo fue quitarle primero mi empujón a la medida.

Eso fue a la una menos diez de la madrugada. Ahora los juguetes salían del sitio correcto y rodaban como debían, y aun así no se veía de verdad.

## Quién gira la pantalla

Mientras los juguetes rodaban, el sistema estaba ocupado girando su foto de la pantalla, encima de ellos. Lo que yo había hecho ocurría detrás de una fotografía.

De eso no iba a salir a base de pulir. Así que a la mañana siguiente dejé de pedirle al sistema que girase la pantalla. En el iPhone, la app le dice ahora al sistema que siempre está en vertical. Escucha por su cuenta cuándo se gira el teléfono, y coloca su propia imagen en la nueva orientación. El fondo está ahí al instante, y lo único que se mueve son los juguetes.

Descubres lo que el sistema hacía por ti cuando dejas de permitírselo. Deslizar de lado hacia la aldea siguiente era ahora, por lo que el teléfono sabía, deslizar hacia arriba o hacia abajo. A la bandeja de madera en la que inclinas canicas hubo que decirle hacia dónde apuntaba la gravedad. El espacio alrededor de la cámara hubo que repartirlo otra vez a mano. Una cosa salió gratis: si has bloqueado la rotación en el Centro de control, el teléfono no avisa del giro, así que la app se queda quieta, como debe.

También era demasiado brusco. El fondo nuevo sustituía sin más al antiguo. Veinte minutos después añadí una foto mía: la app fotografía la pantalla antigua, la coloca encima y la desvanece. Al principio eso tardaba medio segundo. Cuando empezaron a rodar más juguetes lo bajé a 0,22, de modo que la imagen antigua ya casi ha desaparecido cuando los primeros juguetes se sueltan.

![Lo que ocurre más o menos en el primer segundo después del giro]({img}/second.png "Tiempos del código actual para iPhone.")

Me había deshecho de la fotografía del sistema y había puesto una mía. La diferencia es que la mía se aparta.

## Un xilófono no se vuelca

Eso era la aldea. Detrás de sus puertas están los juguetes en sí, y esos se dibujan de otra manera, así que la rodadura hubo que escribirla una segunda vez para ellos. Los tambores, las campanas y el xilófono fueron los primeros.

El xilófono era el raro. En vertical, sus láminas van atravesadas en la pantalla, una encima de otra. De lado, están de pie una junto a otra. Así que en tu mano las láminas apuntan hacia el mismo lado antes y después.

![La aldea, el xilófono y la disposición del xilófono de lado]({img}/app.png "Las dos primeras son la app. La tercera es un dibujo de adónde van las láminas.")

Si se hubieran volcado como las casas, habrían tenido que volver a levantarse. No se inclinan nada. Pero así parecería que resbalan, de modo que hay una regla: cada lámina da al menos una vuelta por el camino.

A primera hora de la tarde conecté 45 archivos más y apunté lo que había dejado fuera: los juguetes que ya se mueven solos, las pantallas con una sola cosa grande y los tableros con muchas casillas.

Esa lista duró 52 minutos. Una sola cosa grande rueda sin más, de una pieza. Un juguete que ya se movía sale de donde hubiera llegado. Un tablero que se vuelve a componer rueda como un tablero entero. A las 15:39 lo hacían todos los juguetes, juegos y casas de la app.

## Dónde se detiene

Si le has pedido a tu teléfono que reduzca el movimiento, nada de esto ocurre, y las cosas simplemente están en sus nuevos sitios.

En el iPad el sistema sigue girando la pantalla, porque allí una app puede estar compartiéndola con otra. Los juguetes esperan un poco más, 0,45 segundos o más, y ruedan cuando el sistema ha terminado lo suyo. Así que el problema que rodeé en el iPhone sigue ahí en parte.

Y cuando la app pasó una ronda de pruebas el 16 de diciembre, el informe señaló aquello a lo que no había llegado. Las pantallas de lado y el iPad estaban en esa lista. La versión que he descrito es la que he medido en el código, y necesita pasar por más manos.

[Jomul Jomul es gratis para empezar]({app}), y la aldea principal viene entera. Ábrela, quita el bloqueo de rotación y vuelca el castillo.
