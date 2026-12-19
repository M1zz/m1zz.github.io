---
title: Dos pantallas, dos números distintos
description: Mi app para llevar las vacaciones mostraba una cifra en Inicio y otra en el historial, bajo la misma etiqueta. Las pruebas que escribí les daban la razón a las dos.
---
Pongamos que tienes 15 días libres al año. A mediados de agosto has tomado tres días en marzo, medio día en mayo, dos días por enfermedad y un viaje de trabajo de tres días. ¿Cuántos días has usado?

Hasta el 16 de agosto, mi app tenía dos respuestas. Inicio decía 3,5. A un toque de distancia, en el historial de ausencias, decía 8,5. Los dos números tenían la misma palabra encima: Used (usados).

Hago [Goldweek]({app}), una app para iPhone que busca dónde un día libre alarga más un festivo. Para eso tiene que saber cuántos días te quedan, así que también lleva la cuenta. Contar es la mitad aburrida de la app. También es la mitad en la que equivocarse le cuesta a alguien unas vacaciones.

![Las mismas cuatro ausencias introducidas una a una, mientras Inicio y el historial de ausencias se van separando]({img}/two-screens.gif "Una ilustración. Los números salen de las reglas que usaban las dos pantallas hasta el 15 de agosto, copiadas en un pequeño script y ejecutadas sobre un año inventado.")

## Las dos sabían contar

Ninguna de las dos pantallas hacía mal las cuentas. Respondían a preguntas distintas.

Inicio contaba lo que se había descontado de tus 15 días. Un día por enfermedad no sale de ahí, y un viaje de trabajo, desde luego, tampoco. Tres días y medio día son 3,5.

El historial contaba los días que no habías estado en tu puesto. Entraba todo lo que había en la lista, fuera del tipo que fuera. Eso da 8,5.

Puedes querer saber cualquiera de las dos cosas. Pero si estás delante del historial con 15 días en la cabeza, le restas 8,5 a 15 y organizas el resto del año en torno a 6,5. La respuesta real es 11,5. Han desaparecido cinco días, y la app nunca te dijo que eran días de otra clase.

## El arreglo que lo causó

Lo que más me molesta es que el historial no siempre había hecho esto. Lo cambié a propósito, el 3 de mayo, y lo llamé corrección de un error.

Antes de ese día, el historial dejaba fuera todo lo que no se descontaba de tus días. Eso le daba una cara rara. Supón que lo único que habías registrado era un día por enfermedad. La tarjeta de arriba decía cero días y, justo al lado, una entrada. Cero días y una entrada no pueden ser ciertos a la vez, o al menos no lo parecen.

Así que hice que el historial sumara todos los tipos de ausencia. El día por enfermedad pasó a ser un día, la tarjeta dejó de contradecirse y escribí un comentario encima del código para decir que aquello era intencionado.

![Lo que mostraba cada versión del historial para tres personas distintas, junto a Inicio]({img}/history.png "Las reglas antiguas y la actual, ejecutadas sobre los mismos registros.")

Fíjate en la fila del medio. Arreglé la tarjeta haciendo que no coincidiera con Inicio. La contradicción no había desaparecido. Se había mudado del interior de una pantalla al hueco entre dos, donde cuesta mucho más verla, porque nadie mira las dos a la vez.

Había otra salida que no vi hasta agosto. El cero estaba bien. Lo que contaba otra cosa era el «una entrada».

## Veintiocho pruebas, todas en verde

El mismo commit venía con 28 pruebas para el recuento de ausencias. Comprobar números a mano en varias pantallas es tedioso, y para eso están las pruebas. Las ejecuté, pasaron y me fie de ellas.

Una prueba es un programa pequeño que ejecuta tu código con un caso conocido y se queja si la respuesta no cuadra. Las mías no hacían exactamente eso. Las sumas vivían dentro de las pantallas, donde a una prueba le cuesta llegar, así que había copiado la suma de cada pantalla en el archivo de pruebas y probaba las copias.

Una de esas pruebas tomaba un día de vacaciones, un día por enfermedad y un día compensatorio, y comprobaba el resultado por cada lado: 1 para Inicio, 3 para el historial. Luego comprobaba que el del historial fuera el mayor de los dos. Hasta lo llevaba en el nombre.

![De dónde sacaban sus números las pruebas antes y después del 16 de agosto]({img}/tests.png "Antes, las pruebas miraban copias. Ahora las pantallas y las pruebas usan el mismo código.")

Así que tenía dos pantallas que le decían a la gente cosas distintas, y una prueba cuyo trabajo era asegurarse de que siguieran haciéndolo. Durante tres meses y medio, a cualquiera que hubiera querido poner orden en el historial lo habría parado una luz roja.

Las pruebas hicieron exactamente lo que les pedí. Les pregunté si el código seguía comportándose como el día en que las escribí. Nunca les pregunté si la misma palabra significaba lo mismo en los dos sitios.

## Seis copias de una suma

Cuando por fin me puse a buscar, la noche del 16 de agosto, la suma no estaba en dos sitios. Estaba en seis. Inicio tenía una, el historial tenía otra, y también Ajustes, la página donde añades una ausencia, la página donde la editas y las sugerencias.

