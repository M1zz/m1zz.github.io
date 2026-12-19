---
title: El botón del Centro de control que no hacía nada, en cuatro arreglos
description: Añadí un botón de nota rápida al Centro de control del iPhone. Al pulsarlo no pasaba nada, y sin ningún error. Tres arreglos repararon algo real cada uno, y ninguno era el motivo.
---
Desliza hacia abajo desde la esquina de un iPhone y aparece el Centro de control: la linterna, el temporizador, el volumen. Desde iOS 18, las apps también pueden poner ahí sus propios botones. El 18 de junio añadí uno. Decía Quick Note (nota rápida) y tenía un pequeño bloc de notas. Podías añadirlo y podías pulsarlo.

Al pulsarlo no pasaba nada. Ni error, ni mensaje, ni app que se abriera. La pulsación simplemente desaparecía.

Hago [ClipKeyboard]({app}), un teclado para las cosas que escribes una y otra vez. El botón tardó diecinueve días y cuatro commits en funcionar, y los tres primeros fueron, cada uno, un buen arreglo para otro problema.

![Dibujo del botón al pulsarlo, antes y después del arreglo]({img}/tap.gif "Un dibujo, no una grabación de pantalla. A la izquierda, la pulsación no llega a ningún sitio. A la derecha, la app abre su hoja de nota.")

## Para qué era el botón

La idea vino con una función que añadí esa tarde, la nota rápida. Ves algo que querrás conservar, un código de reserva o una dirección que alguien acaba de leer en voz alta, y lo apuntas deprisa. Va a una bandeja de entrada dentro de la app. Más tarde decides si se convierte en un fragmento de verdad, con su propia tecla en el teclado, o si se tira.

Algo así solo sirve si es más rápido que abrir la app y buscar la pantalla correcta. Por eso el mismo commit añadió tres entradas que se saltan la pantalla de inicio de la app: el menú Compartir, Siri y Atajos (que cubre también el botón de acción) y el botón del Centro de control.

Todo el trabajo del botón era abrir ClipKeyboard y dejarte delante de una nota vacía.

## Arreglo uno: la app se abre pero no va a ninguna parte

A las 2:38 de la madrugada siguiente hice el commit del primer arreglo. Describe el botón como «la app se abre, luego pasa a la bandeja, sin respuesta». Es decir, yo creía que la app se abría y que lo que fallaba era la segunda mitad, ir a la pantalla correcta.

Así que el botón dejó de intentar mover nada. En su lugar dejaba una pequeña marca en un almacenamiento que comparten el botón y la app. Cuando la app pasa a estar activa, busca la marca y, si está, muestra la hoja de nota. También cambié el nombre del botón de «ClipKeyboard Inbox» (bandeja de entrada) a «Quick Note», y su icono, de una bandeja a un bloc de notas con un signo más.

La idea de la marca era buena y hoy sigue en la app. No hizo que el botón funcionara.

## Arreglo dos, dieciocho minutos después: la app no se abre

A las 2:56 hubo otro commit, y el diagnóstico se había dado la vuelta. Ahora el síntoma era «la app no se abre en absoluto al tocar el control». El interruptor de siempre que dice «abre la app cuando esto se ejecute» no funcionaba desde el Centro de control.

Así que lo cambié por un enlace. La app ya tenía su propia dirección, con forma de dirección web, la que usaba su widget de la pantalla de inicio para abrirla, y se sabía que ese camino funcionaba. Ahora el botón le daría a iOS el enlace clipkeyboard://quicknote, y la app vería la palabra «quicknote» y abriría la hoja de nota.

El commit termina diciendo que el recorrido se comprobó en el simulador y que el sistema le entregó bien el enlace a la app. Era verdad, y no importaba. Dieciocho días después, una de las notas que escribí tras el arreglo de verdad dice claramente que no hay que fiarse del Centro de control del simulador y que los controles se comprueban en un teléfono real. En un teléfono real, esta versión hizo algo nuevo y extraño. La app aparecía un momento y se volvía a cerrar.

## Arreglo tres, 5 de julio: el mensaje llega demasiado pronto

Dos semanas después volví a ello con una tercera explicación. Cuando la app no está en marcha, el enlace la despierta, y la app se envía a sí misma un mensaje interno que dice «muestra la hoja de nota». Pero la pantalla de la lista, la que escucha ese mensaje, todavía no está lista, así que el mensaje sale y no lo recibe nadie.

Esa carrera era real, y la arreglé haciendo las dos cosas a la vez. El botón pone la marca del arreglo uno y la app envía también el mensaje, así que, arranque como arranque la app, hay algo esperando a la pantalla cuando esté lista. El mismo commit encontró la misma carrera en la acción de Siri y Atajos que abre la bandeja, y también la arregló.

Seguía sin ser el motivo por el que el botón no hacía nada.

## Los dos motivos de verdad, 7 de julio

A las 2:01 de la madrugada del 7 de julio, el mensaje del commit empieza con «dos causas de fondo», y a ninguna de las dos podría haber llegado arreglando el recorrido interno de la app, porque ninguna dejaba que ese recorrido llegara a ejecutarse.

