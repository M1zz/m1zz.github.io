---
title: El tirador saltó al otro lado del dial
description: Si arrastrabas la campana de mi temporizador un poco de más, saltaba al extremo opuesto del anillo. El dial saltaba por tres causas distintas, y la peor era un número que yo recortaba y del que luego me fiaba.
---
Has puesto un temporizador de treinta minutos para una charla y quieres una campana poco después de empezar. Pones el dedo en la campana y la arrastras por el anillo. Te pasas un poco, más allá del tirador que marca los treinta minutos, porque los dedos hacen eso. La campana se detiene en el último punto permitido. Sigues un momento más y, de repente, está al otro lado del dial, puesta para sonar cuando ya no queda nada.

Eso es lo que hacía mi temporizador hasta el 29 de julio.

Hago [Rereminder]({app}), un temporizador para gente que habla delante de una sala. Pones el tiempo total en un anillo y luego añades campanas: pequeños tiradores en ese mismo anillo que te avisan con una vibración, digamos, cinco minutos y un minuto antes del final. Las colocas arrastrando. Así que arrastrar tiene que sentirse como mover un objeto de verdad.

![El mismo recorrido del dedo en el dial antiguo y en el nuevo]({img}/flip.gif "Los dos diales ejecutan las cuentas de arrastre de la app, de antes y después del 29 de julio, con las mismas posiciones del dedo.")

## Tres saltos que parecían uno

Visto desde fuera, el dial tenía un solo problema: saltaba. El commit que lo arregló el 29 de julio encontró tres causas distintas, y cada una producía un tipo de salto diferente.

El primero ocurría en cuanto tocabas un tirador. Saltaba al punto exacto que había bajo la yema de tu dedo.

El segundo ocurría cuando arrastrabas más allá del rango permitido. El tirador se iba de golpe al extremo opuesto del anillo.

El tercero era más discreto. El tirador se deslizaba detrás del dedo, siempre un poco rezagado, como sujeto por una goma elástica.

## De dónde salía la vuelta

El segundo salto es el que merece que vayamos despacio, porque el error que hay detrás es fácil de cometer y difícil de ver.

Un dedo sobre un anillo te da un ángulo entre 0 y 360 grados. Al pasar de las 12, el 359 vuelve a ser 0. Para saber hacia dónde se había movido el dedo, el código antiguo comparaba el ángulo nuevo con el ángulo actual del tirador y tomaba el camino más corto. De 350 a 10 son veinte grados hacia delante, no 340 hacia atrás.

Eso funciona mientras el tirador esté bajo tu dedo. Pero la campana tiene un límite. En un temporizador de treinta minutos no puede pasar de 29 minutos y 50 segundos, porque su posición se cuenta hacia atrás desde el final, y una campana no puede sonar antes de que empiece el temporizador. Así que, en cada paso, el código antiguo calculaba el ángulo nuevo y luego lo recortaba al límite. Y el paso siguiente partía de ese valor recortado.

Por eso, una vez pasado el límite, el código medía desde el punto donde el tirador se había quedado retenido, mientras tu dedo seguía recorriendo el anillo. Cuando el dedo se alejaba del tirador más de media vuelta, el camino más corto pasaba a ser de repente el contrario. La campana iba hacia atrás, hasta llegar a cero.

Es como pedir indicaciones desde el lugar donde te han dicho que esperes, y no desde donde estás. Durante un rato las respuestas se acercan bastante. Luego caminas lo suficiente y te mandan de vuelta por donde viniste.

Para estar seguro de que era eso lo que pasaba, copié las dos versiones de las cuentas en un pequeño script y les di el mismo recorrido del dedo: empezar en una campana a los veinte minutos, arrastrar en el sentido de las agujas del reloj mucho más allá del límite y de las 12, y después volver.

![La posición de la campana para el mismo recorrido del dedo, versión antigua y nueva]({img}/path.png "La versión antigua cae a cero cuando el dedo pasa de las 12, y solo vuelve a subir de golpe cuando el dedo regresa.")

El código nuevo mantiene separadas dos cosas. Sigue al dedo con un ángulo que nunca vuelve a empezar: si pasas de las 12, después del 359 viene el 361, no el 1. Y recorta solo al final del todo, cuando está a punto de dibujar el tirador. El número recortado nunca vuelve a entrar en la cuenta. En la gráfica, la línea verde espera en el límite mientras tu dedo esté más allá, y se mueve otra vez en cuanto vuelves.

Lo mismo le pasaba al tirador blanco que fija el tiempo total, en la otra dirección. Si lo arrastrabas por debajo de cero, saltaba a treinta minutos. Una sola regla arregló los dos.

## Los otros dos saltos

El primer salto, el de cuando tocabas un tirador, tenía una causa más simple. Nadie toca el centro exacto de un tirador. La zona que cuenta como tocarlo es un círculo 2.8 veces más ancho que el grosor del anillo, y eso es a propósito, porque un blanco pequeño es difícil de acertar. Pero implica que el dedo puede caer bastante lejos del centro.

