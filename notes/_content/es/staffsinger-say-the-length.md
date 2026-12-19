---
title: Dilo a compás. No, di solo la duración.
description: Dejé que la gente metiera partituras cantando los nombres de las notas con un metrónomo, así que el ritmo venía gratis. Dos meses después, lo predeterminado pasó a ser leer la duración en voz alta.
---
Aquí tienes un compás de música: do, re, mi y fa juntas en un tiempo, y luego sol. Si se lo leyeras en voz alta a alguien que tuviera que escribirlo, podrías decirlo de dos maneras.

Podrías decir los nombres a compás, con las dos notas cortas apretadas en un solo tiempo, y dejar que quien escucha deduzca las duraciones por el momento en que las dices. O podrías decir "do negra, re negra, mi corchea, fa corchea, sol negra" a la velocidad que quieras.

[StaffSinger]({app}) empezó con la primera manera. Desde el 15 de noviembre usa la segunda por defecto.

![El mismo compás leído de dos maneras]({img}/twoways.png "Este compás es el ejemplo de la pantalla de dictado de la app. El ejemplo llegó el 15 de noviembre. La lectura a compás es de septiembre.")

## Lo que costaba era copiar

StaffSinger es una app pequeña para leer música que nunca has oído. Pones dos compases, los toca y tú cantas encima. El problema es meter los dos compases. La página impresa está ahí mismo, y aun así tienes que copiarla nota por nota.

El 10 de septiembre apunté eso como la mayor fricción de la app y abrí una entrada por voz. Tocas el micrófono, oyes un compás de clics de entrada y luego dices los nombres de las notas durante los dos compases siguientes. La grabación se detiene sola.

La idea que me gustaba era que una sola frase llevaba las dos mitades del problema. La sílaba dice qué nota. El momento en que la dices dice cuándo. Cada palabra reconocida vuelve con una marca de tiempo, la app convierte ese tiempo en pulsos y lo ajusta al punto más cercano de una cuadrícula. La duración de una nota es el hueco hasta la palabra siguiente. No introduces el ritmo como un paso aparte, porque ya lo has dicho.

La cuadrícula era de corcheas por defecto, con opción de negras y de semicorcheas, y una salida de emergencia "sin ritmo" que ponía todas las notas con la misma duración.

## Contar con el reloj correcto

Acertar con el "cuándo" pidió más cuidado del que esperaba.

Las marcas de tiempo que devuelve el reconocimiento de voz se miden respecto al audio que recibió, no respecto al reloj de la pared. Si las comparas con el de la pared, el final de la entrada cae en el sitio equivocado y todas las notas se desplazan. Por eso el código del dictado cuenta las tramas de audio que llegan por el micrófono y calcula el tiempo a partir de ese número.

El reconocimiento, además, se ejecuta solo en el dispositivo. La política de privacidad de la app dice que funciona completamente sin conexión, y mandar audio a un servidor rompería esa promesa.

## Palabras que casi son notas

El reconocimiento de voz está entrenado con palabras, no con sílabas sueltas. Un "re" a secas vuelve a menudo como otra sílaba que suena igual, y un "fa", como otra. Así que la app guarda una lista hecha a mano de cómo es probable que se oiga cada nombre de nota.

![Qué palabras oídas convierte la app en notas]({img}/words.png "Pasadas por las mismas reglas que el código de la app. Las palabras coreanas son lo que devuelve el reconocedor coreano.")

La lista se compara de forma exacta, nunca con "contiene". El commit dice por qué en una línea: con una comparación laxa, cada geuraeseo coreano, una palabra corriente que significa "entonces", se convierte en un re. Inventar notas a partir del habla normal es mucho peor que perder una. Una nota que falta se añade con un toque. Una nota que nadie cantó primero hay que notarla y luego quitarla.

Por la misma razón, algunas grafías se quedan fuera de la lista a propósito, porque son palabras coreanas de todos los días. Y una palabra hecha de un mismo nombre de nota repetido, como el "sí, sí" coreano, no son dos notas.

El solfeo tampoco tiene octava. "Si do" debería subir un semitono, no bajar una séptima. La app coloca cada nota en la octava más cercana a la anterior, dentro de una cuarta hacia arriba o un tritono hacia abajo. Para saltar más lejos dices antes "agudo" o "grave".

