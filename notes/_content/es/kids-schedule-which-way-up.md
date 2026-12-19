---
title: El calendario sacó más puntos boca abajo
description: Un calendario de guardería fotografiado de lado no le dio nada a mi app. Mi primer arreglo elegía la orientación según cuánto se parecía a un calendario, y ganó la que estaba boca abajo.
---
Dale la vuelta a una hoja y casi todo el mundo deja de leer. Al lector de texto que trae el iPhone le da igual. Te entrega las palabras de una hoja boca abajo, bien escritas, sin mencionar que algo va mal.

Me habría venido bien saberlo antes de agosto, cuando intentaba enseñarle a una app cuál era la parte de arriba de una foto.

La app es [Kids Schedule]({app}). Las guarderías de Corea reparten cada mes un calendario en papel, con una excursión por aquí y una fiesta de cumpleaños por allá. Le haces una foto, y la app mete el mes entero en tu teléfono y te avisa la tarde anterior. Para eso busca la fila con los nombres de los días de la semana y las fechas que hay debajo, reconstruye la cuadrícula y calcula en qué casilla cae cada trozo de texto.

![Un calendario leído en cuatro orientaciones, con el número de días de la semana, fechas y eventos encontrados cada vez]({img}/four-ways.gif "Un calendario que dibujé para este artículo, pasado en un Mac por el lector de texto de Apple y por el código de la app. Fíjate en los dos números de arriba cuando está boca abajo.")

En julio superó todas las fotos que tenía, incluido un calendario con 32 eventos. Luego llegó la foto de un calendario de agosto, hecha de lado. La app no encontró ni un solo evento.

## Suficiente texto para dejar de buscar

Había pensado en las fotos de lado. La app leía la imagen tal como llegaba, contaba las líneas de texto y, si había menos de quince, la giraba y lo intentaba otra vez. Yo daba por hecho que un texto leído en la orientación equivocada saldría casi vacío.

Esta foto dio 37 líneas en la orientación equivocada. Eran muchas más de quince, así que la app se quedó satisfecha y nunca la giró.

Esas 37 líneas eran texto de verdad. Solo que no servían de mucho. Entre ellas había cuatro números de fecha, y en la orientación correcta había 22.

![Números de fecha leídos en la foto real: 4 en la orientación que eligió la app, 22 en la correcta]({img}/real-numbers.png "Cifras de mis notas sobre el arreglo. La foto real no aparece en ningún lugar de este artículo.")

Un recuento de líneas te dice que el lector encontró algo que leer. Yo lo había estado tratando como una prueba de que la hoja estaba derecha.

## Veintidós fechas estaban de acuerdo, y las tiré

Girar la foto no bastaba. Incluso leída en la orientación correcta seguía dando cero eventos, porque detrás del primer fallo esperaba un segundo.

El 1 de agosto de 2026 es sábado. Así que la primera semana de la hoja tiene una sola fecha, un 1 solitario en la última casilla, y en este calendario había un dibujo encima. La app nunca vio un 1. La primera fila que podía ver empezaba por el 2.

La app no se fía de ningún número suelto, porque los números se leen mal. Los pone a votar. Cada fecha que consigue leer dice dónde tuvo que empezar el mes, y gana la respuesta más repetida. Esta vez las 22 dieron la misma: el día 1 va una casilla antes de donde empieza el calendario.

![Agosto de 2026 con la primera semana tapada]({img}/hidden-first.png "Dibujado a partir del fallo. La respuesta era correcta para un calendario al que le había desaparecido la primera fila.")

Es una cosa rara de decir, y además es exactamente así. Desde ahí, las cuentas de todas las demás fechas salían perfectas. Pero yo había escrito una comprobación según la cual el mes tiene que empezar en alguna de las siete primeras casillas. Menos uno no lo es, así que la app tiró la cuadrícula y todo lo que contenía.

Había puesto esa comprobación para atrapar disparates. Lo que atrapó fue un resultado unánime y correcto que yo no había imaginado.

Con las dos cosas arregladas, la foto pasó de 0 eventos a 24. Siete eran eventos sueltos. Los otros 17 salían de un pequeño horario impreso junto al calendario, de esos que dicen que hay música los lunes a las tres, y que la app reparte por todo el mes.

## Parecerse a un calendario

Para elegir la orientación, cambié el recuento de líneas por una puntuación que supiera algo de calendarios. Diez puntos por cada nombre de día de la semana en una fila a lo ancho de la hoja, y uno por cada número de fecha. Si una orientación llegaba a 70, aquello era un calendario y la app podía parar ahí.

Era una pregunta mejor que «¿hay texto?», y seguía siendo la equivocada. Dos días después tenía un calendario que puntuaba así:

