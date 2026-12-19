---
title: Un metrónomo al que le puedes hablar
description: Desde la primera versión arrancaba cuando yo se lo decía. Averiguar qué no debía oír, y evitar que el micrófono lo hiciera cerrarse, me llevó el resto del año.
---
Terminas un pasaje difícil, alguien en la sala dice en inglés "that was good", y el metrónomo empieza a sonar.

No está embrujado. Está atento a unas pocas palabras cortas en inglés, y una de ellas es "go". Hay un "go" al principio de "good".

Yo hago [Not My Tempo]({app}), un metrónomo que manejas con la voz, para que tus manos puedan quedarse en el instrumento. Di "start" y arranca, di "faster" y sube cinco. Eso sí, un micrófono es algo extraño sobre lo cual construir un metrónomo. Lo oye todo, y puede desaparecer mientras lo estás usando. Casi todo lo que he aprendido desde junio tiene que ver con esos dos problemas.

![Lo que hace la app cuando alguien dice siete frases corrientes]({img}/words.png "Reescribí las reglas de palabras de la app como un pequeño script y se las fui dando palabra por palabra. Aquí las reglas de junio y las de hoy dan las mismas respuestas.")

## Qué cuenta como orden

La primera versión es del 18 de junio. La app guarda una lista de palabras para cada orden y las busca en cualquier parte de lo que ha oído hasta ese momento. No espera al final de la frase, porque un metrónomo que se lo piensa un segundo antes de detenerse no sirve de mucho.

Esas dos decisiones lo hacen rápido, y las dos lo hacen asustadizo. Encuentra "up" en "supper" y "play" en "playing". Si dices "stop playing so loud", se detiene, y luego arranca otra vez.

Lo primero que arreglé fue algo más pequeño. Para cerrar una página de ayuda podías decir "done". El reconocedor de voz a menudo oía "done" como "down", así que había dejado que "down" también cerrara páginas. Pero "down" es un sonido corto y apagado, y el ruido de la sala bastaba para producirlo. La página de ayuda se cerraba sola una y otra vez. Quité esa regla al día siguiente. "Close", "okay" y "exit" se quedaron, porque son más difíciles de oír mal.

En la misma lista había un error más tonto. También había puesto palabras en coreano, para que pudieras decir "start" en coreano. El reconocedor que había detrás de la lista estaba configurado en inglés. Jamás habría podido transcribir una palabra coreana, así que esas entradas jamás habrían podido coincidir con nada. Salieron el 22 de junio, después de cuatro días prometiendo algo imposible. Las órdenes en tu propio idioma sí llegaron el 6 de noviembre, esta vez con un reconocedor para cada idioma. El inglés sigue siendo el predeterminado.

## Oyó una orden y se quedó sordo

Escuchar todo el tiempo tiene su propio problema, y no es de palabras.

Una vez que la app ha obedecido a "faster", tiene que olvidarlo, o encontraría el mismo "faster" un momento después. Así que tras cada orden tira la transcripción y empieza una nueva. Pero cerrar la anterior cuenta como un error. Mi código trataba un error como un motivo para empezar de cero. Empezar de cero cerraba la nueva, lo cual también era un error.

Siguió dando vueltas así todo el tiempo que la app estuviera abierta, y el resultado era un metrónomo que obedecía tu primera palabra y nunca oía otra. Ahora cada ronda de escucha lleva un número, y una queja de una ronda vieja se ignora.

Eso ya estaba arreglado en la primera versión que subí al repositorio. El siguiente llegó más lejos.

## El cierre justo después de decir que sí

El 3 de julio arreglé un cierre inesperado con el que se había topado la revisión del App Store. Habían hecho lo más normal que se puede hacer con una app nueva. La instalaron, la abrieron y permitieron el micrófono.

Cuando mi app se abre, prepara el sonido. En un primer arranque eso ocurre antes de que te hayan preguntado por el micrófono, así que todavía no hay permiso y la preparación puede fallar en silencio. Luego aparece la pregunta, tocas Permitir, y la app va a conectarse al micrófono que cree tener.

Para conectarse, primero pide una descripción del sonido que está a punto de recibir: cuántas muestras por segundo, cuántos canales. La respuesta fue cero y cero. iOS no acepta una conexión a un micrófono así, y tampoco devuelve un error que puedas manejar. Termina la app.

En un teléfono que ya había dicho que sí una vez, nada de esto ocurre. Por eso solo aparecía en una instalación nueva.

Ahora la app vuelve a preparar el sonido después de que lo hayas permitido, y mira la descripción antes de conectarse. Si dice cero, la pantalla te avisa de que la voz no está disponible, y el metrónomo sigue adelante sin ella.

## Detenerlo era peor

Dos días después estaba arreglando el otro extremo. Con compás de 6/8, tresillos y un tempo lento, decir "stop" mataba la app todas las veces.

