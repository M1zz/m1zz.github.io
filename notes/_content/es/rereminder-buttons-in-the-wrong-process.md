---
title: Arreglé los botones de la pantalla de bloqueo para el proceso equivocado
description: Los botones de pausa y detener de mi temporizador en la pantalla de bloqueo no hacían nada. Expliqué por qué, monté un rodeo y lo probé. Seis días después seguían sin hacer nada.
---
Tu teléfono está boca arriba en el atril, bloqueado. En la pantalla de bloqueo se ve el temporizador, con dos botones redondos al lado. Alguien hace una pregunta que no entra en tus treinta minutos, así que estiras la mano y pulsas pausa. Los números siguen bajando.

Hasta el 22 de agosto, eso es lo que hacía mi temporizador. Los botones estaban dibujados, y ninguno estaba conectado a nada.

La app es [Rereminder]({app}), un temporizador que suena antes del final además de al final. Mientras está en marcha, iOS lo muestra en la pantalla de bloqueo y en la Dynamic Island, en la parte superior del teléfono. Apple llama a eso una actividad en vivo. Esto va de sus tres botones: pausar, reanudar y detener. Los reparé una vez por una razón que resultó estar al revés, y luego otra vez más.

![Pulsar pausa antes y después del arreglo]({img}/press.gif "El sistema busca el código del botón dentro de la app. Hasta el 22 de agosto no había ninguno que encontrar.")

## Cinco fallos en un mismo sitio

El 16 de agosto repasé la actividad en vivo y encontré cinco fallos apilados unos sobre otros.

No había manera de quitarla. La app guardaba en memoria la referencia a la actividad, así que una vez cerrada no tenía forma de terminar lo que había empezado. Cada vez que salías de la app y volvías a abrirla aparecía una segunda copia, y después una tercera. La descripción de la actividad existía en dos archivos que tenían que coincidir exactamente, y nada se encargaba de que coincidieran.

Y los botones no hacían nada.

Los dos primeros los arreglé preguntándole al sistema qué actividades existen, en lugar de fiarme de la memoria de la app. Los botones necesitaban antes una explicación.

## Una explicación muy ordenada

Esta es la que dejé escrita.

La pantalla de bloqueo no la dibuja la app. La dibuja un pequeño programa aparte que viene dentro de la app, del mismo tipo que dibuja los widgets de la pantalla de inicio. Lo llamaré el widget. La app y el widget son procesos distintos, lo que quiere decir que ninguno puede ver la memoria del otro ni oír sus mensajes internos.

Mis botones, al pulsarlos, enviaban un mensaje interno que decía "pausa el temporizador". Razoné que el código del botón se ejecuta en el widget, ya que ahí es donde está el botón. Un mensaje enviado dentro del widget nunca llega a la app, así que no pasa nada. Encajaba con todo lo que yo podía ver.

Así que construí un paso entre los dos. La app y el widget comparten un pequeño espacio de almacenamiento. Cuando se pulsara un botón, su código dejaría ahí una nota, algo como "detener, pulsado a las 14:02". La app leería la nota la próxima vez que pasara a primer plano. Le puse una caducidad de diez minutos, porque un detener que pulsaste ayer no debe terminar el temporizador que inicias hoy. También hice que la pantalla de bloqueo cambiara al instante, para que el botón no pareciera muerto mientras la nota esperaba.

Escribí siete pruebas para las notas. Comprobaban que una nota se entrega una sola vez, que gana la más nueva y que una vieja se descarta. Pasaron todas. Puse la explicación en un comentario al principio del archivo y en mis notas del proyecto, con una señal de advertencia al lado.

![Lo que yo creía el 16 de agosto y lo que era cierto]({img}/belief.png)

## Seis días después

El 22 de agosto los botones seguían sin hacer nada.

La documentación de Apple para ese tipo de botón tiene una frase que habla exactamente de esto: "el sistema ejecuta la app intent en el proceso de la app. Asegúrate de añadir tu app intent personalizada al target de tu app".

Era lo contrario de lo que yo había escrito. El botón lo dibuja el widget, pero cuando lo pulsas, el sistema va a la app y ejecuta allí el código del botón. En mi proyecto, ese código estaba en una carpeta que solo se compilaba en el widget. La app no lo contenía. Así que el sistema iba a la app, pedía el código y no encontraba nada que ejecutar.

Eso significaba también que mi paso nunca se había usado. Dejar la nota era parte del código del botón, y el código del botón no se ejecutaba en ningún sitio. Durante seis días hubo en la app un arreglo probado y documentado para un problema que no tenía, y no se había ejecutado ni una vez.

Las pruebas habían pasado porque probaban las notas. Escribían una y la volvían a leer, y esa parte funcionaba. Ninguna prueba había pulsado el botón.

