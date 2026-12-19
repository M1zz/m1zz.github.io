---
title: Una cámara que no hace clic
description: El sonido del obturador en una clase en silencio es una falta de respeto, y en algunos países el teléfono no te deja quitarlo. Hacer silenciosa mi cámara de diapositivas en todas partes funcionó en septiembre. Hasta diciembre no vi lo que había costado.
---
Una cámara de diapositivas se usa en la peor sala posible para el ruido de una cámara. Alguien habla, todos los demás callan y tú tomas una foto cada par de minutos. En gran parte del mundo no pasa nada, porque el teléfono está en silencio. En Corea y Japón, los teléfonos hacen sonar el obturador incluso en silencio, y una app no puede apagarlo sin más.

Hago [CatchSlide]({app}), una cámara para diapositivas de clases que encuentra la diapositiva en la imagen, la aplana y la archiva con el resto de la charla. Esta es la historia de cómo dejó de hacer clic, de lo que costó y de cuánto tardé en notar ese coste.

![Cuatro fechas en la vida de la cámara silenciosa]({img}/dates.png "Cada línea es un cambio en el código, en el día en que se hizo.")

## Silenciosa por tomar otra clase de imagen

El 28 de septiembre la app dejó de tomar fotos.

A eso equivalía el cambio. La cámara de un iPhone puede entregarle a una app dos tipos de imagen. Una es la foto, que es lo que produce el botón del obturador de la app Cámara, con todo el procesamiento que lleva una foto y, en algunos países, el sonido. La otra es el video en vivo que llena la pantalla mientras apuntas. Ese flujo no tiene sonido porque es video, y cada uno de sus fotogramas es una imagen.

Así que la versión 1.0.5 eliminó por completo la salida de foto. Cuando pulsabas el obturador, la app esperaba el siguiente fotograma del video en vivo y se quedaba con ese. Para que los fotogramas fueran lo mejores posible, puso la cámara en el formato de video 4:3 más grande que todavía podía funcionar a 30 fotogramas por segundo. La nota de la versión decía que ya se podían capturar diapositivas en silencio, sin molestar a nadie. Funcionaba igual en todos los países, porque no había obturador que oír en ninguna parte.

La lista de tareas de ese mismo día tiene una línea más, sin marcar: comprobar en un teléfono real la calidad de las capturas silenciosas, es decir, la resolución y la nitidez. Te hablo ahora de esa línea porque importará más adelante.

## Lo que los fotogramas grandes le hicieron a la pantalla

Elegir el formato de video más grande tuvo un efecto secundario que no vi durante dos meses. Cada fotograma que entregaba la cámara era ahora una imagen de 12 megapíxeles, treinta veces por segundo, y la app los ponía todos derechos antes de hacer cualquier otra cosa con ellos.

El 26 de noviembre, el título del commit es “reducir los tirones en la pantalla de captura”. La nota de dentro lo explica. Los fotogramas se giraban enteros, los treinta de cada segundo, y la vista previa iba a tirones y el teléfono se calentaba. El detector de diapositivas ni siquiera los necesitaba grandes. Trabaja con una copia de no más de 512 píxeles en su lado largo.

![Píxeles girados cada segundo, antes y después del arreglo]({img}/work.png "Treinta fotogramas de 12 megapíxeles frente a treinta copias pequeñas para el detector. La cuenta es mía, los tamaños son de la app.")

El arreglo fue dejar de girar los fotogramas. Ahora llegan tal como los ve el sensor. Solo se gira la copia pequeña para el detector, que no cuesta casi nada, y el fotograma que de verdad conservas se gira una vez, en el chip gráfico, en el momento en que lo tomas. El mismo commit descubrió que, en teléfonos con pantalla de gama amplia de color, el búfer por defecto para redibujar una foto era de 16 bits por canal, que es pesado para una imagen de 12 megapíxeles, así que esos bajaron a 8 bits. Las diapositivas no necesitan más.

Nada de eso tocó la calidad. La app seguía siendo silenciosa en todas partes, y seguía quedándose con un fotograma de video.

## Dos fotos de una sala de reuniones

El 14 de diciembre la lista de tareas recibe un título nuevo: la captura automática nunca funcionó y la calidad era baja. La nota de al lado dice que es mi propia queja como usuario de la app, con dos fotos de diapositivas en un televisor de una sala de reuniones como prueba.

Gran parte de ese commit se fue en lo primero, que era que la app agarraba el rectángulo equivocado. Sobre eso escribí en otro artículo. Lo segundo era la calidad, y la línea de septiembre que nunca se marcó.

Un fotograma del video en vivo no es una foto peor de lo mismo. Es otro tipo de imagen. El video está hecho para verse bien en movimiento, treinta veces por segundo, y la cámara lo trata así. Ahora el código lo dice sin rodeos en un comentario sobre la comprobación de calidad: las capturas silenciosas son más toscas que las fotos, así que cuando fotografías una pantalla lejana las letras salen de unos pocos píxeles de alto y se deshacen.

Había además una puerta que no existía cuando construí la versión de septiembre. Desde iOS 18, se le puede preguntar a la salida de foto si a este teléfono, aquí, se le permite tomar una foto sin sonido. Donde la respuesta es sí, una app puede tomar una foto de verdad en silencio. Donde es no, que según el comentario del código es el caso de Corea y Japón, entre otros, el sonido se queda. La app no tiene una lista de países. Le pregunta al teléfono, y el teléfono lo sabe.

## Dos caminos

Así que desde el 14 de diciembre el obturador hace una de dos cosas.