Este no tenía nada que ver con el sonido. Mientras suena, la app dibuja una pelota que oscila pasando por unos puntos marcados, uno por cada clic. Cuando te detienes, el dibujo se desvanece durante un instante. Por un fotograma, el metrónomo ya se había detenido y había vuelto al principio, mientras el dibujo todavía recordaba en qué pulso estaba. Tomó el principio y le restó el pulso.

![Qué punto pidió el dibujo, según el pulso en el que te detuviste]({img}/stop.png "Calculado a partir del código del 3 de julio, para el primer fotograma después de detenerse.")

Si te detienes en el primer pulso, te libras. En cualquier otro, el dibujo pide el punto número -3 o algo peor. La mitad ruidosa de la app había hecho su trabajo, y la decoración la tumbó.

Aquella fue una versión de estabilidad. Repasé todos los demás lugares que podían terminar la app y los cerré también. Pensé que lo del micrófono estaba resuelto.

## Detenerlo con el propio instrumento

La voz tiene un hueco que ninguna lista de palabras arregla. No puedes decir "stop" con una trompeta en la boca.

El 12 de octubre añadí una segunda entrada. Grabas una frase corta con tu instrumento, de dos a cinco notas, y a partir de entonces tocarla arranca o detiene el clic. La app ya tenía el micrófono y un afinador capaz de nombrar una nota, así que la parte nueva era decidir cuándo una nota va dirigida al metrónomo.

![Pasan notas cortas, y luego dos notas sostenidas detienen el metrónomo]({img}/signal.gif "Una ilustración, ejecutada con las reglas de notas de la app y notas inventadas. Las mismas dos alturas pasan varias veces antes de quedar sostenidas.")

Una nota tiene que sonar durante 0.3 segundos para contar, la siguiente tiene que venir poco después, y la octava tiene que coincidir. Mi nota en el código dice que las notas rápidas de paso nunca cumplen, y es verdad. Pero no toda la música es rápida.

Mientras escribía esto copié esas reglas en un script y le di una melodía sencilla con mi y do uno junto al otro, las mismas dos notas que la señal.

![Cuántas veces una melodía sencilla disparó la señal en ocho tempos]({img}/tune.png "Notas hechas por computadora, con las reglas de la propia app. Un instrumento real en una sala real será distinto.")

A 180 pulsos por minuto la melodía pasa sin que nada ocurra. A 120 dispara la señal las dos veces. Así que si estás practicando despacio, la señal segura es una que no esté en la pieza. La pantalla donde la grabas todavía no te lo dice.

## El mismo cierre, de tres maneras más

En noviembre estaba de vuelta en el mismo lugar del código. iOS terminaba la app por la misma razón, por rutas diferentes.

El 7 de noviembre me ocupé de los auriculares. Si conectas unos mientras la app está escuchando, el micrófono cambia al que tienes en la oreja, y ese tiene otra descripción. Mi app seguía con la anterior. El 23 de noviembre arreglé un caso en el que el sonido todavía se estaba preparando cuando la app preguntaba, de modo que la descripción era correcta al leerla y errónea un momento después.

El 6 de diciembre repasé los informes de fallos de los teléfonos de la gente y encontré el último hueco. El arreglo del 7 de noviembre solo funcionaba mientras la app estaba escuchando. Si conectabas tus auriculares, o te subías al auto, mientras estaba callada, la app ignoraba la novedad. La siguiente vez que pulsabas Listen, se conectaba usando lo que recordaba.

![Cuatro fechas, lo que ocurrió y qué micrófono estaba describiendo la app]({img}/four.png "Cuatro maneras de quedarse con una descripción caducada de un micrófono.")

Cuatro arreglos, y cada vez la app estaba describiendo un micrófono que ya no estaba ahí. La comprobación de julio preguntaba si la descripción era cero. No preguntaba si seguía siendo cierta.

Así que ahora no conserva nada. Cada vez que empieza a escuchar, la app construye toda la parte de audio desde cero y pregunta qué hay conectado en ese momento. Es un poco derrochador. Todavía no tengo suficientes informes para decir que fue el último.

## Lo que todavía oye mal

"Good" sigue arrancando el metrónomo mientras escribo esto. Lo descubrí al hacer la primera imagen de este texto, porque las pruebas que tengo solo comprueban que las palabras correctas funcionen, y funcionan.

Importa menos de lo que parece. Si el clic ya está sonando, "start" no hace nada. Tras tres minutos sin ninguna orden, la app deja de escuchar por sí sola. Y hay un botón para taparle los oídos antes de que empiece la conversación.

![Not My Tempo sonando, y las órdenes que muestra cuando dices help]({img}/app.png "Di “help” y cada parte de la pantalla muestra las palabras a las que responde.")

[El metrónomo, las órdenes de voz y la señal con el instrumento son todos gratis]({app}). Cuando haga algo que no le pediste, mira la línea que hay encima de los botones. Muestra las palabras que cree haber oído, y esa suele ser toda la explicación.