![Los métodos probados en un iPhone real y lo que hizo cada uno]({img}/tries.png "De la tabla de diagnóstico que escribí esa noche. La línea en negrita es la que funciona.")

El truco que lo resolvió fue un botón de prueba que no abría nada. Hice un simple interruptor de encendido y apagado y lo puse en el Centro de control. Los interruptores se ejecutan en segundo plano, sin hacer ruido, y este funcionó. Así que la acción del botón podía ejecutarse. Lo que fallaba era toda versión que pidiera traer la app al frente.

El primer motivo es un cambio en iOS. El antiguo interruptor de «abre la app cuando esto se ejecute» quedó marcado como obsoleto en las herramientas de iOS 26, con una nota que pedía usar un ajuste nuevo. Un botón hecho con las herramientas nuevas que solo usara el interruptor antiguo era, en la práctica, un botón de segundo plano que no sabía que tenía que abrir algo.

El segundo motivo es el que yo nunca habría adivinado. Una acción que trae una app al frente no se ejecuta en el pequeño programa aparte que dibuja los widgets y los botones del Centro de control. Se ejecuta dentro de la propia app. Mi acción solo existía en el programa del widget.

![Esquema de un toque que pasa por iOS hasta la app, que no tenía la acción]({img}/process.png "Simplificado. Antes del 7 de julio la app no tenía copia de la acción, así que iOS no tenía dónde ejecutarla.")

Piensa en un edificio con dos recepciones. El botón vivía en una. iOS llevó la petición a la otra, la que se encarga de «abrir la app», y esa recepción nunca había oído hablar de ella. No se quejó. Simplemente no hizo nada. Las notas que escribí esa noche dicen justo eso: con la acción solo en el widget, el sistema no encuentra dónde ejecutarla y el toque se ignora en silencio.

Así que ahora la misma acción vive en los dos sitios, con el mismo nombre, y un comentario al principio de cada archivo le dice a quien edite uno que edite también el otro.

Había una tercera cosa en medio, que no era una causa sino una trampa. iOS recuerda cada botón del Centro de control por una cadena que lo identifica. Mientras yo cambiaba la acción que había debajo, el botón que la gente ya había añadido seguía apuntando a la versión antigua y moría en silencio. El arreglo es darle al botón un identificador nuevo, y por eso el nombre en el código termina en v4. En el historial de commits salta directamente del nombre original a v4. Los dos intermedios fueron intentos que nunca llegaron a un commit. Quien tuviera el botón antiguo tuvo que quitarlo y volver a añadirlo.

Esa misma noche la función ganó dos puertas más que no dependen para nada del Centro de control: un widget de nota rápida para la pantalla de bloqueo y otro para la de inicio. Al tocar un widget, la app se abre con un enlace normal, y en la tabla de esa noche ese camino figura como que funciona siempre.

## Lo que tenían en común los tres arreglos

Viendo los cuatro commits uno al lado del otro, ninguno de los primeros era un descuido.

![Los cuatro arreglos a lo largo de diecinueve días, qué suponía cada uno y qué pasó]({img}/fixes.png "Los resultados se han cotejado con el mismo método en la tabla de pruebas del 7 de julio.")

Cada uno encontró una debilidad real en cómo la app maneja que la abran desde fuera: un cambio de pantalla que no era fiable, un enlace que era más seguro que un interruptor, un mensaje que podía llegar antes de que alguien escuchara. Los tres arreglos siguen en el código, y son la razón de que la hoja de nota aparezca siempre ahora que la app por fin se abre.

Lo que tenían en común era dónde miraban. Todos daban por hecho que se llegaba a la app y se preguntaban qué pasaba después. La pulsación nunca llegaba tan lejos. Yo estaba arreglando la segunda mitad de un viaje que fallaba en el primer paso y, sin un error por ninguna parte, nada me decía en qué mitad estaba.

## La regla que quedó

El siguiente botón del Centro de control que hice, en agosto, copia un valor guardado al portapapeles sin abrir la app. Su archivo empieza con un aviso: no lo conviertas en una acción que «traiga la app al frente», porque en cuanto abre la app deja de tener razón de ser. Y dice que no se ponga una copia en la app, porque, a diferencia de la nota rápida, nunca se ejecuta ahí.

Su identificador termina en v1. El comentario de encima dice que hay que subir ese número cada vez que cambie la acción, porque un registro muerto ya causó una vez en esta app un accidente de «lo pulsas y no pasa nada», y señala el botón de nota rápida como motivo. El botón que añadí en octubre, que pone lo que acabas de copiar en la fila Recent (recientes) del teclado, tiene el mismo v1 y la misma nota.

La nota rápida sigue en [ClipKeyboard]({app}), en el Centro de control y en la pantalla de bloqueo. Si añadiste el botón antes de julio y sigue sin hacerte nada, quítalo y vuelve a añadirlo. Es lo único que no puedo hacer por ti.
