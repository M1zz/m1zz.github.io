---
title: Mi botón de pausa podía parar el temporizador de otra persona
description: Hice un control remoto en el teléfono para que quien presenta no tenga que tocar el Mac. Bastó un toque en una sala con dos Mac para ver lo que me había dejado fuera.
---
Dos personas dan charlas en el mismo edificio, con la misma wifi. Las dos tienen mi temporizador funcionando en su Mac. Una de ellas mira el teléfono para ver cuánto le queda, y dice nueve minutos. Luego dice tres y medio. Luego nueve otra vez. Pulsa pausa, y en la sala de al lado se detiene el temporizador de otra persona.

Eso es lo que hacía la primera versión de mi control remoto. Funcionaba a la perfección mientras hubiera un solo Mac cerca.

[StickyPresenter]({app}) es una app de Mac para gente que da charlas. Mantiene tus notas y una cuenta atrás flotando sobre tus diapositivas, incluso cuando Keynote ocupa toda la pantalla. La parte del teléfono llegó después, por una razón sencilla. Un temporizador en el Mac está en la única máquina a la que no puedes acercarte en mitad de una frase.

Esto va de intentar mantener las manos de quien presenta lejos de ese Mac, y de cuántas veces mi arreglo para una cosa las mandó de vuelta a él.

## Un control remoto que se fiaba de todos

Hice el commit del control remoto el 19 de agosto de 2026. El teléfono busca un Mac que tenga la app abierta en la misma red, se conecta y muestra el temporizador. Puedes iniciarlo, pausarlo y sumar o quitar 30 segundos.

![El temporizador flotante del Mac y el control remoto del iPhone]({img}/remote.png "Pantallas reales de las dos apps, tomadas por separado, así que los tiempos no coinciden.")

La wifi de una sala llena pierde cosas, así que tuve que decidir qué pasa cuando un mensaje se extravía. Los dos sentidos recibieron respuestas distintas. El Mac envía el estado completo de todos los temporizadores una vez por segundo y no comprueba si llegó. Si uno se pierde, el siguiente lo suple un segundo después. Una pulsación de botón no tiene nada detrás que la supla, así que esa se envía de una forma que insiste en llegar.

También tuve que decidir a quién se le permitía conectarse. Cuando un dispositivo pide unirse, lo habitual es una ventana en el Mac con un botón Accept (aceptar). La dejé fuera a propósito. Una ventana que salta justo antes de tu charla, encima de tus diapositivas, y que exige un clic en el Mac es precisamente aquello de lo que el control remoto debía librarte. Así que el Mac le decía que sí a todo el mundo, y yo lo apunté como una comodidad.

## Fuera de la diapositiva, y fuera de la pantalla

Seis días después me ocupé de la otra razón para volver corriendo al atril. Un temporizador que flota sobre tus diapositivas acabará, tarde o temprano, flotando sobre la cifra que viniste a enseñar.

Ahora el teléfono dibuja un pequeño mapa de las pantallas de tu Mac con el temporizador como un bloquecito azul. Arrastras el bloque y la ventana de verdad se mueve. Quien presenta suele tener dos pantallas, un portátil y un proyector, así que el mapa muestra las dos, y puedes arrastrar el temporizador de una a la otra.

El mapa escondía una trampa. Para que el temporizador pueda cruzar, mido las posiciones sobre un gran rectángulo que envuelve todas las pantallas. Si las pantallas son de tamaños distintos, ese rectángulo tiene una esquina vacía donde no hay pantalla. Si solo mantienes el temporizador dentro del rectángulo, todavía puedes soltarlo en esa esquina, donde nadie lo ve. Entonces tienes que ir al Mac a buscarlo.

![Un dedo arrastra el temporizador a la esquina vacía, con dos reglas]({img}/corner.gif "Las dos reglas, ejecutadas con un portátil junto a un monitor más grande. El punto naranja es el dedo y el cuadrado es el temporizador.")

Así que la regla es encontrar la pantalla que está bajo tu dedo, o la más cercana si no hay ninguna, y mantener la ventana entera dentro de ella. Para este artículo ejecuté las dos reglas con las dos pantallas del dibujo, probando 441 puntos repartidos a distancias iguales. Con la regla del rectángulo, el temporizador desaparece en 49 de ellos y queda cortado en otros 23. Con la regla de la pantalla lo ves entero, todas las veces.

El teléfono hace la misma cuenta que el Mac, así que el bloque que tienes bajo el dedo se detiene exactamente donde lo hará la ventana. Tampoco espera a que el Mac confirme antes de moverse. Si pasado cerca de medio segundo el Mac sigue sin estar de acuerdo, gana el Mac.

## De quién es el temporizador

Quedaba la sala de al lado.

El teléfono pedía conectarse a todos los Mac que encontraba, y todos los Mac decían que sí. Con dos conectados, los dos enviaban su estado cada segundo, y el teléfono dibujaba el que hubiera llegado último. Tu temporizador, el suyo, el tuyo, el suyo.

Un toque va al temporizador que está en pantalla en ese momento. Con la pantalla alternando así, que pausaras tu propio reloj o el de un desconocido dependía de en qué mitad del segundo cayera tu pulgar. Y si iniciabas un temporizador nuevo de cinco minutos, empezaba en los dos Mac.

![Dos Mac y un teléfono, antes y después de emparejar]({img}/two-macs.gif "La regla de agosto y la de septiembre con los mismos dos Mac y el mismo toque. Un dibujo, generado con el código de cada versión.")

