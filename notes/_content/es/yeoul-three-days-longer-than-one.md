---
title: Tres días deberían verse más largos que uno
description: Hice una línea de tiempo en la que el espacio entre dos momentos es el tiempo que pasó. Después medí mis propias capturas de pantalla de la tienda.
---
En una lista, todo está a la misma distancia de todo lo demás. La vuelta a casa del hospital con un bebé queda justo debajo del nacimiento, y el primer cumpleaños queda justo debajo de la primera papilla. Uno de esos intervalos fue de tres días. El otro, de seis meses.

Hago [Yeoul]({app}), una línea de tiempo que dibuja los intervalos. Anotas un momento, con una foto si quieres, y los momentos cuelgan de una línea vertical. El espacio entre dos de ellos depende de cuánto tiempo pasó. Tres días y cinco días se dibujan de tres a cinco.

Esa última frase está en la descripción de la app desde el primer commit. Tengo una prueba que la comprueba. Mientras escribía este artículo la medí en las pantallas reales, y es cierta menos veces de lo que yo pensaba.

![Tres momentos separados por tres y cinco días, que se van apretando a medida que la línea de tiempo se alarga]({img}/shrink.gif "La regla de espaciado de la propia app. En los tres primeros momentos no cambia nada. Solo se añade uno posterior. Un punto es la unidad de longitud del iPhone.")

## Una sola escala para todo

La primera versión es de la mañana del 4 de septiembre. Su regla principal es un único número para cada línea de tiempo: cuántos puntos de pantalla vale un día.

Usar un solo número para toda la línea es lo que la hace honesta. Una semana mide lo mismo arriba que abajo, así que puedes comparar dos intervalos cualesquiera con solo mirar. La app elige el número de modo que la línea de tiempo entera salga de unos 2.400 puntos de alto, unas tres pantallas de iPhone, y un día nunca recibe más de 40.

Luego hay dos límites. Un intervalo no puede ser menor de 26 puntos, porque las tarjetas se tocarían y no quedaría sitio para la etiqueta. Y no puede ser mayor de 560, porque nadie quiere desplazarse a través de cuatro años de nada.

Un intervalo que llega al límite superior se recorta, y la app lo dice. La línea se convierte en puntos, y al lado puedes leer cuánto duró de verdad, por ejemplo 2 yr 4 mo (2 años y 4 meses).

Lo probé todo con tres días y cinco días. En la pantalla del simulador salieron 285 y 475 píxeles, que es exactamente tres a cinco. Puse los dos números en la nota de aquel primer commit.

## La prueba equivocada

Fíjate en lo que había probado. Tres días y cinco días hacen una línea de tiempo de ocho días.

En octubre escribí pruebas en condiciones, para que la app se revisara antes de cada versión. Una de ellas tiene un comentario que dice que esta es la promesa de la app. Construye una línea de tiempo de ocho días de largo y confirma el tres a cinco. Pasa siempre, y pasaría cualquier día del año, porque nunca se cruza con la vida de nadie.

Las líneas de tiempo reales son largas. Si la tuya abarca un año, a un día le tocan unos seis puntos y medio, y tres días necesitarían veinte. El mínimo es 26, así que tres días reciben 26. Un día también. Una sola tarde también.

Eso se puede convertir en una regla. Cualquier intervalo más corto que más o menos el uno por ciento de la línea de tiempo entera se dibuja con el mínimo. En cuanto tu línea de tiempo mide 277 días, tres días y un día son la misma imagen. Cualquier intervalo más largo que más o menos el 23 por ciento se recorta. Entre esos dos, la promesa se cumple.

![Para líneas de tiempo de ocho días a diez años, qué intervalos están a escala]({img}/limits.png "Calculado a partir de la regla de la app. Cada barra muestra todos los intervalos posibles en una línea de tiempo de esa longitud. La escala de arriba crece por múltiplos, así que la parte naranja es más pequeña en días de lo que parece.")

## Estaba en las capturas

Tengo líneas de tiempo de ejemplo para las imágenes del App Store. Una de ellas son tres años de viajes, e incluye una visita corta a Islandia: llegada, dos días, una cascada, tres días, otra cascada.

Yeoul también puede reunir todos los momentos que llevan la misma etiqueta y dibujar con ellos una línea de tiempo nueva. Así que hay una segunda captura que muestra solo la parte de Islandia, las mismas tres tarjetas.

![Los mismos tres momentos dentro de una línea de tiempo de tres años y por separado]({img}/store.png "Dos de mis propias capturas del App Store, con el espacio entre las tarjetas en puntos. Izquierda: dos días y tres días son iguales. Derecha: dos a tres.")

Hice las dos imágenes para lucir una app cuyo argumento de venta es que los intervalos son distintos. En la de la izquierda, no lo son.

La de la derecha demuestra que la idea sí funciona. Cuando la línea de tiempo solo mide cinco días, dos días y tres días salen con 80 y 120. Había construido la vista de etiquetas para juntar momentos de sitios distintos. Resulta que también es una lupa, porque cuando tomas menos momentos, los días recuperan su tamaño.

