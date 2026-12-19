---
title: Una lección de idiomas que puedes tomar con las dos manos en el volante
description: Construí un modo para practicar un idioma mientras conduces. La pantalla del auto desapareció en 41 minutos. El micrófono, el silencio y la elección de las frases llevaron mucho más tiempo.
---
Una app de idiomas suele necesitar tus ojos. Lees la frase, tocas la respuesta, miras la puntuación. En un auto no puedes hacer nada de eso, y una voz que te lee frases durante cuarenta minutos tampoco es practicar. Practicar significa que tienes que contestar algo, y alguien tiene que saber cuándo dejar de hablar y darte el turno.

[Malmun]({app}) es una app para iPhone con la que se practican conversaciones triviales en seis idiomas. La mayor parte ocurre en la pantalla: eliges una escena, alguien habla, tú respondes. El 18 de octubre añadí una parte sin pantalla alguna. Se llama Commute Mode (modo trayecto), y así es como se construyó, sobre todo quitando cosas.

![El orden de una frase en Commute Mode y lo que muestra la pantalla del auto en cada paso]({img}/turn.gif "Una frase de la app, «Di mana toilet?». Las pausas tienen la duración real que la app te da para esta frase.")

## La pantalla del auto duró 41 minutos

El primer commit entró a las 22:19 de esa noche. Reproducía una escena en voz alta, seguía con la pantalla bloqueada y respondía a los botones del volante: siguiente frase, una vez más, pausa. Siri podía iniciarlo y detenerlo, así que una automatización de Atajos podía arrancarlo cuando el teléfono se conectara al auto.

También tenía una pantalla propia para CarPlay, una lista de escenas que podías tocar en la pantalla del auto. A las 22:43 escribí una nota sobre lo que hacía falta. Una app solo puede poner su propia pantalla en CarPlay después de que Apple le conceda un permiso especial, y la nota enumeraba los pasos para pedirlo.

A las 23:00 borré la pantalla, los ajustes que la acompañaban y la nota. El commit dice por qué en una línea: reproducir desde el teléfono, conectado al auto por Bluetooth o CarPlay, es suficiente.

![Commits de la noche del 18 de octubre]({img}/evening.png "Horas del registro de commits. La pantalla del auto entró a las 22:19 y salió a las 23:00.")

Lo que quedó fue todo lo que funciona sin pedirle nada a nadie. Un auto ya muestra lo que esté reproduciendo tu teléfono, y sus botones ya envían siguiente y anterior. Así que la frase en la que estás se convierte en el «título de la canción» en la pantalla del auto, y el volante controla la lección. No necesitaba una pantalla en el auto. El auto ya tenía una, y ya sabía qué hacer con el audio.

En esos 41 minutos pasó algo más. La nueva pantalla de Commute Mode en el teléfono se congeló. Cada vez que se redibujaba, construía desde el disco copias nuevas de tus frases guardadas y tus listas de palabras, y volvía a contar todas las escenas. Eso quedó arreglado a las 22:42, antes de que desapareciera la pantalla del auto.

## Cuándo quedarse callado

Lo difícil de una lección sin pantalla es el silencio. Mira la animación de arriba. Cada frase que te toca decir va así. Oyes lo que significa en tu propio idioma. Luego un breve tintineo de dos notas. Luego nada, mientras lo intentas. Después la respuesta, despacio. Después otra pausa para repetirla. Y la respuesta una vez más a velocidad normal.

¿Cuánto debería durar esa «nada»? Si es muy corta, te cortan a media palabra. Si es muy larga, el auto se queda en silencio y te preguntas si la app se ha cerrado. La app lo calcula a partir de la longitud de la frase. Empieza en 1.5 segundos y añade 0.09 segundos por carácter, o 0.35 en los idiomas que se escriben sin espacios, como el japonés y el chino. Nunca baja de 2.5 segundos ni pasa de 8. «Di mana toilet?» recibe 2.85. Hay un ajuste por si te resulta demasiado rápido.

El silencio causó un problema propio. A una app de iPhone que deja de sonar en segundo plano la pueden poner a dormir. Por eso, todo el tiempo que el modo está en marcha, la app reproduce en bucle un segundo de silencio por debajo de todo. Nunca lo oyes. Está ahí para que llegue la siguiente frase.

La pantalla del auto también tiene que guardar un secreto. Mientras es tu turno, muestra el significado y las palabras «Say it» (dilo). La respuesta solo aparece después de que lo hayas intentado.

## El micrófono en el auto

A las 23:29 de esa misma noche, Commute Mode empezó a escuchar. Dices la frase y te dice si la acertaste. También puedes hablarle: siguiente, otra vez, más despacio, más rápido, siguiente escena, para.