![Tres fechas de agosto]({img}/days.png "Las horas son del registro de commits.")

## Dónde mirar

La reparación fue casi nada. Moví el código de los tres botones a una carpeta que comparten los dos programas y añadí una línea al proyecto para que el widget también compile ese archivo. La app lo recibe por defecto. Cuando lo tienen los dos, el sistema usa la copia de la app.

Lo que más valoro es haber encontrado una forma de comprobarlo. Cuando Xcode compila una app, escribe una lista de todas las acciones que la app ofrece al sistema. El widget tiene su propia lista. Antes del arreglo, la lista del widget tenía Pause, Resume y Stop (pausar, reanudar y detener), y la de la app no tenía ninguna de las tres. Para leer eso no hacía falta ninguna teoría sobre procesos. Una lista tenía tres nombres y la otra no tenía ninguno.

![Los botones que figuran en el widget y en la app, antes del arreglo y en una versión reciente]({img}/list.png "Para la fila de abajo busqué en las dos listas de una compilación hecha el 18 de diciembre.")

Dejé esa comprobación escrita en las notas del proyecto como algo que lleva treinta segundos. Es lo primero que hay que hacer si los botones vuelven a quedarse callados.

Debo ser exacto sobre lo que verifiqué ese día. El commit dice que las compilaciones pasaron, que la lista de la app contenía los tres nombres y que las pruebas pasaron. Después dice que el toque real no se pudo confirmar, porque la automatización que uso para el simulador no puede pulsar un botón de la pantalla de bloqueo. Prefiero citarlo tal cual a dejarlo más bonito.

## Lo que valía la pena conservar

Al final las notas sí resultaron útiles, aunque no para el trabajo para el que las hice.

Cuando pulsas un botón en la pantalla de bloqueo y la app no está en pantalla, el sistema despierta la app en segundo plano para ejecutar el código. En ese momento la app está viva, pero todavía no ha montado la pantalla del temporizador, y esa es la parte que sabe pausar. El mensaje interno sale y no hay nadie escuchando.

Por eso el código del botón sigue dejando primero una nota y enviando después el mensaje. Si había algo escuchando, atiende la pulsación y borra la nota. El código del botón mira entonces si la nota ya no está. Si no está, la app se ha ocupado y la pantalla de bloqueo ya muestra la verdad. Si la nota sigue ahí, el código cambia él mismo la pantalla de bloqueo y deja la nota para más tarde.

![Qué hace una pulsación en detener, según el estado de la app]({img}/note.png "La regla de los diez minutos es la del 16 de agosto. Las filas salen del código actual.")

La segunda fila de esa imagen tardó hasta noviembre. Si la app se había cerrado del todo y pulsabas detener, la tarjeta desaparecía de la pantalla de bloqueo y parecía que todo había terminado. Pero las alertas que la app había programado para el final del temporizador seguían programadas, y sonaban a su hora, por un temporizador que habías detenido. Si no abrías la app en diez minutos, además, la nota caducaba. El 25 de noviembre el botón de detener aprendió a cancelar él mismo esas alertas y a esperar hasta que estén canceladas.

## Ocho minutos

Al día siguiente cambié dos cosas más de la tarjeta.

La pantalla de bloqueo usaba su propio verde, naranja y rojo, en botones cuadrados, mientras que la app usaba el tema de color que habías elegido y botones redondos. Si pasabas la vista de una a otra, parecían dos apps distintas. Ahora la tarjeta toma sus colores de la app.

Lo otro era el número. En letra grande, en la pantalla de bloqueo, el tiempo restante decía "8 minutes" (8 minutos). iOS había cambiado la cuenta atrás por una frase, y los segundos habían desaparecido. La vista compacta de la Dynamic Island mostraba el mismo temporizador como "9:10" en ese mismo momento. Cambié la forma en que la tarjeta pide el tiempo, y ahora deberían ser minutos y segundos en todas partes.

![El número grande de la pantalla de bloqueo antes y después]({img}/minutes.png)

Digo "deberían" porque ese commit termina igual que el anterior. Los colores los comprobé en una captura de pantalla. El simulador empezó a fallar antes de que pudiera ver en pantalla la nueva cuenta atrás.

## Uno más de lo mismo

El 2 de diciembre, mientras limpiaba código sin usar, borré una cuarta acción de botón. Debía abrir la app desde una alarma, y tenía el mismo fallo que habían tenido las otras tres. Solo se compilaba en el widget, así que nunca había funcionado.

El arreglo del 22 de agosto corrigió también tres comentarios del código. Los tres decían que los botones se ejecutan en el widget. El más reciente lo había escrito yo mismo, seis días antes, para explicar el rodeo.

[Rereminder]({app}) se descarga gratis. Inicia un temporizador, bloquea el teléfono y pulsa pausa. Si los números siguen bajando, me gustaría saberlo.
