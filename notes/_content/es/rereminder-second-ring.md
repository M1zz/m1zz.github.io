---
title: El segundo anillo duró doce horas
description: Le puse un segundo anillo a mi temporizador y lo retiré el mismo día. Once días después descubrí que elegir "Vibration" había significado silencio durante seis meses.
---
Durante seis meses, si elegías Vibration (vibración) en mi app de temporizador y te guardabas el teléfono en el bolsillo, el teléfono no hacía nada cuando se acababa el tiempo. No sonaba, que es lo que habías pedido. Tampoco vibraba, y eso también lo habías pedido.

Me enteré el 2 de septiembre. Once días antes había dedicado un día a otra pregunta, que era cuántos anillos debe tener un temporizador.

La app es [Rereminder]({app}), un temporizador que te avisa antes del final además de al final. Pones treinta minutos, colocas campanas cuando faltan diez, cinco y un minuto, y suena en cada una. Está hecha para charlas y clases, donde enterarse en el cero ya es demasiado tarde.

## Dos preguntas en un círculo

Las campanas cortan un temporizador en tramos. Un temporizador de diez minutos con campanas cuando faltan cuatro minutos y un minuto tiene tres: seis minutos, tres minutos, un minuto.

Si estás dando una charla, tienes dos preguntas cuando echas un vistazo a la pantalla. ¿Cuándo termina esto? ¿Y cuánto me queda para esta parte? Un anillo responde bien la primera. Con la segunda es malo, porque la parte en la que estás es una porción de un círculo, colocada en algún ángulo raro, y es difícil leer minutos ahí.

Así que en la madrugada del 22 de agosto añadí un segundo anillo dentro del primero. El anillo exterior era el temporizador entero. El interior era solo el tramo en el que estabas, y volvía a llenarse cada vez que cruzabas una campana. En el centro había dos números, uno por cada anillo.

![El mismo temporizador de diez minutos dibujado con dos anillos, y con un anillo y una lista]({img}/two-rings.gif "Diez minutos en unos cuatro segundos. Dibujado con las proporciones de la propia app. A la izquierda, el 22 de agosto. A la derecha, lo que lo reemplazó.")

También pensé que personas distintas podrían querer respuestas distintas, así que convertí la forma en un ajuste. Había cuatro para elegir, y el anillo doble era la opción por defecto.

![Las cuatro formas del temporizador, todas mostrando el mismo momento]({img}/four-shapes.png "El mismo temporizador de muestra que usaba la pantalla de ajustes: diez minutos, 4:20 transcurridos. Redibujado a partir del código de esa versión.")

Salió como la versión 2.2.0. Las notas de la versión prometían que podías levantar la vista una vez durante una charla y obtener las dos respuestas.

## La regla al principio del archivo

A las 2:17 de esa tarde quité el anillo interior.

Con dos círculos en la pantalla, tienes que recordar cuál es cuál antes de que cualquiera de los dos pueda decirte algo. Es un paso pequeño. Pero esta es una pantalla a la que le das más o menos un segundo, delante de un público, y el paso vuelve cada vez que miras.

Mi primer arreglo conservaba las dos respuestas y cambiaba una de las formas. El temporizador entero pasó a ser una línea recta en la parte de arriba, y el anillo mostraba solo el tramo actual. Una línea y un círculo no se pueden confundir entre sí, así que esperaba que lo de elegir desapareciera.

Duró 59 minutos. A las 3:16 quité la línea, el ajuste de forma y todo lo demás que había llegado con él. El commit borra 1,600 líneas y añade 348.

![22 de agosto: el anillo doble llega a las 2:23, se va a las 14:17, y la línea se va a las 15:16]({img}/one-day.png "Las horas son del registro de commits. Los tres dibujos están rehechos a partir del código de cada momento.")

Las formas nunca habían sido el problema. Los mismos minutos se estaban dibujando en dos lugares, y un segundo lugar siempre hay que distinguirlo del primero.

Esto ya lo había dejado por escrito. El archivo que definía las cuatro formas empieza con dos reglas, y la primera es mostrar una sola forma a la vez. Pon un círculo y una barra uno junto a la otra, dice, y estás dibujando el mismo tiempo dos veces, y tus ojos tienen que escoger uno en cada mirada. Escribí esa regla para explicar por qué no podías tener el anillo y la barra juntos. Unas líneas más abajo, el mismo archivo ponía dos anillos como opción por defecto.

## Lo que la lista hacía mejor

La pantalla volvió a ser lo que había sido una versión antes. Hay un anillo, cortado en colores en las campanas, con un número en el centro. Debajo hay una lista sencilla de los tramos, donde el actual va descontando y los otros esperan.

La lista ya estaba ahí antes del segundo anillo. Ya respondía "¿cuánto me queda para esta parte?" con un número, en un lugar que no se parece en nada a un reloj.

Sí aprendí qué le faltaba. Esa noche le puse a cada fila una barra, del tamaño de su tramo, de modo que una parte de seis minutos es a simple vista el doble que una de tres. La barra se encoge a medida que pasa el tiempo.