## Solo reconoce uno de los dos

Esta es la parte que me molesta más que los límites. A los dos extremos no se los trata igual.

![Seis intervalos de una línea de tiempo de tres años, a escala y tal como se dibujan]({img}/six.png "Los seis intervalos de los viajes de ejemplo. El gris de arriba es lo que pide la escala, y debajo está lo que dibuja la app.")

Cuando un intervalo se recorta, te salen puntos. Cuando un intervalo se estira, no te sale nada. La línea es continua, igual que las líneas que están a escala. Mi prueba de octubre incluso se asegura de ello: comprueba que un intervalo corto retenido en el mínimo no quede marcado.

Recortar quita algo, y es fácil ver por qué eso necesita una marca. Darle a un intervalo corto algo de espacio de más parece inofensivo. Pero una línea continua dice «esto está a escala», y en esta línea de tiempo lo dice junto a un intervalo al que se ha hecho cuatro veces más alto.

El extremo largo tiene una versión más pequeña del mismo problema. En los viajes de ejemplo, 282 días y 656 días aparecen los dos con puntos y los dos con exactamente 560 puntos. Uno es más del doble del otro. Solo lo que está escrito junto a la línea los distingue.

Entonces ese texto carga con mucho peso. Está en cada intervalo, y tiene un defecto propio. La app recuerda la hora del día junto con la fecha, aunque solo te muestra la fecha. Anota un momento a las nueve de la noche y otro a las ocho de la mañana siguiente, y solo han pasado once horas, así que la etiqueta dice «Same day» (mismo día). Es algo pequeño de arreglar. También está en el único sitio del que yo dependía para que fuera correcto cuando el dibujo no lo es.

## Las tarjetas también tienen altura

Una medida más. Los espacios de la derecha de aquella imagen son 80 y 120, como debe ser. Pero ¿es eso lo que ves?

Hay un punto junto a cada tarjeta, y una línea que pasa por los puntos. El ojo va de punto a punto. Esa distancia incluye la tarjeta que hay en medio, y las tarjetas no son todas del mismo tamaño. La de la foto grande mide 193 puntos de alto, la siguiente 157.

![La misma captura, medida de punto a punto]({img}/dots.png "La línea de tiempo de la etiqueta de antes. Entre las tarjetas es dos a tres. Entre los puntos es casi uno a uno.")

Dos días son 274 y tres días son 284. El espacio guarda la proporción y la imagen no.

Mi sitio web comete una versión más pulcra del mismo error. Tiene una pequeña demostración que usa los números de la app, dibujada más pequeña, con una altura fija para cada entrada. Una nota en su código dice que los dos primeros intervalos se ven de tres a cinco. De punto a punto, son tres a cuatro.

## Un nombre de una sola letra

La app tuvo otro nombre durante su primera mañana. Se llamaba Gyeol, una palabra coreana que significa veta, como la veta de la madera. El primer icono llevaba ese único carácter sobre un fondo de líneas pautadas muy tenues.

En coreano se escribe con un solo carácter, y el App Store quiere un nombre de al menos dos. Así que poco más de una hora después de terminar el icono, fue sustituido. Yeoul es un tramo de un arroyo donde el agua corre poco profunda y rápida.

![Los tres iconos]({img}/names.png "El primer icono dice Gyeol, el segundo Yeoul. El tercero dibuja lo que significa la palabra: agua que se curva alrededor de unas piedras.")

El nombre antiguo sigue ahí si lo buscas. Mi página web de la app tiene Gyeol en su dirección, porque cambiarla rompería el enlace de la tienda.

Otra palabra tardó más. Hasta el 10 de noviembre, la versión coreana llamaba a cada entrada sageon. Significa suceso, y también es como se le llama a un caso policial. Alguien que usaba la app señaló que sonaba a accidentes e incidentes, y ahora es un momento.

## Lo que prometería hoy

En noviembre añadí un ajuste que hace que todos los intervalos tengan la misma altura. El tiempo transcurrido sigue escrito al lado, pero el dibujo no afirma nada. Comparado con lo que he medido aquí, es el modo más honesto que tiene la app, lo cual resulta un poco incómodo de decir del interruptor que apaga la idea principal.

La idea principal sigue valiendo para un viaje, unas semanas, los primeros meses de algo. Para una línea de tiempo de años, vale para los intervalos del medio, y los más pequeños necesitan una marca propia que diga que han recibido más espacio del que se ganaron. Eso todavía no lo he hecho.

![Yeoul hoy: una línea de tiempo, un momento abierto y el editor]({img}/app.png "La app de hoy con los viajes de ejemplo. En la primera imagen, el intervalo de 5 meses y 21 días es uno de los que están a escala.")

En [Yeoul]({app}) puedes dibujar dos líneas de tiempo gratis, con tantos momentos y fotos como quieras. Las cortas son las que mejor lo muestran. Si tienes una larga, etiqueta la semana que te importa y mírala por separado.