El micrófono obvio es el del auto. El auto tiene uno para las llamadas, y está más cerca de tu boca. Pero cuando una app abre el micrófono de un auto conectado por Bluetooth, la conexión pasa a modo de llamada telefónica en los dos sentidos. La voz de la que estás aprendiendo sale por los altavoces como una mala línea de teléfono, y la gracia de todo era oírla con claridad.

![Dos maneras de conectar un teléfono y un auto para practicar la voz]({img}/route.png "A la izquierda, lo que pasa con el micrófono del auto. A la derecha, lo que hace la app.")

Así que la app los separa. El sonido va al auto igual que la música, con toda la calidad. Para escuchar se usa el micrófono del propio teléfono, esté donde esté. Queda más lejos, pero solo tiene que captar frases cortas y palabras sueltas.

Escucha con dos oídos a la vez. Uno escucha en el idioma que estás aprendiendo, para comprobar tu frase. El otro escucha en tu propio idioma, por si hay órdenes. Una orden solo cuenta si es corta, de tres palabras como mucho, así que una frase de práctica que casualmente contenga «siguiente» no se salta nada. Cuando el teléfono puede hacer el reconocimiento por sí mismo, lo hace, y no se envía nada a ninguna parte.

Justo pasada la medianoche hubo un arreglo más. Decirle al teléfono «ahora quiero reproducir y grabar» lleva un momento, y yo lo hacía en el hilo principal, el que dibuja la pantalla. El sistema avisó de los tirones. Ahora cada uno de esos cambios pasa por una cola aparte, y la app se lo salta si las cosas ya están como deben.

## Lo que se rompió después

La mayoría de lo que se rompió después tenía que ver con el micrófono.

El 29 de octubre repasé los informes de fallos de la versión 1.0.4. Uno era de la pantalla normal de práctica de voz, no de Commute Mode. Si el teléfono no podía abrir el micrófono en ese momento, la entrada informaba de un formato de cero hercios y cero canales. Pedirle que escuche eso lanza un error que tumba la app entera. Commute Mode ya lo comprobaba. Desde el primer día se había negado a escuchar un micrófono de cero hercios, así que el arreglo fue copiar esa comprobación.

Ese mismo día apareció un error propio de Commute Mode. Si alguna vez se encontraba sin nada que reproducir, su bucle daba vueltas y vueltas sin esperar nunca, y mientras tanto ocupaba el hilo principal.

Luego, el 15 de noviembre, arreglé un tercero. Justo después de que cambien los ajustes de audio, el formato del micrófono puede estar todavía poniéndose al día. Si lo preguntas en ese momento y escuchas en ese formato, los dos pueden no coincidir, y la app se cierra. El mismo error había hecho caer otra de mis apps, una de solfeo a primera vista. Commute Mode también lo tenía. Ahora comprueba el formato real del hardware y deja que el sistema elija el formato en que escucha.

## No frases nuevas, sino las que fallaste

Durante las primeras seis semanas el modo predeterminado se llamaba «mezclarlo todo». Tomaba una conversación, luego una situación, luego un grupo de tus propias frases, luego un grupo de palabras, y vuelta a empezar. Suena justo, y significaba que buena parte del viaje se iba en cosas que nunca habías visto.

Piensa en cómo es eso sin pantalla. Oyes el significado de una frase que no conoces, tienes dos segundos y medio, y no puedes mirarla.

El 30 de noviembre cambié el predeterminado a repaso. Encima de ese código hay un comentario: el trayecto no es un lugar para aprender cosas nuevas. Es donde se asienta lo que has aprendido.

![Las primeras ocho escenas para la misma persona, con la regla antigua y con la nueva]({img}/order.png "Las dos listas son el resultado de las dos reglas de la app, ejecutadas con la misma persona inventada.")

El repaso empieza por las frases que intentaste en el auto y no te salieron. La app ahora las recuerda, hasta 60 por idioma. Cuando dices una bien, sale de la lista. Después vienen las conversaciones que ya practicaste, primero las más antiguas, y luego tus frases guardadas y tus listas de palabras. Si todavía no hay nada que repasar, porque acabas de instalar la app, empieza por las conversaciones básicas.

## Cómo es ahora

![La pantalla de Commute Mode en el teléfono]({img}/screen.png "La pantalla del teléfono mientras es tu turno. En el auto no necesitas mirarla.")

Puedes decirle a Siri «Start commute practice in Malmun» (empieza la práctica de trayecto en Malmun), o configurar el teléfono para que arranque cuando se conecte a tu auto. A partir de ahí, el volante y tu voz lo hacen todo. Commute Mode es gratis para tres escenas al día, y Malmun Pro lo hace ilimitado.

Sigue sin haber un icono de Malmun en la pantalla del auto. Nada en el auto lo ha necesitado.

[Malmun está en el App Store]({app}). Elige el idioma que quieres aprender, prueba primero un par de escenas en el sofá, y el auto tendrá algo que repasar de camino a casa.