![Del derecho sacó 62 puntos, boca abajo sacó 70]({img}/scores.png "De mis notas del 20 de agosto. La puntuación más alta era la que no servía.")

Boca abajo ganó por ocho puntos, y cayó justo en la marca que yo había fijado para «deja de buscar».

Es justo, según las reglas que yo había escrito. Los nombres de los días siguen en línea recta cuando le das la vuelta a la hoja. Los números siguen siendo números. Y la orientación correcta había perdido puntos por una tontería: el lector había visto Mon (lunes) como «Men», que no es ningún día, así que no contó.

Lo que se rompe boca abajo es la disposición. La fila de los días acaba debajo de las fechas, y va del sábado al domingo.

![Lo que devolvió el lector de texto en cada orientación]({img}/two-readings.png "La salida real de mi calendario dibujado. Cada número está colocado donde el lector dijo que estaba. Faltan un par, y eso es normal.")

La parte de la app que reconstruye la cuadrícula no puede hacer nada con eso. Espera que los días vayan de izquierda a derecha con las fechas debajo, no encuentra ni lo uno ni lo otro, y no devuelve nada. Entonces la app recurría a leer la hoja línea por línea, como si fuera una carta, y sacaba dos eventos. Los dos estaban mal.

Eso es peor que cero. Cuando la app no encuentra nada, sabes que toca intentarlo de nuevo. Cuando encuentra dos, puede que te lo creas.

## Preguntar por lo que de verdad importa

Así que dejé de puntuar las orientaciones por su aspecto. Ahora la app lleva cada orientación hasta el final. Lee el texto, reconstruye la cuadrícula, extrae los eventos y los cuenta. Gana la orientación con más eventos. La puntuación de calendario solo está para deshacer un empate, y el recuento de líneas va en último lugar.

Suena lento, y no lo es. Lo que lleva tiempo es leer el texto de una foto. Convertir ese texto en eventos no cuesta casi nada en comparación, así que nunca hubo necesidad de adivinar desde fuera.

Todavía puede parar antes. Si una orientación da ocho eventos o más, eso es un mes de verdad, y las demás no se prueban.

También le enseñé algunas formas más en que se lee mal un día de la semana, así que «Men» ahora es un lunes. Después giré la foto real en las cuatro orientaciones y obtuve 24 eventos cada vez.

## Volver a ejecutar las versiones antiguas

Para este artículo dibujé un calendario con las mismas trampas, día 1 tapado incluido, y se lo pasé a las tres versiones del código, sujetándolo de cuatro maneras.

![Eventos encontrados por tres versiones del código con la hoja sujeta de cuatro maneras]({img}/three-versions.png "La franja azul es la fila de los días de la semana. Se cuentan los eventos colocados en una fecha. Donde pone 0, la app habría recurrido a leer línea por línea.")

La fila de arriba es la app que tenía en julio. Falla incluso con la hoja derecha, por culpa del día 1 tapado.

La fila del medio es algo que mis notas de agosto no mencionan. Mi primer arreglo resolvía una hoja tumbada hacia un lado y fallaba con una hoja tumbada hacia el otro. La app prueba las orientaciones en un orden fijo y se detiene en la primera que parece lo bastante buena. Hacia un lado, se topa primero con la respuesta correcta. Hacia el otro, se topa con la que está boca abajo, que saca 99 frente a los 100 de la orientación correcta, y ahí se queda.

El 17 de agosto había comprobado el arreglo con la foto de un calendario, tumbado hacia un lado. Dio 24 eventos, y escribí que estaba verificado. Lo estaba, para ese lado.

## Lo que la app todavía no sabe distinguir

Los dos arreglos están en la versión 1.0.3, y así sigue eligiendo la orientación la app hoy. Puedes editar lo que ha encontrado antes de guardar y, si la hoja incluye varias clases, descarta los eventos que son de las otras.

![Hacer una foto, revisar los eventos y ver el día de hoy]({img}/app.png "Kids Schedule hoy, con niños de ejemplo y un aviso de ejemplo.")

Contar eventos funciona cuando hay una cuadrícula. Una simple carta de la guardería no la tiene, así que todas las orientaciones dan cero, y la elección va bajando por la lista hasta llegar al número de líneas. Es la misma prueba que falló con la foto de agosto. En mis notas no hay ningún caso en que falle con una carta. En julio tampoco había ninguno en que fallara con un calendario.

Eso sí, la app te enseña la lista antes de guardar nada. Si un mes vuelve con dos eventos, no te lo creas.

Leer fotos es gratis en [Kids Schedule]({app}), hagas las que hagas. Sujeta la hoja como quieras.
