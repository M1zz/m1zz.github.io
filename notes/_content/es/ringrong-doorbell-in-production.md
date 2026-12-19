---
title: El timbre que solo sonaba en mi escritorio
description: Cada llamada funcionaba mientras lo construía. En la copia que la gente descarga, todas y cada una eran rechazadas, y la pantalla le echaba la culpa a su internet.
---
Cuando tocas un timbre y no sale nadie, supones que no hay nadie en casa. Esperas un poco, quizá lo tocas otra vez, y te vas. No se te pasa por la cabeza que el timbre esté roto, y la persona de adentro no tiene ni idea de que estuviste ahí.

Un timbre roto es de las fallas más silenciosas que existen. Nadie, a ninguno de los dos lados, tiene nada que reportar.

Hago [RingRong]({app}), un timbre que se imprime. Pones un código QR en tu puerta, en tu oficina o en tu laboratorio. Quien te visita le apunta con un iPhone, se abre una pantalla pequeña sin instalar nada, y pulsa el botón. Tu teléfono hace din don estés donde estés, y puedes responder "I'm coming out" (ya salgo) o "Free in 30 minutes" (libre en 30 minutos).

A principios de diciembre reconstruí toda la app alrededor de ese botón. El 4 de diciembre escribí un commit que decía que, en la versión del App Store, todas las llamadas estaban fallando.

## Dos servidores con el mismo nombre

Una llamada tiene que pasar por un servidor para ir del teléfono del visitante al tuyo. Uso el de Apple, que se llama CloudKit, y viene en dos copias. Una es para desarrollo, donde puedo dejarlo todo patas arriba. La otra es producción, que es la de verdad.

La app elige entre ellas por su cuenta. Una compilación que ejecuto desde mi propia computadora habla con el servidor de desarrollo. La compilación que obtienes del App Store habla con producción. Es un buen arreglo, y significa que la copia que yo pulso todo el día y la copia que pulsas tú nunca han hablado con el mismo servidor.

El servidor tampoco acepta llamadas de cualquiera. Cada petición tiene que mostrar un ID que el servidor tenga en su lista. El mío estaba en la lista de desarrollo. Nunca se había añadido a la lista de producción, y de todos modos los dos servidores dan ID distintos. Mi app tenía un solo ID escrito, y les mostraba ese a los dos.

![La misma llamada enviada por la compilación de desarrollo y por la del App Store]({img}/two-servers.gif "Un diagrama de la regla anterior al 4 de diciembre. La única diferencia entre las dos filas es a qué servidor se le pregunta.")

Así que en mi escritorio: aceptada, din don. Desde el App Store: 401, que es la manera que tiene la web de decir "no te conozco". No eran algunas llamadas, ni las de un mal wifi. Eran todas.

![Qué compilación mostraba qué ID a qué servidor, antes y después del arreglo]({img}/ids.png "El arreglo fue registrarse en el servidor de verdad y hacer que cada compilación mostrara el ID que corresponde ahí.")

El arreglo fue un registro y unas pocas líneas de código. Ahora tiene un comentario encima, que dice qué pasa si envías el ID de desarrollo a producción.

## No era nuevo

Esto parece un descuido de una semana de reconstrucción. Pero cuando repasé el historial para este artículo, el desajuste ya estaba ahí el 8 de febrero.

Ese fue el día en que cambié la forma de enviar las llamadas. Antes, el lado del visitante tenía una manera de entrar que le pedía más al visitante, y yo quería que alguien sin sesión iniciada en iCloud pudiera tocar el timbre. El método nuevo lo consiguió. El mismo commit introdujo el cambio entre los dos servidores, con un único ID para ambos.

La reconstrucción de diciembre cambió casi todo lo que una persona puede ver, y se llevó esa línea consigo sin tocarla.

## Lo que se le decía al visitante

Si todas las llamadas fallan, alguien debería darse cuenta. Así que miré qué decía en realidad cada versión de la app cuando una llamada no llegaba.

![Lo que tres versiones de la app le decían a un visitante en tres situaciones]({img}/messages.png "Leído del código de cada versión. El texto está abreviado.")

La primera versión, de enero, es la peor. Le avisaba al dueño en cuanto un visitante abría la página, y luego mostraba una franja que decía que el mensaje se había enviado. Mostraba la franja cuando el mensaje salía. Mostraba la franja cuando no había internet, y cuando el servidor decía que no. El código sabía del fallo, porque escribía una línea sobre él en un registro que solo un desarrollador llegaría a ver. Luego seguía adelante y le decía al visitante que estaba hecho.

La versión de febrero arregló eso. Si el envío fallaba, decía que el envío había fallado.

