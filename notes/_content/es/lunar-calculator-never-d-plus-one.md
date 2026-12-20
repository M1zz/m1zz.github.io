---
title: Por qué un cumpleaños nunca debería decir D+1
description: Un cumpleaños que ya pasó no se ha acabado, es el del año que viene. Conseguir que una app de cuenta atrás se lo creyera costó un número equivocado, un enero saltado y cuatro meses.
---
Piensa en alguien que nació el 5 de octubre de 1960. Pregúntale a la primera versión lunar de mi app, el 26 de septiembre de 2026, cuánto falta para su cumpleaños. Responde D+24,097.

Es un recuento correcto de los días transcurridos desde 1960. Tampoco le sirve de nada a quien tiene que comprar una tarta.

En Corea contamos los días hacia una fecha con una D. D-30 significa que faltan treinta días, D-DAY es el día en cuestión y D+1 es el día siguiente. [Lunar Calculator]({app}) es una app pequeña que lleva esa cuenta para fechas del calendario lunar, donde muchas familias coreanas guardan los cumpleaños de sus padres y los aniversarios de los parientes que han muerto. Introduces la fecha lunar una vez, y la app calcula en qué día cae.

![El día después de un cumpleaños, en la versión de julio y en la actual]({img}/after.gif "El mismo cumpleaños pasado por dos versiones del código de fechas de la propia app. Lo único que cambia son las fechas de arriba.")

D+1 está bien para un examen. El examen ya fue, y quizá quieras saber cuánto hace. Un cumpleaños es distinto, porque vuelve. A la mañana siguiente, el número útil es 354.

Esto va de cuánto tardó la app en atenerse a eso.

## Una fecha que no se queda quieta

El primer commit, la tarde del 21 de julio, era una app de cuenta atrás corriente. El calendario lunar entró esa misma noche, unos minutos antes de las doce.

Un mes lunar sigue a la luna, así que doce de ellos se quedan unos once días cortos respecto a un año solar. Cada dos o tres años se añade un mes de más para alcanzarlo. El resultado es que una fecha lunar va de un lado a otro.

![Dónde cae el día 15 del octavo mes lunar entre 2020 y 2035]({img}/wander.png "Dieciséis años de una misma fecha lunar, calculados por la app. La más temprana es el 8 de septiembre y la más tardía el 6 de octubre.")

Haber nacido el 15 del octavo mes lunar significa que tu cumpleaños es el 25 de septiembre este año y el 15 de septiembre el que viene. Nadie puede hacer eso de cabeza, y esa es toda la razón de tener una app.

Entonces, ¿qué guardas? Yo no guardé «15 del octavo mes». Guardé una fecha solar corriente, más una pequeña marca que dice lee esto como lunar. Cuando la app necesita el cumpleaños, toma la fecha solar, le pregunta al calendario qué mes y qué día lunares eran, y luego busca ese mismo mes y día en el año que le interesa.

Ese último paso, buscar un día lunar dentro de un año dado, es una función corta. Todo pasa por ella. El selector la usa cuando eliges una fecha, y la cuenta atrás la usa cada vez que dibuja un número.

## Solo funcionaba los días 29 y 30

Los meses lunares tienen 29 o 30 días. Si naciste un día 30 y este año el mes se acaba en el 29, la app debería retroceder un día. Así que la función prueba el día que pediste, luego el anterior, y se detiene en el 29.

Vuelve a leerlo con un cumpleaños el día 15. Empieza en 15, se supone que cuenta hacia abajo hasta 29, y 15 ya está por debajo de 29. No hay nada que contar. El bucle se ejecutó cero veces y la función informó de que ese día no existe.

![Qué días lunares podía encontrar la app antes y después del arreglo]({img}/found.png "Relleno significa que la app podía encontrar ese día. En la versión del 21 de julio, 28 de los 30 días lunares no se podían encontrar.")

Había escrito la regla para el caso raro y esta había dejado fuera el caso normal. Los únicos cumpleaños que funcionaban eran los dos tipos que me habían preocupado.

Nada se colgó. Cuando la función volvía con las manos vacías, cada lugar que la llamaba tenía una manera educada de seguir adelante. El selector dejaba la fecha como estaba, de modo que podías elegir el 15 del octavo mes lunar, pulsar guardar, y almacenar la fecha solar que hubiera antes. La cuenta atrás devolvía la fecha original sin moverla, así que una vez pasado el día simplemente seguía: D+1, D+2, D+3.

Desde fuera parecen dos fallos distintos. Una pantalla no guarda, y otra no empieza un año nuevo. Eran el mismo 29. La tarde del 23 de julio lo cambié por un 1, unas 38 horas después de haberlo puesto.

## El enero que nadie había vivido

Apunté el fallo en un archivo de tareas pendientes y añadí debajo dos casillas. Una decía que había que comprobar que un cumpleaños lunar se guarda. La otra, que el día después de un cumpleaños la cuenta pasa al año siguiente, a D-3 y pico.

Ninguna de las dos está marcada, ni siquiera ahora. No me di cuenta hasta escribir esto.

