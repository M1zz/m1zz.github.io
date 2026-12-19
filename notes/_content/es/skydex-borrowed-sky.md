---
title: Llevar un atardecer a una foto de mediodía sin pintar los edificios
description: Un filtro que cambia un cielo por otro suena a una línea de matemáticas. La línea obvia convirtió el horizonte en lo más naranja de la imagen.
---
Toma una foto de un cielo azul de mediodía e intenta convertirla en un atardecer. Lo fácil es poner naranja encima de todo, como si sostuvieras una lámina de plástico de color delante del objetivo. El cielo se vuelve cálido. También los ladrillos, los árboles, la calle y la persona que está delante, y la imagen parece filtrada y no una tarde.

Hago [SkyDex]({app}), una app en la que coleccionas los colores del cielo, foto a foto. El 19 de agosto añadí una forma de tomar prestado uno de esos cielos para otra foto. Eliges el atardecer del martes pasado, y el cielo de la imagen de hoy toma ese color mientras todo lo que hay debajo se queda como estaba.

![La ficha de un cielo guardado, con una fila de otros cielos reunidos bajo la foto]({img}/card.png "La fila bajo la foto tiene los otros cielos que has reunido. Toca uno y el cielo de esta foto se muda a él.")

Todo entró en un solo commit esa tarde. El mensaje del commit es sobre todo una lista de cosas que parecían correctas y no lo eran, y esto es esa lista, en orden.

## ¿Qué píxeles son cielo?

Antes de mover el cielo hay que saber dónde está. Hay modelos que recortan una foto en cielo y no cielo, y está la regla barata de que la parte de arriba de la imagen es el cielo. No usé ninguna de las dos cosas.

SkyDex ya sabe algo de cada foto: el color de su cielo. Averiguarlo es para lo que sirve la app, y se guarda con cada imagen. Así que lo único que le pregunto a cada píxel es cuánto se parece su color a ese. Si se parece mucho, se mueve del todo. Si está lejos, se queda quieto. En medio, se mueve una parte del camino. La app no necesita saber en qué lugar del encuadre está un píxel, y la misma foto da siempre la misma respuesta.

El precio también está en las notas. Un abrigo azul bajo un cielo azul se moverá con el cielo. La app te pide que llenes el cuadro de cielo al disparar, lo que hace que sea un trato con el que podía vivir.

## Demasiado generosa hacia abajo

La primera máscara trataba igual "un poco más claro que el cielo" y "un poco más oscuro que el cielo". Pasé un atardecer por una escena de prueba dibujada y la fachada de todos los edificios se volvió marrón.

Los edificios, las calles y las sombras son en su mayoría grises, y un gris no está lejos de un cielo gris azulado pálido. Una máscara que solo pregunta por el color se los lleva por delante. Lo que lo arregló fue darle una dirección a la claridad. Algo más claro que el cielo suele seguir siendo cielo: una nube, la bruma sobre los tejados, el resplandor cerca del sol. Algo más oscuro suele ser un objeto que está delante. Así que la máscara es generosa hacia arriba y estricta hacia abajo, con una tolerancia de 3 en un sentido y de 0.8 en el otro.

Más tarde ese mismo día, un cielo nublado de prueba me mostró el mismo problema en otro sitio. Un cielo gris casi no tiene color al que agarrarse, así que la máscara no podía distinguirlo de cualquier otra cosa con el mismo brillo. Una cara salió como 0.56 de cielo. Las ventanas iluminadas de un edificio también se colaron.

![Una tabla de cuánto cuenta cada cosa como cielo con tres versiones de la máscara]({img}/mask.png "Las filas rosas son cosas que no son cielo. La primera columna es la primera máscara y la última, la que usa la app ahora.")

La respuesta fue una segunda dirección, esta vez para lo colorido que es un píxel. Menos colorido que el cielo sigue siendo cielo, y eso cubre las nubes y la bruma. Mucho más colorido que el cielo es algo que está delante. Un cielo nublado tiene dos o tres unidades de color en la escala que uso, y una cara tiene unas veinte. Preguntado así, la cara baja a cero.

Esas dos direcciones son lo único que el filtro sabe del mundo. Todo lo demás que sabe es sobre color.

## Sumar la diferencia

