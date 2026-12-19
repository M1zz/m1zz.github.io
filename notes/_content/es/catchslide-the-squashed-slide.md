---
title: El trapecio recuerda dónde te sentaste
description: Una diapositiva fotografiada desde la primera fila es un trapecio. Volver a hacerla rectángulo es fácil. Dar con el rectángulo correcto le llevó a mi app cinco meses y un número del objetivo.
---
Siéntate en la primera fila y fotografía la pantalla que tienes arriba. La parte inferior de la diapositiva está más cerca de ti que la superior, así que en la foto la parte de arriba es más estrecha. Te sale un trapecio.

Ahora tira de sus cuatro esquinas hasta formar un rectángulo. ¿Qué altura debería tener ese rectángulo? La foto no lo dice. Una diapositiva baja vista de frente y una alta inclinada hacia atrás pueden formar exactamente el mismo trapecio. Hasta el 17 de diciembre mi app lo adivinaba, y desde la primera fila adivinaba mal.

Hago [CatchSlide]({app}), una cámara para diapositivas de clases. Encuentra la diapositiva en la imagen, la aplana y la archiva con el resto de la charla. Ya escribí antes sobre la parte de encontrarla. Esto va de lo que pasa cuando ya se conocen las esquinas, y de una línea verde que dibujaba una forma mientras la app recortaba otra.

## Medir los lados

Durante los primeros cinco meses, aplanar funcionaba así. Toma las cuatro esquinas. Mide los bordes de arriba y de abajo y promédialos, y eso te da un ancho. Mide los bordes izquierdo y derecho y promédialos, y eso te da una altura. Estira el trapecio hasta un rectángulo con ese ancho y esa altura.

De frente es perfecto. Una diapositiva 16:9 sale 16:9. El problema es que el borde lejano de una diapositiva inclinada no solo se estrecha. La diapositiva entera se acorta en la foto, porque se inclina hacia atrás. Promediar los lados arregla el ancho y conserva la altura aplastada.

![Una diapositiva 16:9 fotografiada desde 40 grados por debajo, aplanada con la regla antigua y con la nueva]({img}/squashed.png "Las mismas cuatro esquinas, dos reglas. La antigua hace la diapositiva 2.25 veces más ancha que alta. Una 16:9 de verdad es 1.78.")

A 40 grados, el ángulo que usan las pruebas de la app para una toma muy inclinada, la regla antigua convierte una diapositiva 16:9 en una 2.25 veces más ancha que alta. Todo lo que hay en ella queda aplastado alrededor de una quinta parte. Los círculos se vuelven óvalos y el texto queda ancho y bajo.

![Cuánto se alejan de 16:9 la regla antigua y la nueva a medida que crece el ángulo de la cámara]({img}/angles.png "La regla antigua solo acierta en cero. La nueva acierta en todos los ángulos que prueban los tests.")

La regla antigua solo acierta cuando estás justo enfrente de la pantalla. A diez grados se desvía poco más del 1%, que nadie notaría. A 25 grados es un 9%. La primera fila de un aula no está a diez grados.

## Lo que sabe el objetivo

La pieza que falta es a qué distancia están las cosas, y una sola foto la ha perdido. Pero no la ha perdido del todo.

Cuando una cámara mira un rectángulo plano, la forma en que se juntan las cuatro esquinas depende de dos cosas. Una es cómo está inclinado el rectángulo. La otra es el objetivo, en concreto cuánta amplitud abarca. Un objetivo amplio convierte un rectángulo inclinado en un trapecio más marcado que uno estrecho. Si conoces el objetivo, puedes recorrer la foto al revés. Calculas cuánto más al fondo está cada esquina respecto a las otras, vuelves a colocar la diapositiva delante de la cámara en tres dimensiones y la mides ahí.

Es una técnica antigua de gente que escaneaba pizarras con cámaras, y el código cita su artículo. Lo que le hacía falta a la app era el objetivo. La cámara de un iPhone informa de cuánta amplitud abarca, y a partir de ahí la app calcula una distancia focal, medida en relación con el lado largo de la foto. Para la cámara principal es de más o menos 0.75. El zoom la cambia, porque acercar dos veces es lo mismo que un objetivo que abarca la mitad. Así que la app la multiplica por el zoom que estabas usando al pulsar el obturador.

Luego anota ese número junto con la diapositiva. Si más tarde arrastras una esquina para corregirla, la diapositiva se aplana otra vez con el mismo objetivo con el que se tomó, no con una suposición.

## Por qué importa el número

Comprobé qué pasa cuando el objetivo está mal, usando las esquinas que producen las pruebas de la app.

![Cuatro casos: zoom ignorado, zoom incluido, una distancia focal estimada de menos y la misma estimación tras el ajuste]({img}/lens.png "El gris es la forma real. El contorno es lo que la regla hizo con ella.")

Toma una diapositiva 4:3 con zoom de dos aumentos, dile a la cuenta que era el objetivo normal, y el resultado sale un 11% demasiado ancho. Por eso el zoom entra en el número.

