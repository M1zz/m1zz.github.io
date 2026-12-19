---
title: Quité las casillas de la pantalla. Se quedaron en la app.
description: En julio un diario de comidas con fotos dejó de mostrar casillas de desayuno, almuerzo y cena. Por debajo, cada foto seguía teniendo que elegir una, y durante cinco meses eso siguió perdiendo fotos.
---
Te comes una galleta a las tres, algo de fruta a y media y un café con algo dulce un poco más tarde. Tomas una foto cada vez, porque esa es toda la gracia de un diario de comidas hecho de fotos. Esa noche falta una de las fotos. No hay ningún error. El diario tiene simplemente un refrigerio menos de los que comiste, y parece completo.

Hago [Sekki]({app}). El nombre significa en coreano las tres comidas de un día. Fotografías lo que comes, y el día se construye solo con las imágenes. Este texto trata de una decisión que tomé en julio, de la parte que no llevé hasta el final y de cuánto tardé en darme cuenta de que una misma elección estaba detrás de cinco errores distintos.

## Quitar las casillas

Hasta julio, Sekki se abría con una cuadrícula. Cada día era una fila de casillas: desayuno, almuerzo, cena y tres para refrigerios. Tocabas una casilla y tomabas una foto para ella.

El 26 de julio la cambié por un feed. La nota de diseño que escribí esa semana dice que el problema era la propia cuadrícula. Dibujaba por adelantado las casillas vacías, así que una casilla sin llenar se leía como un fracaso, por muy suave que fuera su color. La nueva pantalla de inicio mostraba solo lo que habías registrado de verdad, en orden de hora. Abajo había un botón. Lo pulsabas, tomabas una foto y la app deducía por el reloj de qué comida era.

Lo que no cambié fue la manera de guardar el diario. Cada día seguía siendo seis casillas con nombre: breakfast, lunch, dinner, snack1, snack2, snack3. El feed era una forma nueva de mirar las mismas seis cajas. El botón seguía teniendo que meter cada foto en una de ellas, y la regla para elegir cabía en unas líneas:

- de 5 a 10 de la mañana es desayuno
- de 11 a 3 es almuerzo
- de 4 de la tarde a 9 de la noche es cena
- todo lo demás es snack1

Y si esa casilla ya tenía una foto, la nueva la reemplazaba.

Había quitado las casillas de la pantalla y las había conservado como respuesta a "¿dónde va esto?". Casi todo lo que sigue es esa pregunta, que vuelve.

![Fechas de cada arreglo, de julio a diciembre]({img}/timeline.png "Todos son la misma pregunta: ¿en qué casilla va una foto nueva?")

## El entrenamiento que siempre era desayuno

Sekki tiene un segundo álbum para los entrenamientos. Usaba las mismas seis casillas y, durante un tiempo, ponía todos los entrenamientos en el desayuno, fuera la hora que fuera.

Así que una carrera por la noche iba a la casilla del desayuno, y solo podías registrar un entrenamiento al día. Lo arreglé el 31 de agosto usando también para los entrenamientos la regla del reloj.

Dos semanas después di con la siguiente capa. Un segundo entrenamiento en la misma parte del día caía en la misma casilla y reemplazaba al primero. El 16 de septiembre el botón de entrenamientos aprendió a buscar la siguiente casilla vacía. El commit dice "para no sobrescribir el registro anterior".

Ese era el momento de preguntarme si las comidas tenían el mismo problema. No lo hice. El arreglo entró solo en el botón de entrenamientos.

## El refrigerio que reemplazó al almuerzo

Pasó otro mes. El 17 de octubre anoté lo que estaba ocurriendo en el feed de comidas: si fotografiabas el almuerzo y luego tomabas algo por la tarde, la foto del refrigerio reemplazaba al almuerzo.

Con la regla delante se ve por qué. El almuerzo duraba hasta las 3:59. Un refrigerio a las 2:30 era almuerzo para la app, el almuerzo ya tenía una foto, y la nueva ocupaba su lugar. Uno a las 5 era cena. Todo lo posterior a las 10 de la noche era snack1, y también lo era cualquier otro refrigerio nocturno que viniera después.

El arreglo hacía lo razonable. Si la comida de esa hora ya está registrada, ve a una casilla de refrigerio. Elige la que corresponde a ese momento del día y, si está ocupada, prueba las otras dos.

¿Y si las tres estaban ocupadas? El comentario que dejé en el código es honesto. La foto nueva reemplaza la casilla de refrigerio de ese momento del día. Tres refrigerios me parecían muchos.

Dos días después repasé cada pantalla, cada notificación, cada frase de Siri y cada etiqueta de VoiceOver, y cambié "Snack 1", "Snack 2" y "Snack 3" por un simple "Snack". Nadie debería tener que ver casillas numeradas que nunca eligió. Las claves de almacenamiento se quedaron como estaban. Así que escondí las casillas por segunda vez, y seguían decidiendo adónde iba cada foto.

## Tres, luego nueve, luego veinte

El 26 de noviembre llegó una reseña: si comes refrigerios varias veces al día, uno nuevo cambia el anterior. Con tres casillas de refrigerio, el cuarto del día reemplazaba al que compartiera su momento del día.