La versión de diciembre intentó ser más útil. Decía: no se pudo llamar, revisa tu conexión e inténtalo de nuevo. Para la mayoría de los fallos es un buen consejo. Para este, mandaba a una persona parada frente a una puerta a mirar su wifi, que estaba bien, y a pulsar otra vez un botón que no podía funcionar nunca. Un mensaje vago habría estado más cerca de la verdad.

Esa frase sigue hoy en la app. El rechazo sobre el que se equivocaba ya no existe, pero la app sigue teniendo un solo mensaje para todo tipo de fallo.

## Lo que se le decía al dueño

El lado del dueño estaba más tranquilo. Demasiado tranquilo.

La app reconstruida tiene una tarjeta en la pantalla principal que dice "Your doorbell is on" (tu timbre está encendido). No es un adorno. Comprueba que las notificaciones estén permitidas, que hayas iniciado sesión en iCloud y que tu teléfono le haya pedido al servidor que te pase tus llamadas. Si falta alguna de las tres, te dice cuál.

Las tres tratan de si tú puedes oír el timbre. Ninguna trata de si alguien puede tocarlo. El botón del visitante entra al servidor por un camino distinto al de tu teléfono, y la tarjeta nunca mira hacia ahí.

También había un botón de prueba en los ajustes. Te enviaba una llamada exactamente por la ruta que seguiría la de un visitante, así que la idea era la correcta. En una copia del App Store habría fallado y habría mostrado la verdad, más o menos: "Couldn't send. Check your network connection." (No se pudo enviar. Revisa tu conexión de red.) En mi escritorio pasaba.

Tenía además una segunda debilidad. Cuando el servidor aceptaba la llamada, el botón decía que se había enviado y que la notificación llegaría en breve. No esperaba a verlo. Si no llegaba nada, la única persona que podía saberlo eras tú, ahí sentado, decidiendo cuánto dura "en breve".

## Esperar el sonido

El 10 de diciembre reescribí ese botón.

Empieza repasando las tres cosas de la tarjeta, y repara la que puede. Luego envía la llamada por la ruta del visitante. Luego espera, hasta 20 segundos, a que esa llamada en concreto vuelva al teléfono que tienes en la mano. Solo entonces dice que funcionó.

![Hasta dónde miraba cada comprobación en el recorrido de una llamada]({img}/check.png "La tarjeta nunca se equivocó en lo que comprobaba. Simplemente se detenía a mitad de camino.")

Ahora hay cuatro maneras de que termine, y cada una tiene sus propias palabras. Algo de tu lado no está listo. No se pudo enviar. Se envió pero no llegó nada en 20 segundos, así que mira los modos de concentración y tus ajustes de notificaciones. O la notificación llegó, y una llamada desde tu puerta sonará igual que esta.

La llamada de prueba antes venía además etiquetada como prueba. Ahora lleva el nombre de tu propio timbre y se ve exactamente igual que la de verdad. Una prueba que se ve distinta de la de verdad ya te ha dicho que en algún punto tomó otro camino.

Mirar las llegadas me hizo mirar cómo llegan. Junto con cada llamada le había estado pidiendo al sistema que despertara la app en segundo plano para que anotara la visita. Las notificaciones con una petición así pueden enviarse con menor prioridad, lo que significa tarde, o sin sonido. Para un timbre, tarde es lo mismo que nunca. Así que las llamadas ya no llevan esa petición. Si no estás mirando la app, la visita se anota la próxima vez que la abras.

## La parte que no puedo pulsar desde aquí

El 16 de diciembre la app pasó por una larga serie de comprobaciones en un iPhone real. Crear un timbre funcionó, y también la llamada de prueba, que volvió al teléfono como debía.

Aun así, el informe termina con una lista de cosas que no pudo hacer, y la primera es esta. Toma un segundo iPhone que no tenga la app. Escanea el código de la puerta. Pulsa el botón. Mira si suena el primer teléfono.

Eso es todo el producto en cuatro pasos cortos, y es lo único que una prueba en un solo teléfono no puede demostrar. Hacen falta dos teléfonos, una persona y una copia de la app que haya salido del mismo lugar que la tuya.

![RingRong ahora: el botón que pulsa un visitante y la lista del dueño]({img}/app.png "La app de hoy, con nombres de muestra. La tarjeta verde es la de la historia.")

"Funciona" es una frase a la que le falta una palabra. Funciona aquí. La versión de febrero funcionaba aquí, y así siguió durante casi diez meses.

[RingRong es gratis]({app}). Cuando hayas pegado el código en tu puerta, ve a los ajustes y ejecuta la comprobación una vez. Después, pide prestado el teléfono de un amigo y toca tu propio timbre.
