---
title: Seis maneras de marcar una tecla en 43 minutos, y al final ninguna
description: Una noche cambié seis veces lo que mi teclado dibuja sobre una tecla. Las marcas pasaron a la app, la contradijeron y acabaron detrás de un interruptor que viene apagado.
---
A las 10:22 de la noche del 25 de mayo, las teclas de mi teclado llevaban letritas y símbolos en las esquinas. A las 10:42 no llevaban nada. A las 10:56 tenían bordes de colores. A las 11:02 los bordes eran de rayas y de puntos, y cada tecla tenía una figura diminuta en la esquina. A las 11:05 las figuras ya no estaban.

Eso es una sola noche. La pregunta que había detrás tardó hasta julio en resolverse, y la respuesta con la que me quedé fue no mostrar nada si no lo pides.

Hago [ClipKeyboard]({app}), un teclado para las cosas que escribes una y otra vez. Guardas una vez tu dirección, tu número de cuenta o una respuesta de siempre, y a partir de ahí cada una es una tecla. La pulsas y el texto entra en la app en la que estés.

## Cuatro tipos de tecla en un rectángulo pequeño

La mayoría de las teclas solo escriben su texto. Tres tipos hacen algo más, y querrías saberlo antes de pulsar.

- Una **plantilla** tiene huecos. La pulsas y la app te pide el nombre del cliente o la fecha antes de escribir.
- Un **combo** guarda varios valores en orden. La primera pulsación escribe el primero, la siguiente el segundo.
- Una tecla **segura** está bloqueada. Antes pide un PIN.

Los cuatro tienen que caber en una tecla más o menos tan alta como la yema de un dedo, dos por fila, con un título que puede ser «Morning check in» (registro de la mañana). Para cualquier otra cosa queda una esquina, o un borde, o nada.

![Las mismas cuatro teclas dibujadas con cada regla del 25 de mayo y con la configuración actual]({img}/marks.gif "Las teclas las he dibujado yo, siguiendo la regla que describe cada commit. El último fotograma es lo que ves hoy.")

## Una noche, nueve commits

Así aparece esa noche en el registro de commits.

![Horas de los commits del 25 de mayo, entre las 22:20 y las 23:08]({img}/evening.png "Todos los commits que cambiaron las marcas de una tecla o la fila de encima. La hora es la de cada commit.")

Cada uno de esos commits empieza con la palabra «Feedback» y una frase sobre lo que fallaba en la versión anterior. Leerlos en orden es como mirar a alguien empujar muebles en una habitación pequeña.

A las 10:28, el corazón de los favoritos y el candado de las teclas seguras se convirtieron en letras, para que los tres tipos llevaran el mismo estilo de insignia: T en morado, C en naranja, S en gris. El motivo era el espacio. Una letra en un cuadrado ocupaba menos que un símbolo, y ese espacio hacía falta para el título.

A las 10:37 se fueron también las letras. Cada tecla conservó un símbolo pequeño en la esquina superior para su categoría, y el título pudo ocupar dos líneas. Cualquier otra cosa sobre la tecla, dice el commit, se ve manteniéndola pulsada.

A las 10:42 desapareció el símbolo de la esquina. El commit lo resume en una línea: «la tecla muestra solo su título». También quitó una tecla partida que había hecho para los fragmentos con una plantilla asociada, con una mitad normal y otra mitad «+ Template» (+ plantilla).

En paralelo a todo esto había una pelea por la altura. El teclado es bajo, y cada punto que se gasta en algo que no sean teclas es un punto de teclas que no ves.

![Puntos de altura que ocupan una fila de teclas y la fila de categorías, antes y después]({img}/rows.png "Valores del código de aquella noche. La fila de categorías acabó plegándose del todo a las 22:48.")

A las 10:31 la fila de botones de categoría que hay encima de las teclas pasó de 28 puntos a 22. A las 10:48 se plegó detrás de un botón, y las propias teclas pasaron de 56 puntos a 44. Quien ya había elegido su propia altura la conservó.

## Catorce minutos de nada

Así que a las 10:48 el teclado estaba más limpio que nunca: títulos sobre teclas lisas y nada más. Duró hasta las 10:56, y el commit que lo terminó dice exactamente qué faltaba. «No hay símbolos ni insignias en la tecla, así que no se distinguen una plantilla, un combo y una tecla segura».

Esa vez la respuesta fue el borde de la tecla. La plantilla recibió un borde morado, el combo uno naranja, la tecla segura uno gris. Morado, naranja y gris eran los colores que habían usado las insignias T, C y S media hora antes, y el commit lo dice: quien hubiera aprendido las letras podía leer los bordes enseguida.

El mismo commit recuperó, con otra forma, la división que había quitado a las 10:42. Un fragmento con plantilla asociada aparecía ahora como dos teclas, una al lado de la otra, la normal y la del borde morado. Podías ver las dos opciones sin un botón «+».