![Con la regla de octubre, un cuarto refrigerio cae sobre el de las 14:00]({img}/fourth.gif "La regla de octubre para elegir casilla, reproducida sobre seis casillas. Las fotos son las imágenes de muestra de la app.")

Subí a nueve el número de casillas de refrigerio.

El 14 de diciembre lo subí a veinte, porque el décimo refrigerio también reemplazaba a uno. Esta vez cambié además lo que pasa cuando ya no queda sitio. Si la casilla que se iba a sobrescribir ya tiene sus fotos, la imagen nueva se añade a ese registro como una foto más, y no se reemplaza nada.

Quería ver toda la historia en un solo sitio, así que para este artículo copié cada versión de la regla en un pequeño script y pasé el mismo día por las cuatro: desayuno a las 8, almuerzo a las 12:30, cena a las 7 y un número distinto de refrigerios.

![Cuántas fotos siguen en el diario al final del día con cada regla]({img}/kept.png "Cada columna es la regla de casillas de esa fecha. El verde significa que sobrevivieron todas las fotos.")

La columna de la izquierda es el feed de julio. Pierde fotos con tres refrigerios, porque el reloj manda al almuerzo los de la tarde. Cada arreglo posterior empuja el naranja más abajo. Solo la última columna es verde hasta el final, y solo porque dejó de reemplazar cosas por completo.

## El refrigerio que venía primero

La misma regla tenía otra manera de equivocarse, y no tenía que ver con contar.

El 30 de noviembre alguien escribió que su primera comida del día es a las 4 de la tarde, y que no todo el mundo come con un horario de nueve a seis. Con las horas fijas, las 4 de la tarde son cena. Así que la primera comida de esa persona iba a la cena todos los días, lo que comiera después tenía que encontrar otra casilla, y el diario describía un día que no era el suyo.

![Las horas fijas comparadas con unas horas elegidas por el usuario]({img}/hours.png "El gris es la hora de los refrigerios. La segunda fila es un ejemplo de las horas que alguien podría poner.")

Ahora puedes fijar tus propias horas de comida en los ajustes. Cada comida empieza dos horas antes de la hora que le des, o a medio camino desde la comida anterior si están cerca. La última comida dura cuatro horas después de su hora. Todo lo que cae fuera de esas franjas es hora de refrigerio. El día da la vuelta, así que una cena después de medianoche sigue contando como la cena de ese mismo día. Si nunca has cambiado las horas, conservas las fijas de siempre.

Esa es la versión de la regla del reloj que la app usa ahora. Decide a qué comida pertenece una foto, a qué hora te propone la app que la comiste y a qué casilla va un refrigerio.

## Por qué las casillas siguen ahí

La pregunta obvia es por qué no borré las casillas en julio y guardé cada foto como su propia entrada, sin nada que llenar.

El código da una razón concreta. La casilla es la dirección de una foto dentro del diario. Tu diario se sincroniza entre tus propios dispositivos por iCloud, y cada registro sincronizado lleva en el nombre el álbum, el día y la casilla, y termina en algo como snack4. La casilla es la parte que no se mueve cuando editas una entrada, así que es aquello en lo que se ponen de acuerdo los dos teléfonos. Cuando añadí de snack4 a snack9, y más tarde de snack10 a snack20, solo agregué nombres al final. Los nombres anteriores no cambiaron, así que nada de lo ya guardado tuvo que moverse, y un teléfono con una versión anterior de la app simplemente se salta las casillas que no reconoce.

Quitarlas tiene ese precio de verdad, y eso explica por qué cada arreglo fue "añadir más" en lugar de "empezar de nuevo". No explica por qué tardé cinco meses en ver que todos eran el mismo error. Creo que la respuesta a eso es el rediseño. En cuanto la pantalla dejó de mostrar casillas, dejé de pensar en ellas, y cada error llegó con la cara de otra cosa: un problema de entrenamientos, uno de almuerzos, uno de refrigerios, el día poco común de una persona.

## Lo que queda

La regla de hoy tiene tres pasos. Si la comida de esta hora está libre, la foto va ahí. Si no, va a una casilla de refrigerio libre, empezando por la que encaja con el momento del día. Si las veinte están ocupadas, la foto se añade al registro existente en lugar de reemplazarlo.

![El feed de inicio de Sekki con un botón Log Snack abajo]({img}/app.png "El feed de hoy, con comidas de muestra. El botón ya sabe que la próxima foto será un refrigerio.")

El botón te dice adónde va la próxima foto antes de que la tomes. Con desayuno, almuerzo y cena registrados, pone Log Snack (registrar refrigerio).

Las propias notas del código siguen mencionando un hueco. Un registro de refrigerio puede llevar sus fotos originales y cuatro más. Si de algún modo llenas las veinte casillas de refrigerio y luego añades cinco fotos más a la misma, la última reemplaza algo. Eso lo dejé estar. Hacen falta más de veinticinco refrigerios en un día.

La mayoría de estos errores tiene ahora una prueba, con el arreglo escrito en el nombre. La más nueva registra tres comidas, luego toma veinte refrigerios a partir de la una de la tarde, con un minuto entre uno y otro, y comprueba que las veinte fotos siguen siendo distintas. Pasa. También es el día más ajetreado que nadie va a tener en [Sekki]({app}), y no estoy seguro de que esta prueba sea la última.