Las copias se van desviando. En mayo les había enseñado a Inicio, a Ajustes y al widget a mirar solo el año en curso, porque los días del año pasado no tienen nada que ver con lo que queda en este. No se lo había enseñado a la página para añadir una ausencia.

![Los días que quedan según Inicio, Ajustes y la página Add leave (añadir ausencia)]({img}/copies.png "Las reglas del código del 15 de agosto, ejecutadas sobre un conjunto de registros inventados que incluye un año anterior.")

Con diez días registrados el año pasado, Inicio te decía que te quedaban 9,5 días. Luego ibas a reservar uno de ellos, y la página para reservarlo te decía que no tenías suficientes. Eso no es una diferencia de opinión sobre los días por enfermedad. Es una puerta cerrada con llave.

## Un solo sitio y una definición

La reparación fue darle a la suma una casa propia. Ahora hay un archivo que calcula cuántos días has usado y cuántos te quedan, y esos seis sitios se lo preguntan. No deben sumar nada por su cuenta.

Mover el código fue rápido. Dejar por escrito lo que significan las palabras exigió más cuidado, y esa parte está al principio del archivo. Una ausencia pertenece al año en que empieza. Cuenta como usada si la has marcado como usada, o si estaba planificada y la fecha ya pasó. Una cancelada no cuenta en ningún sitio. Y cualquier número que se muestre junto a tu total anual tiene que ser de días que salen de ese total.

El otro número no era un mal número, así que ahora tiene ahí su propio nombre. Responde a «cuántos días estuve fuera», y está bien separado de «cuántos he usado». El número de entradas que aparece junto al total también sigue la regla del total. Si los días dejan fuera tus días por enfermedad, el recuento también. Eso resuelve lo del cero y el uno.

Un cuarto de hora después tiré las copias de las pruebas. Ahora llaman al mismo archivo que las pantallas. La prueba que insistía en que el historial fuera mayor dice hoy lo contrario: los dos tienen que ser iguales.

## Veintiséis minutos

Me gustaría decir que ahí se acabó.

Algunas empresas te dan días extra, por trabajar un festivo, por ejemplo, y a menudo caducan. Inicio había tenido cuidado con eso y no hacía caso de los caducados. Cuando pasé su suma al archivo nuevo escribí una versión más corta, días extra concedidos menos días extra usados, y los caducados resucitaron en Inicio. Ajustes aún conservaba su propia regla cuidadosa para esto, así que por un momento los dos volvieron a discrepar.

Tardé 26 minutos desde el primer commit hasta el que lo corrigió. Antes había necesitado tres meses y medio para encontrar una diferencia así. Esta también la habría encontrado despacio si todavía hubiera habido seis sitios que comparar.

## Todos de acuerdo, y todos equivocados

Había un error más en el recuento, y esta vez lo tenían todas las pantallas.

Si reservabas de viernes a lunes, Goldweek te quitaba cuatro días. Estaba contando casillas del calendario. En la mayoría de los trabajos eso son dos días libres y un fin de semana que ya tenías.

![De viernes a lunes contado como cuatro días antes del 29 de septiembre y como dos después]({img}/weekend.png "Los festivos se saltan de la misma manera.")

Todas las pantallas coincidían en cuatro. Conseguir que coincidieran nunca iba a sacar a la luz algo así, porque coincidir solo significa que han leído la misma definición. Alguien tiene que seguir comparando la definición con una semana libre de verdad.

Pero la reparación fue un trabajo de otro tipo. El 29 de septiembre cambié lo que es un día de ausencia, y ese día los totales de Inicio, del historial y del widget se movieron juntos, igual que las páginas para añadir y editar. Las ausencias guardadas antes desde una sugerencia, con el fin de semana incluido, se dividieron en los días laborables que deberían haber sido.

Desde entonces las reglas se han vuelto mucho más quisquillosas. Tu año de vacaciones puede empezar el día en que te contrataron, aunque sea el 21 de marzo. Los días pueden pasar del año anterior y caducar en primavera. Hay gente que acumula unas horas con cada nómina. He añadido cada una de esas cosas a ese archivo, bajo la misma lista de definiciones, y no habría querido añadir ninguna seis veces.

![Goldweek hoy: la tarjeta de inicio y el calendario del próximo enero]({img}/app.png "La app de hoy con registros de ejemplo. Usados, planificados y restantes quedan bajo una sola barra.")

## La palabra de arriba

Antes pensaba en esto como un problema de números. Sin embargo, las sumas estuvieron bien desde el principio. En lo que me había equivocado era en la etiqueta. Había puesto una palabra sobre dos cosas, y luego, cada vez que alguien podía confundirse, ajustaba el número en lugar de leer la palabra.

Ahora, en la página del historial, Used es el número de Inicio. Si quieres los días por enfermedad y los viajes de trabajo, están un toque más adentro, ordenados por tipo, cada uno con su nombre.

[Goldweek se descarga gratis]({app}), y llevar la cuenta de tus días libres no cuesta nada. En nuestro año inventado dice 3,5 mires donde mires, y los otros cinco días siguen ahí, llamados como lo que fueron.
