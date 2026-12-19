---
title: Enseñar a hablar a una piedrecita
description: Le puse a una app de diario un personaje que habla primero. Durante un día y medio, la mayoría de la gente no lo habría oído nunca.
---
Un teléfono en silencio sobre una mesa, con una piedrecita redonda en la pantalla. La piedra te está escribiendo un mensaje, y cada letra debería llegar con un pequeño murmullo, como si fuera mascullando las palabras. Las letras aparecen. No hay murmullo.

El registro de mi computadora decía que el murmullo estaba sonando. Veintiséis sonidos por segundo, ningún error.

La app es [Mochimo]({app}), un diario que llevas conversando con un pequeño personaje. A finales de julio era una app más antigua que estaba rehaciendo en torno a una sola regla: no eres tú quien le cuenta tu día, es ella la que te habla primero. Eso significaba que el personaje necesitaba una manera de hablar, y a eso le dediqué tres días. Esto es lo que salió mal con el sonido, con el tacto y, al final, con las palabras.

![Tres días de trabajo en la voz y las palabras de la piedrecita]({img}/three-days.png "Del 27 al 29 de julio, según las horas de los commits. Solo los que aparecen en esta historia.")

## Por qué habla primero

La app antigua te pedía que anotaras éxitos y fracasos, y hasta enviaba un recordatorio para que no dejaras para después el escribirlos. Al rehacerla, todo eso se fue. No deberías tener que abrir una app y anunciar que fracasaste. La app puede mirar lo que has escrito, notar que algo se quedó callado y mencionarlo.

Así que la primera versión, la mañana del 27 de julio, tenía una piedrecita con cara. Por la tarde sus frases pasaron a globos de diálogo. Una respuesta que aparece al instante se lee como un contestador automático, así que la piedrecita espera un momento y luego escribe, letra por letra.

Lo que no debe hacer es leer las frases en voz alta. Una voz sintética casi humana resulta desagradable de un modo en que una voz sin sentido no lo es. Las notas de diseño señalaban a los animales de Animal Crossing, que parlotean con retazos rápidos de sonido que siguen el texto y no significan nada. Las palabras las lees, y el ruido te dice que alguien las está diciendo.

## Ir más despacio no bastaba

A las 16:50 cada letra llegaba con un sonido diminuto y una vibración diminuta. Escritura, sonido y tacto quedaron atados entre sí para que no pudieran desfasarse.

Iba a 26 letras por segundo. Eso es una impresora.

La bajé a la velocidad de alguien que escribe con calma, y con eso solo no mejoró. Las letras espaciadas de manera uniforme suenan a máquina a cualquier velocidad. Así que ahora el intervalo entre letras varía, de 0.7 a 1.35 veces el básico, y la piedrecita se detiene a tomar aire después de una coma y más tiempo después de un punto.

![La misma frase escrita con tres reglas]({img}/talk.gif "El saludo de la piedrecita con las tres reglas que probé en 21 minutos. Cada marca azul es una letra que hace un sonido. Entonces la app solo estaba en coreano, así que esta frase es una traducción.")

Once minutos después volví a acelerarla, a 12 o 13 letras por segundo, y acorté las pausas en proporción. Si solo se aceleran las letras, la frase corre y luego se queda colgada en cada punto. Esos números siguen en la app.

## Toques que se acababan tras una frase

La vibración era más difícil de juzgar, porque el simulador de iPhone en Mac no puede vibrar en absoluto. Hay que tener un teléfono de verdad en la mano.

Los primeros toques eran suaves y tan débiles que podían pasar inadvertidos. Cambié a un sistema de más bajo nivel que permite definir lo nítido que es un toque además de su fuerza, y los hice cortos y secos, más parecidos a una tecla de un teclado.

Entonces funcionaron exactamente durante una frase. La primera oración de la piedrecita te daba golpecitos en la mano, y a partir de la segunda no había nada.

El sistema de vibración tiene un motor y un patrón que se ha cargado en él. El motor se detiene cada vez que el sonido del teléfono cambia de manos, y en esta app eso pasa todo el tiempo, porque la piedrecita hace ruido y tú puedes contestar con la voz. Mi código notaba que el motor se había detenido y lo arrancaba de nuevo. Pero el patrón se había desechado junto con él, y yo no había cargado uno nuevo.

![Lo que estaba funcionando y lo que faltaba después de la primera frase]({img}/silent-taps.png "El motor volvió. Lo que debía reproducir, no.")

A partir de ahí, cada letra le pedía a un patrón inexistente que se reprodujera, y pedirle a la nada que se reproduzca no es un error. El motor estaba en marcha. El código llegaba hasta el final. Lo arreglé a las 17:36 cargando otra vez el patrón cada vez que el motor se reinicia.

Ya que estaba ahí, noté que tus propios globos aparecían sin ningún toque. Solo se podía sentir un lado de la conversación. Ahora dan un toque, un poco más fuerte.

## La voz que nadie podía oír

El sonido tenía un problema del mismo tipo, y no lo arreglé hasta las 00:46 del 29 de julio.