Con la máscara ya correcta, tenía que mover los colores que hay dentro. Lo obvio es tomar la distancia entre los dos cielos, por ejemplo del azul de mediodía al naranja del atardecer, y sumar esa misma distancia a cada píxel de cielo.

Está mal, y está mal de una manera que solo se ve en una imagen que parezca real. Sumar una distancia conserva lo que separa a cada píxel del cielo, incluida la dirección. La franja pálida cerca del horizonte era menos azul que el cielo. Después de moverla, era menos azul más un montón de naranja, lo que la hace más naranja que el propio atardecer. En la versión que probé, el horizonte salió como #FFC05F, el naranja más intenso del encuadre. Al pasar a un cielo nublado, las nubes blancas se volvían amarillas.

![Una escena dibujada en tres versiones: la foto, el cielo movido sumando la diferencia y movido como lo hace la app ahora]({img}/scene.png "La imagen del medio es la regla que descarté, reconstruida a partir de la descripción del commit. La de la derecha es el código de la app, ejecutado sobre la misma escena.")

Por eso el movimiento gira en lugar de deslizarse. Imagina los colores en una rueda, con el gris en el centro. La app gira el tono por la rueda el mismo ángulo que lleva de un cielo al otro, y escala lo lejos que está cada píxel del gris según la proporción entre los dos cielos. Un píxel que era más pálido que el cielo sigue siendo más pálido que el cielo, sea cual sea ahora el color del cielo. El horizonte de la misma prueba pasó de #FFC05F a #ECC6BA, un melocotón suave. Las cosas sin ningún color, como una nube blanca o una pared gris, no tienen nada que escalar, así que siguen grises.

La claridad también viaja, pero solo dos tercios del camino. Sin nada de ella, un cielo de mediodía vestido de azul medianoche conserva el brillo del mediodía, y el ojo se cree el brillo. Con toda, las nubes se hunden en el negro.

## A medio camino está el magenta

Luego están los píxeles que solo son cielo en parte, en el borde de una nube o a lo largo de un tejado. Si un píxel cuenta como medio cielo, debería moverse la mitad. La lectura natural de eso es girar su tono la mitad.

Yendo del azul hacia un atardecer, a una parte de ese giro está el magenta. En un cielo despejado, lo más alto del encuadre es el azul más oscuro, el más alejado del promedio, así que ahí la máscara no llega del todo a 1. El resultado fue una fina raya roja que cruzaba la parte superior de la imagen.

![Dos maneras de mover un píxel que es cielo en parte, mientras el valor de la máscara va de 0 a 1]({img}/halfway.gif "El mismo azul de partida, el mismo atardecer, las dos reglas ejecutadas de verdad. Girar el tono pasa por el magenta. Mezclar las respuestas pasa por el gris.")

Lo que lo arregló fue mezclar las respuestas, no el giro. La app calcula dónde caería el píxel si fuera todo cielo, traza una línea recta desde donde empezó hasta ese punto y se detiene a una parte del camino. Esa línea pasa por el gris, así que el borde de la máscara se apaga un poco en lugar de cambiar de color.

## Naranja que se volvía carmesí

Algunos colores movidos no se pueden mostrar de ninguna manera en la pantalla de un teléfono. El azul profundo de lo alto de un cielo despejado, convertido en atardecer, puede caer fuera de lo que la pantalla es capaz de mostrar. Por defecto, cada canal de color simplemente se corta en su límite. Cuando el rojo toca el techo mientras el verde y el azul siguen bajando, el tono se desplaza y el naranja se vuelve carmesí.

En lugar de eso, la app quita saturación poco a poco hasta que el color cabe. El tono y el brillo se quedan donde estaban. En mis mediciones, los colores que caían fuera pasaron de 5,208 de 35,937 a 11, y el peor error pasó de 20.6 a 2.0 en la escala de diferencia de color que la app usa en todas partes.

## Un cielo gris que toma prestado uno azul

Había una trampa más en el otro extremo. Cuando un cielo está cerca del gris, no hay tono que girar y la proporción entre los dos cielos deja de significar algo.

