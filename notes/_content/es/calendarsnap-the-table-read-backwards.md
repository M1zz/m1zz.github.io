---
title: El árabe lee la tabla desde el otro lado
description: Añadir el árabe a una app de calendario significó otras cifras, otro orden de fecha, un segundo calendario y tablas que van de derecha a izquierda. También sacó a la luz un error que no tenía nada que ver con el árabe.
---
En un aviso escolar en árabe, ١٢/٧ significa el doce de julio. Antes del 22 de noviembre, mi app no habría leído ahí nada en absoluto. Enséñale las cifras y lee el siete de diciembre. Enséñale también el orden y cae en el día correcto, en un calendario que muchos teléfonos de habla árabe no usan por defecto.

Hago [Kids Schedule]({app}). Fotografías el calendario mensual o un aviso que llega a casa de la guardería o del colegio, y la app lee las fechas y las convierte en una agenda con recordatorios. Empezó en coreano. El 22 de octubre ganó veintitrés idiomas más en un solo día, y todos esos commits tienen la misma forma: traducción de la app, texto de la tienda, notas de la versión.

El árabe se añadió en la mañana del 22 de noviembre, y sus commits tienen otra forma. Tocan el lector de fotos, el intérprete de fechas, la cuadrícula del mes, el widget y la manera en que la app elige un calendario. La traducción es una línea de siete en el primer commit. Este texto trata de las otras seis, y de un error que el trabajo destapó en un sitio donde yo no estaba mirando.

## Cifras que no eran números

El árabe tiene sus propias cifras. ١٢ es doce. Los teléfonos de varios países de habla árabe las muestran por defecto, y un aviso puede estar escrito con ellas.

El lector de fechas de la app busca patrones como "número, barra, número". Comprobé lo que el código antiguo hacía con ١٢/٧. El patrón coincide, porque para el patrón una cifra es una cifra. Luego el código convierte el texto encontrado en un número, y ese paso solo entiende del 0 al 9. No recibe nada, así que no hay fecha. La línea pasa entonces al buscador de fechas de Apple, que tampoco encuentra nada.

El arreglo es pequeño. Cada línea que devuelve el lector de fotos, y cada mensaje de texto pegado, pasa ahora por un paso que cambia las cifras árabes por 0 a 9 antes de que nada más la mire. Cuando la app está en árabe, también le pide al lector de fotos que lea árabe, si la versión de iOS del teléfono puede. Hasta entonces solo había pedido coreano e inglés.

## El día primero

Cuando ١٢/٧ se convierte en 12/7, el lector antiguo comete el error siguiente. En Corea una fecha escrita con barra lleva el mes primero, así que 12/7 es el siete de diciembre. Los avisos en árabe ponen primero el día. En árabe, la app lee ahora 12/7 como el doce de julio.

![Una fecha leída en tres pasos, con lo que habría hecho el código antiguo en cada uno]({img}/date.png "La fecha del calendario saudí se calculó en un Mac para el 12 de julio de 2026.")

Ese es el segundo paso de la imagen. El tercero me llevó más tiempo entenderlo.

## Un calendario que el teléfono no usa

Un teléfono configurado para Arabia Saudí usa por defecto el calendario islámico, con cifras árabes. Lo comprobé en un Mac: para esa región, el calendario del sistema es el de Umm al-Qura. En él, el 12 de julio de 2026 es el 27 de muharram de 1448.

Kids Schedule hace su propia aritmética de fechas en todas partes. Calcula en qué día de la semana cae el primero del mes, cuántos días tiene el mes, qué significa "este viernes" en un mensaje pegado. Si todo eso siguiera al teléfono, la cuadrícula en pantalla sería un mes islámico, mientras que cada evento leído de un aviso llevaría una fecha gregoriana. Y una misma pantalla podría mezclar ١٢ y 12.

Por eso, cuando la app funciona en árabe, usa el calendario gregoriano y las cifras del 0 al 9 para todo lo que muestra y cuenta. El comentario encima de ese código da el motivo. Los avisos de la guardería y del colegio vienen con fechas gregorianas, y el lector de fotos calcula años, meses y días gregorianos. Todos los demás idiomas siguen al teléfono, así que un teléfono tailandés que cuenta los años en la era budista sigue haciéndolo.