A las 11:02 llegó el siguiente problema, en el mismo tono. El color por sí solo no basta para quien no distingue esos colores. Así que los bordes recibieron también un trazo: continuo para la plantilla, de rayas para el combo, de puntos para la tecla segura. Además, cada tecla llevaba en la esquina una figura de 6 puntos, un círculo, un rombo o un cuadrado.

A las 11:05 las figuras se fueron. Las rayas se quedaron.

## La app contaba otra historia

El teclado no es el único sitio donde aparecen tus fragmentos. La app los muestra como tarjetas grandes, y la app tenía sus propias ideas.

![Qué significaban el color, el símbolo y el borde en cada fecha, en el teclado y en la app]({img}/meanings.png "Sacado de los commits. Durante seis días, el mismo combo fue naranja en un sitio y azul en el otro.")

En las tarjetas, el color llenaba la tarjeta entera y significaba el tipo. Las plantillas eran moradas y los combos, azules. En el teclado, desde aquel lunes por la noche, los combos eran naranjas. Así que un combo que guardabas era una tarjeta azul en la app y un contorno naranja en el teclado, y nada te decía que eran lo mismo.

El 31 de mayo les di la vuelta a las tarjetas. El color pasó a significar la categoría en la que habías puesto el fragmento, y el tipo se fue a un icono pequeño arriba a la izquierda, con el símbolo de la categoría arriba a la derecha. Justo después de la medianoche del 2 de junio tuve que mover otra vez el icono de plantilla, porque al lado del símbolo de la categoría se leía como parte de ella. Nueve minutos después, las tarjetas recibieron los bordes del teclado: morado continuo, naranja de rayas, gris de puntos. El comentario que hay encima en el código decía que eran «exactamente iguales» a los del teclado.

Eran iguales porque alguien los había copiado a mano, y lo seguirían siendo solo mientras nadie editara una copia sin la otra. El 5 de agosto puse las reglas en un único archivo que leen tanto la app como el teclado, y escribí el motivo arriba del todo: con dos copias, cambiar una hace que se separen sin hacer ruido.

## Apagado, y luego apagado otra vez

El 9 de junio las marcas recibieron un interruptor en los ajustes, y el interruptor venía apagado para la gente nueva. Pero no estaba apagado para todos. Había dos cosas que podían encenderlo sin que lo tocaras.

La primera era un ajuste más antiguo, el de los símbolos de categoría. Cuando llegó el interruptor nuevo, a quien había encendido expresamente el antiguo se le trasladó la elección, así que sus teclas conservaron las marcas. La segunda era una opción del propio iPhone, Differentiate Without Color (diferenciar sin color). Si la tenías activada, las marcas se mostraban siempre, dijera lo que dijera mi interruptor.

También había una marca que ignoraba el interruptor por completo. El candado de las teclas seguras se dibujaba en todas ellas, en todos los teclados, todo el tiempo.

El 14 de julio fui en la dirección contraria. El candado pasó a depender del interruptor. Los bordes de las teclas normales también, así que por defecto una tecla era su fondo y una sombra suave. Y el traslado desde el ajuste antiguo, dice el commit, les había estado devolviendo los símbolos a algunas personas, de modo que la app apagó las marcas una vez para todo el mundo. Enciéndelas en los ajustes, dice la nota, si las quieres.

La excepción de Differentiate Without Color sobrevivió ese día, mencionada por su nombre. Dos días después, dentro de un rediseño mucho mayor, se quitó de todas partes. Ese commit no da ningún motivo. Desde entonces las marcas obedecen a mi interruptor y a nada más.

## Lo que sobrevivió

Los colores no. En noviembre alguien avisó de que había cambiado el color del teclado a azul y los bordes de algunas teclas seguían de un morado rosáceo. Eran los bordes de las plantillas, y el morado llevaba fijo en el código desde aquella noche de mayo. Ahora el borde de una plantilla es del color que hayas elegido para el teclado. El tipo lo dice la línea: continua, de rayas o de puntos. La idea de las 11:02, pensada para quien no ve bien el color, resultó ser la parte capaz de llevar el significado por sí sola.

Este es el teclado tal como se publica, con el interruptor en su posición inicial.

![El teclado de hoy, con teclas lisas y un combo que muestra su contador de pasos]({img}/now.png "El teclado de las capturas del App Store. Solo el combo muestra algo, y es un contador, no una marca.")

Se parece mucho al de las 10:42 del 25 de mayo. Lo único que hay en estas teclas aparte del título es la flecha del combo y «1/3», que te dice qué valor escribirá la próxima pulsación. No es una insignia que diga qué tipo de tecla es. Es la tecla diciéndote en qué punto de su lista está.

Hay una pantalla en la que decidí que los tipos tienen que verse diga lo que diga el interruptor. Cuando traes un montón de fragmentos a la vez, la app te enseña las teclas en que se van a convertir, y ahí un combo siempre muestra cuántos pasos tiene. El comentario del código lo explica en una línea: en esa pantalla, distinguir los fragmentos de los combos es la razón por la que existe la pantalla.

En todo lo demás dejé que hablara el título. Si prefieres ver las líneas, el interruptor está en los ajustes de [ClipKeyboard]({app}), y las de rayas siguen siendo los combos.