Tenía un límite para eso en 3 unidades de color. Un cielo nublado de prueba medía 3.3. Pasó por los pelos, tomó la ruta del giro, y todas las proporciones salieron cuatro veces más grandes de lo debido. La franja pálida sobre los tejados tomó prestado un crepúsculo apagado y volvió como #2E63D0, un azul vivo el doble de intenso que el color que estaba tomando prestado.

El límite subió a 8. La proporción tiene un tope de 2.5, y nada dentro de la máscara puede acabar con más de una vez y media el color del cielo prestado. La misma franja volvió como #59698F. Por debajo del límite, un cielo gris no gira en absoluto. Simplemente toma el color prestado, porque en él no había nada que valiera la pena conservar.

## Lo plano sigue plano

Con el color ya correcto, una foto nublada seguía decepcionando. Tenía el color de un atardecer y era exactamente tan sosa como antes. Una foto de atardecer no es solo naranja. Son bordes de nube brillantes contra un cielo más oscuro.

Así que dentro de la máscara la app estira un poco la claridad, en torno a la del propio cielo. El cielo se queda donde está, las nubes por encima se aclaran y la parte profunda de arriba se oscurece. Una sola cantidad no servía para los dos tipos de foto. Un cielo despejado ya tiene recorrido, y con 1.45 sus nubes se vuelven manchas blancas planas con un borde naranja. Con 1.18, un cielo gris y plano no muestra ningún cambio. La cantidad se desliza entre esos dos números según lo colorido que sea el cielo de la foto.

Todo esto, la máscara, el movimiento y el estiramiento, se calcula una vez para 33 × 33 × 33 colores de muestra y se guarda como una tabla. Construirla tarda unos 10 milisegundos. Aplicarla cuesta lo mismo sobre lo que sea, y eso es lo que hizo posible el siguiente paso.

## El obturador no lo ve

La misma tabla funciona en la cámara, en directo. Eliges un cielo en el visor y la escena que tienes delante se muestra bajo él antes de que dispares.

Eso llevó más trabajo de lo que esperaba. En iPhone, la capa habitual de vista previa de la cámara ignora los filtros sin decir nada, así que la sustituí por fotogramas que pasan por la tabla y van a la pantalla. Los fotogramas llegan en tamaño de vista previa, no en el tamaño completo de la foto, porque esta app ya se había cerrado una vez por guardar demasiados píxeles. El color del cielo frente al objetivo cambia cuando te mueves, así que se mide dos veces por segundo, y la tabla solo se reconstruye cuando el color se ha desviado lo suficiente para que importe.

La decisión de la que estoy más seguro es que el obturador no se lleva el filtro. Lo que se guarda es lo que vio el sensor. Ese color va al tablero, a la paleta y al widget, y tiene que ser el cielo que de verdad estaba sobre ti, o cada pantalla de la app empieza a contar pequeñas mentiras. Una foto filtrada rompería además el propio filtro, porque su cielo ya no estaría cerca del color registrado, y la próxima vez la máscara no encontraría nada que mover.

Así que después de disparar, la ficha se abre con el cielo prestado ya elegido. Ves la imagen que estabas mirando, y desde ahí puedes compartirla. Cierras la ficha y el cielo prestado se devuelve.

## Lo que no pude comprobar ese día

Todos estos números se ajustaron con escenas dibujadas y un puñado de colores de muestra, y mis notas de ese día lo dicen. El visor en directo se probó metiéndole fotogramas dibujados, porque el simulador no tiene cámara. Esa prueba sí cazó un error de verdad: un paso ponía el fotograma boca abajo, y los edificios acababan en lo alto de la pantalla.

Una cosa de las notas sigue abierta. Mira las nubes en la imagen de la derecha de más arriba y verás un borde naranja a su alrededor. Una nube blanca cuenta solo como un tercio de cielo, más o menos, mientras que su borde más suave cuenta más, así que el borde toma más color que el centro. Bajo un atardecer de verdad las nubes sí toman color, así que la nota se pregunta si la máscara debería abrirse más hacia los colores claros en lugar de cerrarse.

Tomar prestado el cielo de otro día es parte del plan Plus, y el tablero en el que coleccionas es gratis. [SkyDex está en el App Store]({app}). Los cielos que tomas prestados nunca se escriben en tu colección, así que el atardecer del martes pasado sigue siendo del martes pasado.
