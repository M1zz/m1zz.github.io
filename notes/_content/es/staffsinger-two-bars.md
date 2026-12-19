---
title: Dos compases bastan
description: Una sola mirada con una cámara que tiembla no alcanza para leer una partitura. Así es como dos compases, leídos muchas veces y nota por nota, hicieron que funcionara.
---
Tienes delante una línea de música que nunca has oído. Sabes dónde están las notas. Hasta puedes nombrarlas, despacio, con un dedo sobre el papel. Lo que no puedes es oírla, y en la habitación no hay piano.

[StaffSinger]({app}) es mi app de iPhone y iPad para ese momento. Pones las notas y ella las toca, para que puedas cantar encima. Desde su primer día, el 7 de junio de 2026, ha tenido exactamente dos compases. No puedes deslizar hasta un tercero, porque no existe.

![La pantalla de StaffSinger con dos compases de música sobre un teclado de piano]({img}/app.png "La partitura entera. Dos compases y un teclado para llenarlos.")

Dos compases suena a un límite que alguien olvidó quitar. Esta es la historia de cómo acabó sosteniendo toda la función de la cámara.

## Copiar es la parte aburrida

En la primera versión apretabas el pentagrama, arrastrabas hacia arriba o hacia abajo hasta oír la nota correcta y soltabas. Es una manera agradable de escribir una nota. Es una manera lenta de escribir doce cuando la página impresa está ahí mismo, al lado del teléfono.

Un commit de septiembre lo dice sin rodeos: tener la partitura delante y aun así copiarla nota por nota es la mayor fricción. Para entonces llevaba con ese problema desde el segundo día.

Mi primera respuesta no leía nada. Tomabas una foto, la recortabas a dos compases y quedaba flotando sobre la app como una guía translúcida mientras copiabas a mano. Al día siguiente añadí un botón que intentaba leer las notas de la foto. Sabía tres cosas: una cabeza rellena era una negra, una cabeza hueca con plica era una blanca y una cabeza hueca sola era una redonda. Las corcheas no estaban en la lista. Al terminar, la app te decía que el resultado era experimental y te pedía que lo corrigieras a mano.

Quise ver lo malo que era en realidad. Así que para este artículo saqué del repositorio el lector de junio y el actual, dibujé dos compases de una melodía que probablemente conoces, los desenfoqué un poco y les di a los dos la misma imagen.

![Una partitura borrosa de dos compases con la lectura de junio, una de doce bien, encima de la lectura actual, doce de doce bien]({img}/readers.png "La misma imagen pasada por los dos lectores. La partitura la dibujé yo para esta prueba. Una foto de teléfono saldría más sucia.")

El lector de junio sacó siete nombres de nota y se quedó sin sitio, porque había estirado las corcheas hasta hacerlas negras y había convertido una negra en blanca. Solo una de las doce tenía bien el nombre y también la duración. Con una copia perfectamente nítida de la imagen lo hizo peor: dijo que todas las cabezas eran blancas, y con cuatro de esas se llenan dos compases.

Así siguió cinco meses.

## Una mirada nunca basta

La noche del 15 de noviembre rehíce el lector. Ahora encuentra las cabezas de las notas desgastando la tinta hasta que solo quedan las partes gruesas. Cuenta las barras, así que conoce las corcheas y las semicorcheas. Se salta la letra que va bajo el pentagrama, y una duración equivocada en un compás ya no empuja de lado al siguiente.

Con eso quedó bien para una imagen quieta y limpia. Un teléfono en la mano de alguien es otra cosa. Se inclina, se desenfoca y proyecta una sombra sobre la página. Para ver qué provoca eso, fabriqué una mano temblorosa de mentira: pequeñas inclinaciones, desenfoque, una sombra que cruza la página y algo de barrido lateral. En 2400 fotogramas, el lector actual acertó las doce notas más o menos en la mitad.

Así que una sola foto es echarlo a cara o cruz. Lo que la salva es que una cámara puede volver a mirar.

Esa misma noche la cámara dejó de esperar al disparador. Mantienes los dos compases dentro de un marco en la pantalla y la app lee unas cinco veces por segundo. El commit lo compara con una larga exposición: una mirada es débil, y muchas miradas se acumulan hasta formar una imagen. Si cinco de las últimas ocho lecturas eran iguales desde la primera nota hasta la última, la app se las creía.

Solo puedo hacer eso porque son dos compases. Dos compases se pueden sostener lo bastante quietos, a un tamaño que al lector le gusta. El marco incluso te avisa cuando ve más de dos y te pide que te acerques.