Había algo que encontrar. El código de julio elegía el cumpleaños en dos pasos: obtener el de este año y, si ya ha pasado, obtener el del año que viene. Suena completo. Pero el año lunar va con retraso. Su último mes cae en enero o febrero del siguiente año solar, y también parte del anterior. Cuando a la función se le pedía «el 10 del duodécimo mes lunar en 2026», daba el que pertenece al año lunar 2026, que cae el 17 de enero de 2027.

Así que hice pasar el código de julio por el cambio de año, con un cumpleaños el 10 del duodécimo mes lunar. El 31 de diciembre de 2025 dice 28 días. El 1 de enero dice 381.

![Días que faltan para un cumpleaños del 10 del duodécimo mes lunar, con el código de julio y con el de hoy]({img}/january.png "Hasta el 31 de diciembre las dos versiones coinciden. Después el código de julio se salta el cumpleaños del 28 de enero. Pasado este, vuelven a coincidir.")

Nunca dice D+ nada, así que parece sano. Ha pasado de largo junto a un cumpleaños que estaba a cuatro semanas y está contando hasta el siguiente. Habría que abrir la app en enero para verlo, y entre julio y noviembre no había habido ningún enero.

## Dejar de preguntar qué año

El 25 de noviembre, el día en que la app recibió el nombre coreano que tiene ahora, reescribí esa parte. Tiré los dos pasos en lugar de añadir un tercero para el invierno.

Ahora la app no decide a qué año pertenece el cumpleaños. Calcula la fecha del año pasado, la de este y las de los dos siguientes, tacha todo lo anterior a hoy y se queda con la más cercana de las que quedan. Las fechas lunares y las solares pasan por las mismas pocas líneas. Es más corto que lo que sustituyó, y de ahí no puede salir una fecha pasada, porque esas ya no están cuando elige.

La otra mitad era asegurarse de que la gente acabara usando esto. Repetir cada año había sido un interruptor que empezaba apagado. Un cumpleaños introducido sin tocarlo era un acontecimiento único, y D+1 era la respuesta correcta a la pregunta equivocada. Ahora las fechas nuevas empiezan con él encendido. La pantalla de edición muestra el próximo cumpleaños antes de que guardes, con su fecha solar y qué cumpleaños será.

![La lista de cuentas atrás y la pantalla de edición]({img}/app.png "La app hoy, con fechas de ejemplo. Todas las filas cuentan hacia atrás, incluida la solar.")

Si apagas el interruptor para algo que ya ha ocurrido, la app te lo dice, y menciona que un cumpleaños debería repetirse. Después cuenta hacia arriba desde ese día, como debe ser.

## Una comprobación que hace una sola pregunta

Tres minutos después de aquel commit llegó otro, con un pequeño programa que se ejecuta antes de cada lanzamiento. Toma 576 fechas originales entre 1950 y 2027, trata cada una como solar y luego como lunar, y recorre tres años en pasos de tres días. Si alguna de esas 420 480 respuestas empieza por D+, o queda a más de 400 días, el lanzamiento se detiene.

Para este artículo lo apunté contra las versiones antiguas. El código del 21 de julio falla 194 768 veces. El código del 23 de julio, el del enero que faltaba, falla 15 veces.

Quince es poco para un fallo que se salta cumpleaños. La mayoría de los saltados quedaban por debajo de 400 días, así que la comprobación los dejó pasar. Atrapó el fallo de casualidad, en las pocas fechas que superaban el límite por muy poco. El número de la pantalla era verosímil, y verosímil era todo lo que yo había pedido.

## La cuenta correcta hacia el día equivocado

Resultó que eso importaba. El 16 de diciembre, en una ronda de pruebas en un teléfono real, se configuró el día 1 del primer mes lunar, el Año Nuevo Lunar. La app dijo 6 de febrero de 2027. En Corea es el 7 de febrero.

El primer comentario de mi archivo lunar dice que el calendario lunar coreano es el chino. La app usa el calendario chino que viene con el iPhone. Casi siempre son la misma cosa. Pero un mes lunar empieza el día de la luna nueva, y ese día depende del reloj de quién leas.

![La luna nueva de febrero de 2027 en relojes de Pekín y de Seúl]({img}/moon.png "Seúl va una hora por delante de Pekín. Aquí, dentro de esa hora está la medianoche.")

Esa luna nueva llega a las 23:56 en Pekín y a las 00:56 en Seúl. Un instante, dos fechas, y un mes lunar entero que queda con un día de diferencia en los dos países. La app cuenta hacia el equivocado, con suavidad, sin un solo D+ a la vista. Mi comprobación lo da por bueno.

Lo arreglé el 18 de diciembre. Antes comparé los dos calendarios de 2020 a 2035, y ocho de esos dieciséis años tienen un mes que difiere de esta manera. Así que un comentario que escribí la primera noche como un hecho era en realidad una suposición, y en su lugar está ahora el calendario coreano. Comprobé todos los días de 1900 a 2100 con el calendario coreano del propio sistema.

No decir nunca D+1 era una regla sobre hasta qué cumpleaños contar. Si el día en sí es el correcto es una segunda pregunta, y necesita su propia comprobación, contra fechas que haya publicado otra persona.

[Lunar Calculator es gratis en el App Store]({app}). El Año Nuevo Lunar de 2027 en Corea lo cuenta hasta el 7 de febrero.