Mis notas de aquella semana de agosto dicen sin más que solo los dispositivos de la misma red pueden llegar hasta este punto, como si eso lo resolviera. En una oficina o en un congreso, la misma red es todo el mundo.

Seguía sin querer la ventana de Accept. El 9 de septiembre trasladé la pregunta al teléfono. El Mac muestra un código de cuatro dígitos en su menú. El teléfono lista los Mac que ve, eliges el tuyo y escribes el código. Esa es toda la ceremonia, y la haces una vez. Después el Mac conoce tu teléfono, y con abrir el control remoto basta.

Lo recuerda por un identificador que nunca cambia. No podía usar el nombre del equipo, porque los nombres se editan, y en una sala de reuniones caben sin problema tres Mac llamados "MacBook Pro". Una vez emparejado, el teléfono ignora todo lo que venga de cualquier otro Mac.

Costó algo. Un control remoto antiguo no sabe enviar un código, así que la nueva app de Mac tuvo que rechazarlo, y la gente tuvo que actualizar las dos apps a la vez. No vi la manera de que el antiguo siguiera funcionando sin dejar la puerta abierta.

## Sin dar motivos

Una puerta que puede decir que no tiene que decir por qué, y la mía no podía. Cuando un Mac rechaza un teléfono, el sistema que uso para esto no tiene forma de adjuntar un motivo. Escribías un código, no pasaba nada y estabas otra vez mirando la lista. ¿El código estaba mal? ¿El Mac estaba en reposo? Tenías que acercarte a comprobarlo.

Había una pista, que era cuánto tardaba. Un rechazo vuelve en un segundo más o menos. Si el Mac nunca recibió el mensaje, no vuelve nada, y el teléfono se rinde a los 15 segundos. Desde el 25 de octubre el control remoto lee eso.

![Cómo distingue el control remoto un fallo de otro]({img}/answers.png "Los límites son los que hay en el código. Ocho segundos separan un rechazo de la falta de respuesta.")

Si el no llega rápido y habías escrito un código, el código está mal. Si llega rápido y no habías escrito ninguno, el Mac ha olvidado este teléfono. Si llega tarde, el Mac no te oyó, y el mensaje te dice que compruebes si está en reposo, si ambos equipos están en la misma wifi y si hay una VPN activa.

El peor caso es cuando le has dicho al iPhone que no deje a la app ver la red local. Entonces no falla nada. El teléfono simplemente busca Mac para siempre y no encuentra ninguno, sin error. Lo único que puedo hacer es contar, así que tras diez segundos sin nada a la vista te manda a una lista de comprobación.

Mientras andaba por ahí descubrí que el código correcto también podía fallar. Si el teléfono se había dormido y había vuelto, su vieja conexión muerta seguía instalada en el Mac y le estorbaba a la nueva. Ahora cada teléfono recibe una conexión nueva y propia, y la muerta se tira con todo lo que llevaba colgado.

## El teléfono también se duerme

Para entonces el control remoto era fiable, y aún tenía una debilidad que no podía arreglar en el teléfono. Está en tu mano, o en tu bolsillo, y la pantalla se apaga. Poco después iOS le corta la conexión, así que el control remoto suelta el Mac por su cuenta y lo vuelve a encontrar cuando lo abres. Para pulsar botones está bien. Para saber la hora, significa despertar el teléfono y mirarlo, delante de la gente.

El 5 de noviembre el temporizador llegó a la muñeca. Tu Apple Watch muestra el tiempo que queda y te da un toque cuando faltan cinco minutos, cuando falta uno y al final.

Podría haber pasado el número de segundos restantes, como hace el Mac con el teléfono. Pero ese número queda anticuado en cuanto se envía, y el reloj se habría quedado en blanco o equivocado en el momento en que el teléfono se durmiera. Así que el teléfono envía la hora del día a la que termina tu charla. El reloj calcula el resto y pone sus propias tres alarmas.

![Una charla de 15 minutos en el Mac, el teléfono y el reloj]({img}/wrist.png "Una charla inventada, pasada por las reglas del código. El reloj de la derecha es una pantalla real.")

En el dibujo, añades 30 segundos en el minuto cuatro y el teléfono se duerme en el minuto seis. Para entonces ha tenido noticias del Mac 360 veces, y le ha dicho al reloj tres cosas: cuándo empezaste, cuándo añadiste tiempo y que se va. Los toques siguen llegando en los momentos correctos, medio minuto más tarde de lo previsto al principio.

El reloj también puede pulsar los botones, y girando su corona se suman o se quitan 30 segundos, pero solo mientras el teléfono está conectado al Mac. Cuando no lo está, los botones desaparecen. Podría haber guardado la pulsación para entregarla después. Entonces una pausa a la que ya habías renunciado llegaría tres minutos más tarde y pararía el reloj mientras hablas, lo cual es peor que un botón que no está.

Hay una cosa que no puede saber. Si alguien cambia el temporizador en el propio Mac mientras tu teléfono duerme, tu muñeca sigue creyendo en el final antiguo hasta que vuelves a abrir el control remoto.

## Lo que haces ahora

Escribes cuatro dígitos una vez. El día de la charla abres el control remoto, inicias el temporizador y hablas. Cuando notas un toque, te quedan cinco minutos.

En el Mac, cinco notas, dos temporizadores y el teleprompter son gratis. Puedes usar los botones del control remoto en tres charlas antes de que requieran el plan Pro, y arrastrar la ventana y el reloj también son parte de Pro. [StickyPresenter está en el App Store]({app}), con la app de Mac y el control remoto para iPhone en la misma página. Si hay otro ponente al fondo del pasillo que la usa, ninguno de los dos notará al otro.
