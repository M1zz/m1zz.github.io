---
title: El sticker empieza antes de que pulses
description: Mi app de cámara empezó como una perforadora de sellos con un clic pesado y precioso. La perforadora ya no está. Lo que quedó son siete pequeños fotogramas de justo antes del disparo.
---
Un perro salta. Lo ves, piensas "oh" y tu pulgar baja. Para entonces el perro ya está otra vez de pie en el césped, mirándote, y esa es la foto que te llevas.

No fuiste lento. Todo el mundo toma la foto un instante después de aquello que le dio ganas de tomarla. [Punching]({app}) es mi app de cámara que recorta stickers de lo que ve la cámara, y algunos de esos stickers se mueven. Para esos, el instante de después no sirve de nada. Un sticker animado de un perro que acaba de saltar es un sticker de un perro quieto.

Tardé un tiempo en llegar a ese problema, porque al principio estaba ocupado con el sonido del botón.

## Una máquina para troquelar sellos

La primera versión, del 7 de junio, tenía una máquina en medio de la pantalla. Era una perforadora de manualidades, de las que se aprietan, con una ventanita en el centro. Encuadrabas algo en la ventanita y apretabas la máquina misma. Se hundía, hacía clic y volvía a subir, y un sello con los bordes dentados caía y se iba a tu colección.

Durante cuatro días trabajé en cómo se sentía eso. Apretar y soltar pasaron a ser dos pasos separados. El obturador quedó en silencio y en su lugar entró un sonido de perforación de un segundo más o menos. Los dientes del papel quedaron a distancias iguales, seis arriba y ocho en el lateral. Añadí una vibración como de trinquete, como si la cuchilla fuera mordiendo la cartulina, y el sello saltaba de su agujero, se tambaleaba y se asentaba.

![La máquina perforadora en la pantalla de la cámara y la pantalla actual para elegir qué recortar]({img}/screens.png "A la izquierda, la máquina. A la derecha, la app de hoy. Las dos usan una foto de ejemplo.")

Era un juguete, y de eso se trataba. Luego, en la madrugada del 12 de junio, hice que los sellos se movieran.

## El segundo equivocado

La idea era sencilla. Al tomar un sello, la app seguiría capturando imágenes pequeñas de la cámara durante algo más de un segundo. Doce, a diez por segundo, reproducidas en bucle dentro del borde dentado.

Grababa el segundo equivocado. Esos doce fotogramas empezaban cuando disparabas, y para entonces aquello ante lo que habías reaccionado ya había terminado.

El iPhone tiene una respuesta para esto. Una Live Photo incluye el tiempo de antes de pulsar además del de después, así que intenté usarla. Es una película corta que el sistema hace por ti. En mi app tenía que funcionar en paralelo con otro flujo de la cámara que yo necesitaba para la vista previa y los fotogramas animados, y los dos no se llevaban bien. A veces la película no llegaba nunca, sin ningún error. A veces los fotogramas se atascaban. Un sticker que se mueve la mayoría de las veces no es algo que puedas poner en un botón.

Así que para la tarde de ese mismo día la Live Photo estaba fuera, y yo había construido una versión pequeña y propia.

## Siete fotogramas, siempre

¿Cómo grabas algo antes de que te lo pidan? Grabas todo el tiempo y tiras casi todo.

Mientras la cámara está abierta, Punching conserva los últimos siete fotogramas pequeños, unas siete décimas de segundo. Entra uno nuevo y sale el más antiguo. A la mayoría no los ve nunca nadie. Cuando disparas, la app deja de tirar cosas. Esos siete se quedan, y detrás se añaden doce más.

![Siete casillas que siguen rodando mientras el perro salta, y que se congelan al pulsar mientras se llenan doce más]({img}/ring.gif "La regla de la app con un salto inventado. El dedo baja 0.4 segundos después de que el perro despega.")

Me gusta lo poco que hay en ello. No hay que adivinar cuándo está a punto de pasar algo interesante. La app no sabe que un perro saltó. Solo recuerda el último instante un poco más de lo que esperarías, y eres tú quien le dice que ese instante importaba.

Aquí está el mismo salto con las dos reglas, la de aquella noche y la de la tarde.

![El mismo salto con dos reglas, doce fotogramas con el perro en el suelo y diecinueve fotogramas con cuatro en el aire]({img}/two.png "Los fotogramas que conservaría cada regla. Los de borde verde tienen al perro en el aire.")

