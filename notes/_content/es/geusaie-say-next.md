---
title: Di "siguiente" con las manos mojadas
description: Mi temporizador de cocina pasaba al paso siguiente con una sola palabra. App Review lo rechazó por escuchar sin una señal clara, y mi primera respuesta por escrito fue que la app no tenía micrófono.
---
La primera nota que escribí después de que App Review rechazara mi app de cocina dice que no había nada que arreglar. El rechazo era por grabar a la gente sin una señal clara. Mi nota dice que había comprobado el código y la app compilada, y que en ella no había ninguna función de micrófono ni de grabación. El siguiente paso de la lista era contestar y explicarlo.

Dos minutos después la nota fue sustituida. Sí había un micrófono. Lo había puesto yo, seis días antes.

Hago [Geusaie]({app}), un temporizador de cocina para platos en los que dos sartenes te necesitan a la vez. Te dice una sola cosa cada vez, y sabe cuáles de esas cosas pueden esperar. Este texto trata de la única función que te escucha, y de las tres veces distintas en que se equivocó sobre con quién hablaba.

## Manos que no puedes usar

El 24 de septiembre rehíce la pantalla de cocinar. A mitad de una receta tienes las manos mojadas, o aceite en los dedos, y el gran botón Next (siguiente) es algo que preferirías no tocar. Así que el mismo commit añadió una señal de voz. Dices la palabra para "siguiente" y la app avanza, como si hubieras pulsado el botón.

Quien escucha es el reconocimiento de voz de Apple, en el propio teléfono cuando el teléfono puede con ello. La app está atenta a una sola palabra y no hace nada con lo demás. El commit fijó dos reglas. Empieza a escuchar cuando pulsas Start (empezar) en la pantalla de cocinar, porque no hay razón para tener un micrófono encendido mientras eliges una receta. Y para cuando sales de esa pantalla.

Eso era todo. Abajo a la izquierda había un pequeño botón de micrófono para apagarlo, y el botón cambiaba de color cuando estaba encendido.

## "La app no graba nada"

El rechazo mencionaba la norma 2.5.14, que pide a una app que obtenga un consentimiento claro y muestre una señal clara siempre que registre lo que está haciendo una persona. Lo que se estaba revisando era la compilación 3 de la primera versión.

La nota de la investigación, guardada a las 12:20 del 30 de septiembre, decía que ni el código ni la app compilada tenían función de micrófono ni de grabación, ni marco de audio enlazado, ni texto de permiso del micrófono. También señalaba que el número de compilación en mi máquina era el 1 mientras que el que estaba en revisión era el 3, como algo que había que mirar.

Las dos observaciones apuntaban en la dirección equivocada. El texto del permiso se había añadido en el mismo commit que la señal de voz. La app sí escuchaba. Sí pedía el micrófono. Simplemente no lo hacía notar mucho. Y, como Start encendía el micrófono por su cuenta, alguien que nunca hubiera tocado el botón del micrófono podía estar cocinando con él encendido y con solo un círculo coloreado para saberlo.

A las 12:22 la nota se reescribió. La causa era la señal de voz: usa el micrófono, y la única señal de que estaba encendido era el color de un botón pequeño.

## Una señal que se lee desde los fogones

![La pantalla de cocinar con la señal antigua y la nueva]({img}/banner.gif "Dibujada a partir del código. A la izquierda, lo único que cambia es el color del botón redondo.")

El arreglo entró en ese mismo minuto. Mientras el micrófono está encendido, ahora hay una banda roja encima de los botones de la pantalla de cocinar. Tiene un punto rojo que parpadea, las palabras "Mic on, listening" (micrófono encendido, escuchando), una línea que dice que solo está atenta a esa palabra y que nunca guarda audio, y un botón Off (apagar). El propio botón del micrófono también se pone rojo, y le dice a VoiceOver si está encendido.

Las reglas de cuándo está encendido se hicieron más estrictas al mismo tiempo. Sigue empezando con Start. Ahora además para cuando pones la receta en pausa, cuando el plato está hecho y cuando cambias a otra app, y vuelve cuando reanudas o regresas. Una excepción importa más que las demás. Si lo apagas tú, se queda apagado. Poner en pausa y reanudar no lo volverá a encender, y volver a la app tampoco.