![Cómo elige la app una octava]({img}/octave.png "De la propia regla de octavas de la app.")

Ese commit de septiembre termina con honestidad. Las reglas pasaron 33 comprobaciones, la app se compilaba y funcionaba en el simulador, y el camino de la voz en sí seguía pendiente de comprobar en un dispositivo real, porque el simulador no podía hacer reconocimiento en coreano dentro del dispositivo.

## Dos docenas de idiomas

El 24 de octubre la app salió en 24 idiomas, y el dictado tenía un problema en el que no había pensado. En los 23 idiomas que no son el coreano, seguía escuchando los nombres de las notas en coreano. Desde esa versión, fuera del coreano la app escucha en el dispositivo en inglés, de do re mi hasta ti, más rest (silencio), high (agudo), low (grave), sharp (sostenido) y flat (bemol).

## Un pequeño retraso, otro ritmo

Decir los nombres a compás funciona de maravilla cuando el tiempo es limpio. Cuando no lo es, la cuadrícula hace exactamente lo que se le dijo.

![Lo que pasa cuando una palabra llega 0,2 segundos tarde]({img}/late.gif "Simulado con la regla de ajuste de la app a su tempo predeterminado de 90 pulsos por minuto, en la cuadrícula de corcheas.")

A 90 pulsos por minuto una corchea dura un tercio de segundo. Si "re" llega 0,2 segundos tarde, la app lo ajusta al medio tiempo siguiente. La nota de antes se alarga, re se acorta, y el compás tiene ahora una negra con puntillo y una corchea que nadie escribió. La regla está haciendo su trabajo. Solo que no puede distinguir una palabra tardía de una nota corta.

## Leer la duración

En la mañana del 15 de noviembre, a las 9:10, añadí un ejemplo a la primera pantalla del dictado: un compás, con la palabra que hay que decir debajo de cada nota y el tiempo en el que cae. El comentario del código explica por qué. Decirle a alguien que diga los nombres de las notas a compás no se entiende hasta que ve leído un compás.

Cuarenta y cinco minutos después cambió lo predeterminado. Ahora lees la partitura en voz alta como se la leerías a una persona: "do quarter note, re eighth note" (do negra, re corchea). No hay metrónomo ni compás de entrada. El micrófono sigue abierto hasta que paras, como mucho un minuto y medio. Un silencio es solo su duración, como "quarter rest" (silencio de negra). Una nota sin duración toma la de la anterior, así que "do re mi" a secas ya es una lectura completa, y después puedes tocar una nota para cambiarle la duración. Las notas aparecen en pantalla mientras todavía estás hablando.

Decir los nombres a compás no desapareció. Pasó a ser una opción más del mismo menú, junto a negra, corchea y semicorchea.

![Cómo cambió el dictado entre septiembre y diciembre]({img}/timeline.png "Del historial de commits.")

El commit no dice qué me hizo cambiar lo predeterminado. Solo dice qué cambió. La animación de antes muestra lo que hace la regla del tiempo con una palabra tardía. No es un registro de algo que le pasara a nadie. Dos semanas después quité también el diálogo de confirmación que aparecía tras el dictado, así que las notas van ahora directas al pentagrama.

## El mismo error dos veces

Esa noche, a las 23:31, arreglé un cierre inesperado en otra función del micrófono, la de tararear para corregir una nota. Cuando la sesión de audio acababa de cambiar, la app conectaba su escucha del micrófono con un formato de audio que ya estaba desfasado, y el motor de audio lanzaba una excepción.

El 6 de diciembre, repasando los informes de cierres, encontré el mismo error todavía instalado en el dictado. Pedía el formato de la misma manera desfasada y lo pasaba igual. Ahora comprueba el formato del propio micrófono, incluido que tenga al menos un canal, y deja que el motor de audio decida el formato de la escucha.

Dos días después de eso, los nombres de las notas encontraron otra entrada más. Puedes pedirle a Siri que toque unas notas, decir "do re mi sol", y la app las escribe en el pentagrama y las toca, con las mismas tres pruebas de Pro que el dictado.

## Léelo como se lo leerías a un amigo

[StaffSinger]({app}) te deja escribir y tocar dos compases de música gratis. El dictado es una de las funciones de Pro, con tres pruebas gratuitas. Ábrela, lee en voz alta el compás de ejemplo con sus duraciones, y las cinco notas aparecen a medida que las dices.