![Qué pasa cuando pulsas el obturador, desde el 14 de diciembre]({img}/paths.png "Donde el teléfono puede silenciar el obturador no hay nada que sacrificar, así que la app nunca pregunta.")

Si el teléfono puede silenciar el obturador, la app toma una foto de verdad, en silencio, siempre. Pide el ajuste de mejor calidad de foto y limita el tamaño a 24 megapíxeles. Algunos iPhone pueden llegar a 48, pero el comentario dice que una diapositiva de 48 megapíxeles ocupa decenas de megabytes, y eso es más de lo que necesita una diapositiva. En este camino nadie ve jamás una pregunta, porque no hay nada a lo que renunciar.

Si el teléfono no puede silenciar el obturador, o si usa iOS 17, donde no se puede hacer la pregunta, la app hace lo mismo que en septiembre y se queda con un fotograma de video silencioso. Pero ahora comprueba el resultado.

## Qué significan 22 píxeles

Después de capturar y aplanar una diapositiva, la app lee el texto que hay en ella. Es para la búsqueda, y ya lo hacía antes. La lectura da además la altura de cada línea de texto encontrada, así que la app toma el valor central de esas alturas, medido en los píxeles de la diapositiva que guardó. Si esa línea central mide menos de 22 píxeles de alto, la diapositiva cuenta como difícil de leer. Si no pudo leer ningún texto, recurre al ancho, y una diapositiva aplanada de menos de 1200 píxeles de ancho cuenta como demasiado pequeña.

![Una línea de texto de diapositiva dibujada con cuatro alturas, cada una ampliada al mismo tamaño]({img}/pixels.png "Texto dibujado por un script, no fotografiado. Solo muestra lo que hace por sí mismo el número de píxeles.")

La razón del 22 que está escrita junto al número es corta. Por debajo de unos 20 píxeles, una línea de texto corrido pierde sus trazos, y en coreano lo primero que se va son las pequeñas consonantes metidas debajo de cada sílaba. Es un criterio escrito en un comentario, no una medición, y la lista de tareas también lo dice. Una de las líneas sin marcar del 14 de diciembre pregunta si 22 píxeles y 1200 píxeles son acertados en clases reales. Todavía no lo sé.

## Preguntar en el momento justo

Cuando una captura silenciosa sale demasiado pequeña, sube una tarjeta desde la parte inferior de la pantalla de la cámara.

![Un dibujo de la tarjeta que aparece cuando una captura silenciosa sale demasiado pequeña]({img}/card.gif "Un dibujo, no una grabación de pantalla. Las palabras son las de la app.")

Dice que el texto salió demasiado pequeño, que las capturas silenciosas tienen menos calidad y que puedes repetir esta como foto nítida, pero que el obturador va a sonar. Luego, tres opciones. Retake Sharply (repetir con nitidez) toma una foto de verdad, con el sonido, y la pone en lugar de la pequeña, en el mismo punto de la charla. Always Sharp (siempre nítida) hace eso y lo recuerda, así que cada captura posterior es una foto de verdad con sonido. Stay Silent (seguir en silencio) cierra la tarjeta, que no vuelve mientras la pantalla de la cámara siga abierta. En la barra superior hay además un botón de altavoz, visible solo en los teléfonos que no pueden silenciarse, que cambia entre las dos cosas cuando quieras.

Lo que me gusta de esto es lo que no hace. No pregunta antes de cada captura, y no pregunta en países donde la pregunta no existe. Pregunta solo cuando tiene pruebas de que la imagen silenciosa no va a servir, y solo sobre la que acabas de tomar. Y si el teléfono está de pie sobre una mesa capturando él solo una clase entera, nunca pregunta y nunca hace ruido. Nadie lo tiene en la mano para responder.

## Acercarse, en cambio

Tres días después, el 17 de diciembre, llegó la otra mitad de la respuesta. Una diapositiva diminuta en el encuadre va a salir borrosa con cualquier tipo de imagen, y una imagen más nítida es el arreglo equivocado. El correcto es acercarse.

Así que ahora, si la diapositiva que la app está siguiendo cubre menos de una sexta parte de la pantalla, el contorno no se pone verde y la app no la captura por su cuenta. En su lugar muestra “Slide is too small · Zoom in or move closer” (la diapositiva es demasiado pequeña, haz zoom o acércate). Si pulsas tú el obturador, toma la imagen de todos modos.

La misma lista de tareas tiene escrito debajo un siguiente paso: cuando la diapositiva es pequeña, recortar el centro del sensor de 48 megapíxeles para un zoom de dos aumentos, que no pierde calidad, o usar el teleobjetivo. Eso no está construido.

## La línea que no se marcó

La versión de septiembre hizo lo que decía. Era silenciosa en todos los países, y la nota de la versión era cierta. Lo que no hizo fue la única comprobación que se había apuntado para sí misma, un teléfono real y una distancia real. Esa línea sigue hoy en el archivo, todavía sin marcar. La pregunta de la calidad volvió de todos modos en diciembre, en dos fotos de una sala de reuniones.

La lista de tareas actual todavía tiene dos líneas sin marcar del mismo tipo. Una es un teléfono real en Corea, frente al televisor de un aula, para comprobar que la tarjeta cambia la imagen en el lugar correcto y que el sonido solo se oye entonces. La otra es si 22 píxeles era el número acertado.

Si estás en un lugar donde el obturador se puede silenciar, [CatchSlide]({app}) toma ahora fotos de verdad sin sonido, y nunca verás la tarjeta. Si estás donde no se puede, verás la tarjeta solo cuando tenga algo que mostrarte.