Los errores pequeños son otra cosa. Las esquinas que detecta la app tiemblan un poco de un fotograma a otro, y una distancia focal desviada unos pocos puntos por ciento mueve la respuesta unos pocos puntos por ciento. Así que hay un paso más. Las diapositivas son casi siempre de una de tres formas: 16:9, 16:10 o 4:3. Si la respuesta cae a menos de un 3% de una de ellas, en cualquiera de las dos orientaciones, la app usa exactamente esa forma. Un objetivo 1x estimado un 9% de menos da 1.82 para una diapositiva 16:9, un 2.3% de desvío, y eso se ajusta otra vez a 1.78. Todo lo que quede a más de un 3% se deja tal como se midió, porque no todas las pantallas son una de las tres.

Había una elección más en la forma de aplicar el arreglo. Cuando la forma medida y la imagen aplanada no coinciden, la app siempre estira el lado corto. Nunca encoge el largo. Encoger tiraría píxeles, y los píxeles de una diapositiva son sobre todo letras que luego querrás leer y buscar.

## La misma cuenta, al revés

Una vez que la app podía devolver cuatro esquinas a tres dimensiones, también podía preguntar si allí tenían sentido. Un rectángulo de verdad, visto desde cualquier asiento, sigue teniendo esquinas rectas cuando lo reconstruyes. Un contorno con una esquina arrastrada hacia algo brillante, no. Once minutos después del arreglo del aplanado, esa comprobación ya dejaba fuera de la lista de candidatos las formas que ninguna diapositiva podría hacer.

Sobre ese lado escribí en el otro artículo, así que lo dejo ahí. Son las mismas pocas líneas de cuentas haciendo los dos trabajos.

## La línea que dibujaba la forma equivocada

Dos horas antes, ya tarde el 16 de diciembre, había cambiado lo que ves cuando se dispara el obturador. Antes era un destello blanco. Ahora una línea verde da una vuelta alrededor de la zona capturada, empezando por la esquina superior izquierda, y cuando la línea se cierra, la diapositiva aplanada se levanta de ese lugar y vuela hasta la miniatura. El commit dice que el destello no dejaba claro qué se había tomado en realidad.

Cuarenta minutos después descubrí que la línea verde respondía a otra pregunta. Se dibujaba alrededor del contorno que había estado siguiendo la cámara en vivo, que es rápido y aproximado. Al guardar la foto, la app volvía a buscar en la foto completa y recortaba ahí. Casi siempre las dos cosas coincidían bastante. Cuando no, el resultado era una diapositiva recta y pulcra, y en el momento de la captura la línea se había dibujado alrededor de un trapecio que no era del todo ese.

Con el teléfono de lado era peor.

![El teléfono de lado: los mismos números de las esquinas usados en la foto tal cual, y después de girarlos 90 grados]({img}/sideways.gif "Un dibujo del error. La pantalla se queda en vertical, así que la foto está girada un cuarto de vuelta respecto a lo que ves.")

La pantalla de la app se queda en vertical cuando giras el teléfono, así que la vista previa muestra la escena girada un cuarto de vuelta. La foto no. La app tomaba las posiciones de las esquinas medidas en la pantalla y las usaba en la foto sin cambios, como si las dos estuvieran en la misma posición. El commit señala que recortar en una posición de diapositiva que habías fijado a mano tenía el mismo problema.

El arreglo fue cambiar el orden. Ahora, cuando pulsas el obturador, se aparta el contorno en vivo y la app decide primero en qué parte de la foto va a recortar. La cámara informa de cuántos grados está girada la foto respecto a la vista previa, y cada esquina que viene de la pantalla se gira esa cantidad antes de usarse. Después la línea verde se dibuja alrededor de eso, la diapositiva aplanada sale volando de ahí, y esa misma forma es la que se guarda. Hay un solo contorno desde el momento en que pulsas, y la línea te muestra ese.

## Lo que ya estaba en el historial

Mirando atrás en el historial, esta no era la primera señal. El 27 de octubre hay un commit corto con la misma idea dentro. El contorno en pantalla se mueve con suavidad a propósito, para que no tiemble, lo que significa que va un poco por detrás de la diapositiva. Cuando la app no lograba encontrar otra vez la diapositiva en la foto guardada y tenía que recurrir a las esquinas en vivo, el commit hizo que usara las últimas esquinas detectadas, y no las suavizadas que se dibujan en pantalla.

Así que la app ya había aprendido una vez que lo que se dibuja para tus ojos y lo que se recorta para el archivo son cosas distintas. En diciembre yo las había vuelto a unir con una bonita línea verde, y tuve que separarlas de nuevo.

Esa es la parte del problema del trapecio que no esperaba. Aplanar necesitaba un número más, el del objetivo. Mostrarte qué se había aplanado necesitaba que todas las partes de la app se pusieran de acuerdo en de qué cuatro esquinas estaban hablando.

[CatchSlide se descarga gratis]({app}), y las primeras 10 presentaciones no cuestan nada. Si una diapositiva que tomaste antes del 17 de diciembre se ve un poco aplastada, ábrela y mueve un poco una esquina. Se volverá a aplanar con la cuenta nueva, usando el objetivo de la cámara principal como mejor suposición, ya que las diapositivas más antiguas no tenían el número anotado.