La versión 2.2.1 abría sus notas con la retirada: la pantalla en marcha vuelve a tener un solo círculo. El motivo viene justo después. Estaba quitando algo una versión después de ofrecerlo, así que qué se iba y por qué tenía que ir primero.

## El aviso desde una muñeca

Todo eso trataba de lo que ves cuando miras un temporizador. El verdadero trabajo de un temporizador ocurre mientras estás mirando otra cosa.

El 2 de septiembre le seguí la pista a un aviso de que el reloj no vibraba cuando terminaba un temporizador, y de que la alerta repetida nunca llegaba. La repetición era nueva. Sigue avisando hasta que dices que lo has visto, y se había añadido apenas el día anterior.

Fui a buscar el error y encontré cuatro. Cualquiera de ellos bastaba para dejar callada una muñeca.

![Cuatro causas distintas de una alerta silenciosa]({img}/four-silences.png "Las cuatro se arreglaron en un solo cambio el 2 de septiembre.")

La tercera es la más extraña. La app del reloj trataba salir de la pantalla del temporizador como pulsar detener. Suena ordenado, hasta que te enteras de que el reloj también dice "saliendo de la pantalla" cuando simplemente bajas la muñeca. Así que inicias un temporizador, bajas el brazo como una persona normal, y la app cancela sus propias alertas. Luego le dice al teléfono que ya las has visto.

La primera es con la que abrí. Cuando una app envía una alerta al iPhone, puede adjuntarle un sonido. A quienes eligieron Vibration no les adjunté ninguno, y entendí que eso significaba "vibra en su lugar". Para el sistema significa "entrega esto en silencio", y el silencio incluye la vibración.

![Lo que enviaba la app y lo que hacía el teléfono, antes y después]({img}/vibration.png "El arreglo es un archivo de sonido que no contiene ningún sonido.")

El arreglo parece una broma. La app lleva ahora una pequeña grabación de nada. El teléfono la trata como una alerta de verdad y vibra, y nadie oye nada.

Esa línea de código es del 3 de marzo. Con la app abierta en pantalla, la vibración la hacía otro fragmento de código, y ese fragmento funcionaba. El ajuste solo fallaba cuando el teléfono estaba bloqueado o en un bolsillo, que es donde suele estar un temporizador que vibra.

## Un interruptor sin nada detrás

Había llegado otra petición: que el sonido fuera más fuerte, y que se repitiera al final para que yo tuviera que apagarlo antes de poder descansar.

La parte de repetir ya estaba hecha, pero quien escribió no podía saberlo mirando la app. La parte de más fuerte no se puede hacer con una alerta corriente. Nunca supera el volumen que tienes puesto para las alertas, y se queda callada cuando el teléfono está en modo silencio. La salida es el sistema de alarmas de Apple, de las que se apoderan de la pantalla hasta que las detienes.

Así que abrí el archivo de mi proyecto que se ocupa de ese sistema. Era un comentario y nada más. El comentario decía que la alarma estaba desactivada por ahora.

Yo había vaciado ese archivo el 28 de febrero. Su interruptor seguía en los ajustes. Se llamaba "Use Enhanced Notifications (Recommended)", es decir, usar notificaciones mejoradas (recomendado). Venía encendido por defecto y tenía tres marcas verdes debajo. No hacía nada. Mientras estaba encendido, además ocultaba el interruptor de las notificaciones normales, así que para casi todo el mundo ese era imposible de encontrar.

![El interruptor antiguo y el nuevo]({img}/switch.png "Las palabras son las de la app. La disposición está redibujada.")

En las primeras horas del 3 de septiembre le puse detrás una alarma de verdad. También cambié el valor por defecto a apagado, porque un temporizador que se apodera de tu teléfono a todo volumen en una reunión de la que olvidaste salir es un accidente, y nadie debería llevarse uno sin pedirlo.

El orden de los pasos me importa más que la función. La app programa primero las alertas normales, y solo las retira una vez que la alarma ha sido aceptada. Si la alarma no se puede programar, sigues teniendo lo que tenías antes. Un interruptor que está encendido y no suena es el peor estado en el que puede estar esta app.

## Cómo está ahora

El iPhone sigue con un anillo y la lista. El reloj también probó el anillo interior y desde entonces pasó a una sola línea alrededor del borde de su pantalla. Mis notas del proyecto dicen ahora que no hay que traer de vuelta el segundo anillo, en negrita, para la próxima vez que parezca una buena idea.

![Poner un temporizador, tenerlo en marcha y usarlo en una charla]({img}/app.png "Rereminder hoy. Cada campana toma el color del tramo al que pone fin.")

Los anillos los probé usándolos, y con eso bastó para ver en menos de un día que estaban mal. Nada en ninguna pantalla podría haberme mostrado la vibración que faltaba. El temporizador descontaba bien, el interruptor estaba encendido y las marcas eran verdes.

Así que, si pruebas [Rereminder]({app}), que se descarga gratis, haz una cosa antes de confiarle una charla. Pon un temporizador de un minuto, bloquea el teléfono y guárdatelo en el bolsillo. Yo debería haberlo hecho en marzo.