## Una nota cada vez

La regla de las cinco veces duró menos de un día. Tenía un punto débil, y era de los malos para una herramienta así.

Pongamos que la cámara ve once notas perfectamente y no consigue decidirse con la cuarta. Una vez es un fa, luego un sol, luego un fa que dura el doble. Ahora cada lectura completa es distinta de la anterior. Nunca llegan cinco que coincidan, así que la app sigue esperando y no puede decirte por qué. Once notas buenas quedan retenidas por una.

Al caer la tarde de ese día ya había cambiado la regla. Ahora las notas se asientan desde la izquierda, una a una. Cuando tres lecturas recientes coinciden en la primera nota, esa nota se pone azul en la página y la oyes. Entonces la app se ocupa de la segunda. Si pasan seis intentos y las lecturas siguen sin coincidir en una nota, la marca en rojo y sigue con las demás.

![Ocho lecturas de los mismos dos compases con una nota que cambia cada vez. La regla antigua no da nada, la nueva da once notas y una roja]({img}/rules.png "Las dos reglas copiadas en un pequeño script y alimentadas con las mismas lecturas inventadas. Solo la cuarta nota es inestable.")

En una página fácil es más lenta. Doce notas necesitan al menos doce lecturas, porque solo puede asentarse una cada vez. Me parece un precio justo, y la espera se siente distinta cuando las notas van sonando una tras otra.

![Fotogramas temblorosos de una partitura, con notas que se asientan en azul una tras otra desde la izquierda]({img}/settle.gif "El propio código de la app actual con 26 fotogramas temblorosos inventados. Solo 12 se leyeron bien del todo, y aun así las 12 notas se asientan.")

## Señalar el problema

La marca roja resultó ser la parte útil, y media hora después había construido una pantalla a su alrededor. Cuando se asienta la última nota, la imagen se congela con un nombre escrito junto a cada nota. Las rojas son aquellas en las que la app se rindió.

Si una nota te parece mal, tócala y también se pone roja. Entonces puedes pedirle a la app que vuelva a leer solo las notas rojas, y el resto se queda como está. También puedes empezar de nuevo, o meterlo todo tal cual y corregirlo después.

Eso solo funciona porque hay muy poco que mirar. En una página entera, comprobar cada cabeza con su etiqueta es una tarea pesada que la mayoría se saltaría. Con dos compases has terminado antes de decidir si te tomas la molestia.

## Tararea la que está mal

Algunas notas seguirán estando mal cuando ya estén en la app. El lector no conoce los silencios, ni los acordes, ni un sostenido impreso delante de una nota. Así que el último paso es una persona corrigiendo una nota, y en eso había trabajado dos semanas antes de que la cámara mejorara.

Eliges la nota y luego pulsas una tecla del pequeño piano. O mantienes pulsado un botón y tarareas. La app escucha en el propio teléfono, escribe encima de la nota que elegiste y pasa a la siguiente.

Tararear tenía una trampa. Una melodía impresa suele estar más aguda que la voz de quien está en la habitación. Si tarareas un la grave (A) para corregir una nota de la parte alta del pentagrama, escribir exactamente lo que cantaste dejaría caer la nota dos octavas, muy por debajo de las líneas.

![Una fila de teclas de piano con un A2 tarareado, una nota equivocada G4 y la nota corregida escrita como A4]({img}/octave.png "La regla de la app, con una voz grave. La nota equivocada le dice a qué la (A) te refieres.")

Así que la app toma de tu voz solo el nombre. La octava sale de la partitura: elige el la más cercano a la nota que estás corrigiendo. Si el lector falló por uno o dos grados, su error sigue siendo una buena pista de por dónde anda la respuesta correcta.

Es la misma idea que la de las notas rojas, vista desde el otro lado. La mala suposición de la máquina todavía lleva algo útil, siempre que el trozo sea lo bastante pequeño como para que una persona lo mire y diga qué parte está mal.

## Siguen siendo dos compases

Desde junio he añadido claves, silencios, tresillos y una segunda voz. El pentagrama nunca se alargó. Querría un lector mucho mejor antes de intentar una página entera, y me haría falta una respuesta para cómo la comprobarías.

Mientras tanto, dos compases son una cantidad decente de música para aprender de una vez. Los oyes, los cantas y luego mueves el marco hacia adelante. [StaffSinger]({app}) es gratis para escribir y escuchar, y puedes probar la cámara unas cuantas veces antes de pagar por ella.