![Cuándo está encendido el micrófono durante una sesión de cocina]({img}/mic-rules.png "Cada columna es algo que haces tú. Las grises están apagadas porque tú lo dijiste.")

La lista de tareas de ese día tiene una línea más, todavía sin marcar: comprobar la banda y el punto naranja en un iPad de verdad, y después volver a enviar. El punto naranja es la señal propia de iOS de que se está usando un micrófono. La banda es la app diciéndolo con sus propias palabras, en un sitio que se puede leer desde el otro lado de la encimera.

La primera versión se volvió a enviar como compilación 5 el 2 de octubre.

## Veintitrés idiomas, una palabra coreana

El 22 de octubre la app ganó veintitrés idiomas. La señal de voz, en cambio, seguía configurada para escuchar en coreano la palabra coreana para siguiente. Así que cada traducción tenía que pedirle a la gente que dijera una palabra en coreano. En inglés la banda decía que escuchaba solo la palabra coreana para "siguiente", con la palabra misma impresa en letras coreanas.

Las traducciones lo hicieron con fidelidad. Siete textos en el cuerpo principal y dos más en otro sitio, en veintitrés idiomas: 207 lugares en los que una pantalla en alemán, en tailandés o en turco te pedía que pronunciaras coreano encima de una sartén.

Dos días después la señal de voz empezó a escuchar en el idioma en que está la pantalla, atenta a la palabra que hay en el botón Next de ese idioma. El alemán escucha weiter. El francés, suivant. El japonés, 次へ y algunas variantes habladas. Cada una de las 207 frases se reescribió para que coincidiera, y la versión que salió ese mismo día fue la primera en otros idiomas. Ninguna de las instrucciones con la palabra coreana le llegó a nadie.

![El texto de ayuda en alemán el 22 y el 24 de octubre, y la palabra que escucha cada idioma]({img}/words.png "Del archivo de traducciones de la app antes y después del 24 de octubre.")

El árabe llegó el 22 de noviembre y escucha التالي.

## Oír el final de una frase

La regla para decidir que has dicho la palabra es corta, y la mayor parte trata de no dispararse dos veces.

La app mira solo las dos últimas palabras de lo que ha oído hasta el momento. El reconocimiento de voz va corrigiendo una sola frase que crece, y si la app la mirara entera, un "next" de antes seguiría coincidiendo. Las mayúsculas, los acentos y los caracteres de ancho completo se ignoran, así que "Next", "next" y "NEXT" son lo mismo. Después de dispararse, espera un segundo y medio antes de poder hacerlo de nuevo, y desecha lo que había oído para que la misma palabra no se capture dos veces. Si no entra ningún sonido, se rinde después de ocho reinicios en lugar de dar vueltas para siempre.

En octubre esas reglas recibieron pruebas, una para la palabra de cada idioma, para que un cambio en la lista no pueda romper el japonés en silencio mientras yo estoy mirando el alemán.

## Un micrófono sin nada dentro

El 6 de diciembre recorrí la app buscando maneras en que pudiera cerrarse, y encontré una en el código que escucha. Cuando la app le pide al sistema el audio del micrófono, el formato puede volver vacío, cero hercios y cero canales, o distinto de lo que el hardware está dando en realidad. Puede ocurrir cuando no hay un micrófono utilizable, o cuando la ruta del audio acaba de cambiar. Dárselo así al motor de audio no falla con educación. Detiene la app.

Por eso la app comprueba ahora el formato primero. Si parece estar mal, no escucha, y el botón del micrófono se atenúa y deja de responder. Next se puede seguir pulsando.

También hay un interruptor de mi lado, añadido en octubre, que desactiva toda la función de voz para todo el mundo sin necesidad de una actualización. Desaparecen el botón del micrófono y la señal de voz, y los botones se quedan. Afecta solo a esa función y a nada más.

## Lo que no puedo decirte

![La pantalla de cocinar tal como se publica, con el botón del micrófono abajo a la izquierda]({img}/cook.png "De las capturas de la tienda, con el micrófono apagado.")

No sé con qué frecuencia oye "siguiente" cuando no lo has dicho. No hay nada en los registros en un sentido ni en otro. La banda, al menos, hace fácil ver cuándo está escuchando, y con un toque se queda apagado durante el resto de ese plato.

[Geusaie]({app}) está en el App Store. Si tienes las manos limpias, el botón funciona igual de bien.
