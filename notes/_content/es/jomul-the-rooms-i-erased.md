---
title: El muñeco de nieve duró trece horas
description: El primer día de mi app de juguetes para niños pequeños le di a cada juego una habitación, un paisaje y alguien mirando. A la mañana siguiente lo quité todo y dejé solo lo que una mano puede tocar.
---
A las 21:34 del 5 de diciembre le puse un muñeco de nieve a un juego de asar batatas. Estaba en un callejón nevado con huellas delante, junto a un gato que se calentaba las patas al fuego, bajo una farola cuya luz caía en círculo sobre la nieve.

A las 10:55 de la mañana siguiente lo borré, junto con el callejón, la farola, las huellas y el gato.

[Jomul Jomul]({app}) es una aldea de juguetes de madera para niños pequeños. Tocas una casa y entras, y dentro hay algo que hacer con las manos: asar batatas, preparar una pizza, tomarle la temperatura a un conejo de juguete. Todo lo que hay está dibujado con código, no pintado en un editor de imágenes, y eso importa en esta historia. Añadir un muñeco de nieve significa escribir las líneas que dibujan un muñeco de nieve. Quitarlo significa borrarlas.

## Un día de habitaciones

El primer commit es del 5 de diciembre, y a lo largo de ese día los juegos fueron recibiendo lugares donde suceder.

Los mensajes de los commits son sobre todo listas de cosas. Los ocho juegos del cuarto de juguetes recibieron una sala de juegos detrás, vetas de madera y caras. El del médico recibió una consulta, expresiones en las caras de los pacientes y una bandeja para los instrumentos. Hacer pompas y volar una cometa recibieron un cielo con profundidad: nubes, globos aerostáticos, una bandada de pájaros, cometas de otros niños a lo lejos. El oso que sujeta el hilo de la cometa se quedaba en lo alto de una colina, incluso cuando la cometa subía muchísimo. En el iPad hay más sitio, así que las paredes vacías se llenaron de cosas. Paneles de madera y un armario de juguetes en el cuarto de los bloques. Piedras para pisar, una tina y un macizo de flores en el patio de la colada. Cuencos y platos alrededor de la mesa donde se juega con la masa.

Luego las batatas recibieron el callejón nevado, a las 21:34 de esa noche.

Nada de eso fue un error en el sentido de un fallo de código. Todo funcionaba. Era un trabajo cuidadoso, y sobre todo en el iPad llenaba una pantalla grande que, si no, habría quedado desnuda.

## A la mañana siguiente

El 6 de diciembre escribí en el archivo de tareas del proyecto una sección llamada «Opiniones después de probarla». Dos de sus puntos citan lo que me dijeron. La trompeta era demasiado difícil, así que quité ese juego. La música de fondo era caótica, así que la reescribí.

El tercer punto no cita a nadie. Solo dice lo que hice. De 89 juegos, y de los 12 juguetes más antiguos que la app tenía de antes, quité las habitaciones decoradas, el paisaje y los amigos que están alrededor mirando, y dejé solo las cosas que se tocan con las manos. Detrás de cada juego hay ahora un único color liso, a veces con un suelo.

Fue un solo commit.

![Líneas eliminadas por archivo en ese único commit]({img}/lines.png "Del propio commit. El juego de la trompeta se borró entero. Todas las demás barras son juegos que siguieron funcionando con menos cosas alrededor.")

Algunos de esos números son un cielo entero. El juego de la cometa perdió la colina ventosa, las montañas lejanas, los árboles, el molino, los macizos de flores, las nubes junto al horizonte, la bandada de pájaros y los globos aerostáticos. El pato de arrastre perdió un charco, un puentecito y un macizo de flores con mariposas.

El juego de las batatas es bueno para mirarlo de cerca, porque los comentarios de su código nombran lo que había.

![Lo que se quitó de un juego y lo que se conservó]({img}/scene.gif "Nombres tomados de los comentarios y del código de dibujo del juego de las batatas, antes y después del 6 de diciembre. No es una imagen de la pantalla.")