![A qué distancia del centro del tirador puede caer la yema de un dedo]({img}/grab.png "Dibujado para explicar. El 2.8 y los 13 grados salen del comentario que hay encima del código.")

En el dial habitual de una hora, esa distancia puede llegar a 13 grados, unos 130 segundos. El código antiguo llevaba el tirador al dedo, así que tu campana se movía dos minutos en cuanto la tocabas. Ahora la app recuerda la distancia del primer toque y la mantiene durante todo el arrastre. El tirador se mueve con tu dedo, no hacia él.

La goma elástica era amabilidad mal entendida. Cada actualización durante el arrastre iba envuelta en una animación corta, de un tercio de segundo, para suavizar el movimiento. Pero el dedo ya había seguido su camino antes de que terminara cada animación. Al quitarla, el tirador se quedó pegado al dedo.

## El número del centro

Ahí podría haber terminado todo. No fue así, porque el centro del dial seguía estorbando.

Esa misma tarde, nueve minutos después del arreglo del arrastre, hay otro commit. Al arrastrar una campana aparecía a su lado una pequeña etiqueta con el tiempo. Si ponías la campana a las 3 o a las 9, la etiqueta quedaba a la misma altura que el tiempo grande del centro, y el tiempo grande se dibujaba el último, encima de todo. Así que tapaba la etiqueta.

El 15 de agosto, los temporizadores de más de una hora recibieron un segundo anillo dentro del primero. El anillo exterior es la primera hora, y el interior, el tiempo que pasa de ahí. Poco después de medianoche, el tirador blanco recibió una zona de toque más grande, del mismo tamaño que la de las campanas, porque la antigua era tan ancha como la línea y los dedos no paraban de fallar.

Luego, a la 1:11, el commit encontró lo que llama la verdadera razón de que los controles no funcionaran. Con dos anillos, el tiempo del centro, algo como 110:00, era demasiado ancho para el espacio que queda dentro del anillo interior. Se desbordaba sobre el anillo. Y ese tiempo es un botón: si lo tocas, puedes escribir una duración a mano. Como se dibujaba encima, se quedaba con todos los toques en la parte del anillo que cubría. Ibas a por una campana y el número se quedaba con tu dedo.

![El tiempo del centro tapando el anillo interior, y después del arreglo]({img}/cover.png "Dibujado para explicar. Donde el número tapa el anillo, los toques iban al número.")

Ahora el tamaño del número se calcula a partir del espacio que hay de verdad dentro del anillo más interior, menos el grosor del anillo y un margen. Diez minutos más tarde desapareció otro pequeño salto: cuando una campana cruzaba la línea de la hora de un anillo al otro, su distancia al centro cambiaba en un solo paso. Ahora el ángulo sigue exactamente a tu dedo, y solo el paso entre anillos se desliza, durante 0.22 segundos.

## Cuatro copias de las mismas reglas

La app tiene un segundo dial. Rereminder viene con un App Clip, una versión pequeña que puedes abrir sin instalar nada, y tiene su propio tirador y sus propias campanas. Así que las cuentas del arrastre existían en cuatro sitios: el dial principal, las campanas principales, el dial del Clip y las campanas del Clip.

El 6 de septiembre las puse en un solo archivo que usan los cuatro. El commit dice por qué, y creo que es la frase más útil de toda esta historia. Cada una de esas reglas es la reparación de un error que ocurrió de verdad. Con las copias dispersas, la próxima vez que arregle una, creeré que las he arreglado todas.

El archivo enumera tres reglas al principio. Recordar la distancia del punto donde agarraste. Ir empalmando el ángulo a medida que da la vuelta. Recortar una vez, al final. La tercera tiene al lado una señal de advertencia. Ocho pruebas comprueban ahora esas reglas. El límite de hasta dónde puede llegar una campana, diez segundos menos que el tiempo total, se mudó al mismo archivo para que las dos apps usen el mismo.

## Más tarde

El dial ha cambiado desde entonces. En noviembre, los temporizadores cortos recibieron ayuda para el caso en que la campana y el tirador quedan casi uno encima del otro. Si estás arrastrando la campana contra su límite y el tirador está justo ahí, la app decide que querías el tirador. En diciembre, los temporizadores de diez minutos o menos recibieron un anillo que da una vuelta cada diez minutos, para que los tiempos cortos no queden apretados en una astilla.

Las dos cosas se añadieron a ese único archivo, y ninguna tuvo que cambiar las tres reglas. La primera incluso depende de la tercera regla. Para saber que tu dedo ha pasado el límite de la campana, la app necesita el ángulo antes de recortarlo, y ese es justo el número que el archivo conserva ahora.

Si quieres probar el dial, [Rereminder]({app}) se descarga gratis. Arrastra una campana más allá del tirador blanco y sigue. Debería esperarte.