Con la primera regla, los doce fotogramas muestran un perro en el césped. Con la segunda, el salto está ahí de principio a fin, y pulsaste el botón exactamente en el mismo momento.

## Recortar algo que no se queda quieto

Un sello tiene un borde fijo, así que da igual lo que se mueva dentro. La app también podía recortar las cosas siguiendo su propio contorno, sin fondo. Ese iba a ser el divertido, y fue el que se rompió.

Al principio cada fotograma se recortaba por separado. Las piezas salían de tamaños distintos, y de vez en cuando faltaba un fotograma. Así que el 13 de junio lo cambié para encontrar el contorno una sola vez, en el fotograma central, y usar esa forma en todos. Ahora todo tenía el mismo tamaño y no se perdía nada.

Seguramente ya ves lo que pasa cuando el perro se mueve.

![Fila de arriba, una sola máscara usada en tres fotogramas, con el fondo a la vista donde antes estaba el perro. Fila de abajo, una máscara para cada fotograma]({img}/masks.png "Un dibujo de las dos formas de recortar. Las rayas representan el fondo que debería haberse eliminado.")

El agujero se queda donde estaba el perro. Falta medio perro, y el resto es un trozo de jardín con forma de perro. A la mañana siguiente había vuelto a un contorno nuevo para cada fotograma, pero esta vez cada pieza se conservaba sobre una hoja del tamaño de la imagen completa. Los tamaños coinciden, nada tiembla y la forma va adonde va el perro.

Después estaba lo de enviarlo. Los stickers se movían muy bien en el cajón de Mensajes y se congelaban en cuanto enviabas uno. Resultó que Mensajes reproduce un tipo de imagen animada en el cajón pero necesita un GIF corriente en la conversación. Así que la app envía GIF. Si el archivo pesa demasiado para Mensajes, quita algunos fotogramas antes de hacer más pequeño el sticker, porque un sticker diminuto no es gran regalo.

## Desmontar la máquina

Durante el resto del verano siguió siendo una app de sellos que además sabía hacer stickers animados. En octubre me senté y puse por escrito para qué servía. La nota dice que es una cámara para stickers animados. Todo lo que hay en ella tiene que pertenecer a una de tres tareas, que son arrancar un sticker, guardarlo y usarlo.

La máquina no duró mucho después de eso. El 20 de noviembre la quité de la pantalla. Su ventanita te obligaba a apuntar, y tenías que decidir qué sería el sticker antes de haber tomado la foto. Ahora la cámara ocupa toda la pantalla. Disparas en amplio y después se iluminan las cosas que reconoció. Tocas las que quieres, o rodeas algo con el dedo, y puedes sacar varios stickers de un solo disparo.

Unas horas más tarde se fue el resto. Los stickers nuevos ya no reciben el borde dentado. El segundo de ruido de perforación y el trinquete también desaparecieron. De todos los efectos que le había puesto a ese botón, lo que queda es un toque ligero bajo el pulgar.

Lo que se quedó es la parte que nadie ve. La cámara sigue pasando por sus siete fotogramas desde el momento en que la abres.

## Puedes decidirlo después

Esa misma semana les di a los fotogramas dos cosas más que hacer.

Una mano nunca está del todo quieta, así que un perro recortado temblaba junto con quien sostenía el teléfono. Ahora la app alinea cada fotograma con el central antes de recortar. Si toda la escena se ha deslizado un poco, la devuelve a su sitio, y lo que queda en movimiento es el perro. Si la escena se ha deslizado mucho, lo toma como que moviste la cámara a propósito y la deja como está.

Y el sticker empieza quieto. En octubre había hecho que los animados fueran lo predeterminado, y en noviembre le di la vuelta. Después de un disparo ves stickers normales, con un botón que los pone en movimiento si quieres. Los fotogramas se guardan en cualquier caso. Así que puedes enviar uno quieto hoy, abrirlo el mes que viene, activar el interruptor, y el perro salta.

![El sticker en un chat y la colección de la que salió]({img}/use.png "Dónde acaban. El chat es un ejemplo dibujado, y los stickers están recortados de fotos de ejemplo.")

Me parece algo más bonito de haber hecho que el clic. La foto es del momento en que pulsaste. Detrás, lo hayas pedido o no, está el trocito que te hizo pulsar.

Crear, guardar y enviar stickers es [gratis en Punching]({app}). Para cuando hayas encontrado algo que valga la pena fotografiar, ya está grabando.