Lo que queda es el bidón, la caja de batatas, un abanico para avivar el fuego, unas pinzas para sacarlas, una mesa donde ponerlas, y dos amigos, un oso y un zorro, que soplan las batatas y se las comen. Antes había un tercer amigo, un gato. Era el que se calentaba las patas, mirando.

Esa es la línea que traza el commit, hasta donde yo sé leerlo. Un amigo que participa en el juego se queda. Un amigo que solo mira se va. En el juego de la pizza de hoy, un gato y un zorro esperan junto al horno, cada uno con un globo de pensamiento que muestra el ingrediente que quiere. Son parte del juego. Se quedaron.

![Los juegos del médico y de la pizza tal como son ahora]({img}/now.png "Pantallas reales de la app, tomadas después del 6 de diciembre. Un color liso detrás, y solo las cosas con las que se juega.")

## Qué más se volvió más callado

La música es el único cambio en el que la opinión quedó por escrito, así que puedo mostrarla.

Antes del 6 de diciembre cada lugar de la app tenía una melodía inventada sobre la marcha a partir de una escala de cinco notas, con un tempo y un instrumento fijos por lugar. La aldea principal sonaba a 84 pulsaciones por minuto, con una nota en casi cada medio pulso. Después de reescribirla, ese mismo lugar suena a 66, la melodía tiene una o dos notas por compás, y cada ocho compases descansa dos. Cuando entras en un sitio nuevo te saluda con cuatro notas que suben, y luego se aparta.

Puse las dos versiones del código en un pequeño script e hice sonar un minuto de cada una en la aldea principal, sin que nadie tocara nada.

![Las notas de un minuto de música en la aldea principal, antes y después]({img}/music.png "Las dos melodías están generadas con las reglas de la propia app para la aldea principal. El hueco de la fila de abajo son los dos compases de descanso.")

Son 105 notas de melodía que bajan a 26. Y eso es sin nadie jugando. En el código nuevo, si un juguete ha sonado en los últimos tres segundos, la melodía se detiene y debajo sigue solo una nota grave.

Con ella llegaron dos cambios más pequeños. Todos los sonidos de los juguetes estaban escritos en do mayor. Ahora cada uno se traslada a la tonalidad de la música del lugar donde estás, así que tocar un tambor en una aldea cuya música está en otra tonalidad no choca con ella. Y en los 20 juegos en los que se trata de tocar un instrumento, cantar o escuchar una voz, la música de fondo se detiene por completo.

Todo esto apunta en la misma dirección que las habitaciones. El sonido que hace el niño debería ser lo que más se oiga en la pantalla, y lo que el niño tiene en la mano debería ser lo que más claro se vea.

## Lo que no anoté

Por el registro no sé qué me hizo quitar las habitaciones, más allá de lo que dice el archivo de tareas. No dice quién probó la app ni qué hizo con ella. No dice si alguien dijo «demasiado cargado» sobre los dibujos, igual que de la música dijeron que era caótica. Dice que se quitaron los fondos, cómo, y qué se conservó.

También sé lo que no se comprobó. La nota dice que después del cambio miré 16 de los juegos en un teléfono en vertical, y que no había visto los demás, ni ninguno en horizontal, ni en un iPad. El iPad era donde había ido a parar la mayor parte de la decoración.

## La regla de después

La prueba más clara de que no fue cosa de una sola vez es el día siguiente. El 7 de diciembre añadí cinco juegos nuevos para llenar huecos en dos de las aldeas: un libro de colorear y aviones de papel en el taller de manualidades, y un coche de cuerda, un inflador de globos y un yoyó en la juguetería. El commit enumera dos reglas para ellos. Cada uno usa un movimiento de la mano que no use ya otro juego. Y cada uno es solo el juguete, sin fondo decorado.

Así que las trece horas del muñeco de nieve no fueron el final de decorar. Fueron el final de decorar primero. Los juegos que llegaron después del 6 de diciembre partieron de un color liso, y cualquier cosa que entre ahora en la pantalla tiene que ser algo con lo que una mano pequeña pueda hacer algo.

Hoy hay una versión tranquila del callejón de las batatas en [Jomul Jomul]({app}). Es un fondo gris azulado, un suelo pálido, un bidón con fuego dentro, y un oso y un zorro a los que les gustaría una batata.