También se movió el fin de semana. La cuadrícula del mes pinta el domingo de rojo y el sábado de azul, a la manera coreana. En árabe el viernes es rojo y el sábado azul, el fin de semana de los países del Golfo. Las flechas del mes anterior y el siguiente apuntan ahora en el sentido de la lectura, así que "atrás" mira a la derecha.

![La app en árabe, la pantalla de escaneo y el calendario]({img}/app.png "De las capturas de la tienda. La semana corre desde la derecha, y el viernes es rojo.")

## La tabla desde el otro lado

Los avisos sobre salidas suelen venir en forma de tabla: fecha, lugar, clase. El lector de fotos no devuelve una tabla. Devuelve trozos de texto, cada uno con un recuadro que dice dónde estaba en la hoja. La app junta en una fila los trozos que están a la misma altura y los une en orden de izquierda a derecha, de modo que la fecha va primero y después el lugar y la clase.

En una tabla en árabe, la columna de la fecha está a la derecha. Unida de izquierda a derecha, la fila salía al revés: clase, lugar, fecha.

![Una fila de una tabla en árabe, unida en el orden antiguo y en el nuevo]({img}/order.png "La regla del código, aplicada a una fila. Las etiquetas están traducidas para que se puedan leer aquí.")

La regla es ahora que, si algún trozo de una fila tiene letras árabes, la fila se une desde el borde derecho. Eso es catorce minutos después del primer commit, y el mismo commit arregló también algo de puntuación. La pantalla de ajustes nombra los calendarios que añade entre comillas curvas como ‘this’. En una frase de derecha a izquierda, esas comillas se emparejaban mal en pantalla, así que en árabe los nombres van entre «comillas angulares», que el árabe usa, y las listas se separan con la coma árabe ، en lugar de la nuestra.

## El error que no era del árabe

El primer commit tiene una línea que no trata del árabe en absoluto. "El calendario mensual y el encabezado de los días siguen el primer día de la semana del teléfono. Solo lo hacía la vista semanal, así que en las regiones donde la semana empieza en lunes los días estaban una columna corridos."

Esto es lo que significa. La pestaña del calendario se puede plegar en una sola semana y desplegar en un mes. Desde agosto se abre plegada, así que la fila de la semana es lo primero que ves. La fila de letras de los días que hay encima empezaba siempre en domingo. La cuadrícula del mes también empezaba en domingo, así que el mes abierto estaba bien. Pero la semana plegada le preguntaba al teléfono dónde empieza una semana, y en Alemania, Francia o el Reino Unido el teléfono dice que el lunes.

![El mes plegándose en una semana, antes y después del arreglo]({img}/fold.gif "Las reglas antiguas, ejecutadas para noviembre de 2026 en un teléfono cuya semana empieza en lunes.")

Así que en esos teléfonos la primera pantalla del calendario ponía el lunes bajo la S (domingo), el miércoles bajo la T (martes) y el domingo rojo bajo la letra azul del sábado. Los teléfonos coreanos empiezan la semana en domingo, así que en Corea nada de esto podía aparecer, y hasta finales de octubre la app solo estaba en coreano. La primera versión en otros idiomas salió el 26 de octubre. El arreglo salió el 22 de noviembre, en la versión 1.0.8. Durante unas cuatro semanas, cualquiera cuyo teléfono empiece la semana en lunes vio cada día de la semana plegada bajo la letra equivocada.

Sin el árabe no lo habría encontrado. Para que el viernes fuera rojo tuve que dejar de dar por hecho qué columna era el domingo, y en el momento en que el encabezado se construyó a partir del primer día de la semana del teléfono, la semana y el mes discreparon de una manera en que nunca podrían hacerlo en coreano.

La nota de la versión 1.0.8 dice "Weeks start on the day you chose" (las semanas empiezan el día que elegiste). Es verdad. También es la manera más suave posible de describir un calendario que había estado poniendo los días bajo las letras equivocadas.

## Lo que puedo decir ahora

Todo lo anterior está en el código y en los commits de esa única mañana. Los ejemplos que he dibujado aquí están inventados para que encajen con las reglas. Lo que hace la app con un aviso real en árabe, fotografiado en ángulo sobre la mesa de la cocina, solo puedo descubrirlo con fotos reales, igual que se descubrió todo lo demás sobre la lectura de imágenes en esta app.

La semana plegada es la parte de la que estoy seguro. Si tu teléfono empieza la semana en lunes, abre la pestaña del calendario en [Kids Schedule]({app}) y el 18 de noviembre estará bajo la W (miércoles), donde le corresponde.