Había dos razones por las que la piedrecita parecía no tener voz. La primera era sencilla. Había elegido el ajuste educado para el sonido, el que obedece al interruptor de silencio. Mucha gente tiene el teléfono siempre en silencio. Nunca oirían a la piedrecita, y no sabrían que había algo que oír.

La segunda razón era que, incluso con el sonido activado, aquello no era una voz. Estaba generando un tono con algunos armónicos mezclados, junto a un comentario que afirmaba que los armónicos lo harían sonar como una voz. Sonaba como un pitido.

Las notas de diseño decían cómo hacerlo desde el principio: tomar voz sintetizada de verdad, cortarla en trozos, cambiarle el tono y reproducirla rápido. Yo había escrito en el código un comentario diciendo que seguía ese método, encima de un código que no lo seguía.

Así que ahora, cuando la app se abre, hace que la voz coreana del sistema diga siete sílabas cortas, "da", "ri", "mu" y otras así. De cada una corta una astilla del comienzo, 55 milésimas de segundo. Un poco más y se oye la sílaba, y entonces la piedrecita está diciendo "da". Cada letra en la pantalla elige una de las astillas, según su consonante inicial si es coreano, y la reproduce más aguda y más rápido.

![El sonido que hace una letra, en tres versiones]({img}/grain.png "La primera es el tono de la fórmula de la app. Las otras dos son la sílaba 'da' de la voz coreana de Mac, cortada con las reglas de la app.")

Incluso eso se quedó mudo dos veces mientras lo construía. En un caso, el generador de voz fue eliminado de la memoria en el momento en que le pedí que hablara, así que la respuesta nunca llegó. En el otro, a un conversor le dijeron "ese es el final" después del primer fragmento y descartó el resto, lo que dejó entre 4 y 9 milisegundos de cada sílaba. Ninguno de los dos informó de un problema.

A la 01:27 ya lo había hecho más redondo: un tono más grave, un poco más lento, sin las frecuencias altas, y cada astilla entrando y saliendo poco a poco en lugar de quedar cortada de golpe.

También cambié el sonido a un ajuste que suena aunque el teléfono esté en silencio. No interrumpe tu música, y hay un interruptor para ello en los ajustes de la app. Pero si prefieres que se quede callada en una reunión, ese es el interruptor que hay que usar.

## Lo que dice en realidad

Una voz también hace que escuches las palabras, y algunas estaban mal.

La tarde del 28 descubrí que la piedrecita se repetía. Decía que habías alcanzado tu meta, y luego empezaba su pregunta diciéndote que habías alcanzado tu meta. En dos pantallas separadas eso está bien. En dos globos, uno tras otro, suena a alguien que no está prestando atención.

Más tarde, esa misma noche, pasó lo contrario. "Ayer dijiste 'simplemente fue difícil'. ¿Cómo te fue con eso?" ¿Con qué? Te citaba y se olvidaba de decir de qué meta habías estado hablando.

Un personaje que abre con la misma frase todos los días se convierte en un cartel en la pared, así que a la mañana siguiente le di a cada frase varias versiones. No cambian al azar. La fecha y la meta deciden cuál te toca, de modo que si cierras la app y vuelves, la piedrecita no ha cambiado sus palabras.

Lo último fueron los modales. El coreano tiene una forma cortés de hablar y otra informal para la gente cercana. Para una app que pregunta por un día que salió mal, esa distancia importa. A algunas personas la cortesía las protege, y para otras es un muro.

Parece algo que se podría automatizar, ya que las frases corteses a menudo solo terminan en una sílaba de más.

![Tres frases corteses, la regla aplicada a ellas y lo que diría un amigo]({img}/manner.png "Los tres ejemplos que dejé en el código como advertencia.")

La regla acierta con la mayoría de las frases y falla con unas pocas, y estas frases las lees cuando estás en tu peor momento. Así que escribí a mano las dos versiones de cada frase. La piedrecita empieza siendo cortés, porque apenas te conoce, y nunca cambia por su cuenta. Puedes cambiarlo en los ajustes, y tus propias respuestas cambian con ello. Esa opción solo aparece en coreano.

## Ya no es una piedrecita

En noviembre, alguien que usaba la app escribió que una piedra que habla era algo extraño, y pidió una mascota.

Así que le salieron orejas. El cuerpo tiene la misma forma blanda, y puedes elegir un conejo, un hámster, un capibara o uno de otros seis. La cara, la respiración y la voz pasaron tal cual. La app adoptó un nombre nuevo a juego.

![Mochimo hoy: el amigo pregunta, tú respondes y tú eliges quién pregunta]({img}/app.png "Mochimo ahora, con entradas de ejemplo. Los amigos son gratis. Los colores adicionales forman parte de Pro.")

Lo que quedó de julio es sobre todo el ritmo, los toques y el murmullo, y una nota al principio del archivo de vibración que dice que las comprobaciones hay que hacerlas en un dispositivo real. Podría haber usado la misma nota para el sonido.

[Mochimo se puede descargar gratis]({app}), con espacio para tres metas antes de necesitar Pro. Saludará primero, así que quizá te convenga mirar quién hay en la habitación.
