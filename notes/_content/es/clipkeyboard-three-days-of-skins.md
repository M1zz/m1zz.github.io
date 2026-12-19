---
title: Teclas gruesas, un pueblo de píxeles y una bóveda, apagados en tres días
description: En una tarde de agosto le di a mi app de teclado teclas gruesas, cuatro aspectos y un pueblo que crecía en sus tarjetas. A la mañana siguiente lo apagué todo y descubrí con qué había estado cargando en realidad.
---
Entre las 3:17 y las 6:02 de la tarde del 5 de agosto, mi app de teclado recibió teclas gruesas que se hunden al pulsarlas, un clic, cuatro aspectos entre los que elegir y un pequeño pueblo de píxeles que crecía sobre tus fragmentos guardados. También había nieve en la que quedaban huellas, un pájaro y un gato. A las 8:01 de la mañana siguiente recibió una bóveda, una geoda y un minero de dibujos animados que te enseñaba a usarla.

A las 10:48 de esa misma mañana lo apagué todo.

Hago [ClipKeyboard]({app}). Guardas lo que estás cansado de escribir, como una dirección, un saludo o un número de cuenta, y cada cosa se convierte en una tecla de un teclado que funciona dentro de cualquier otra app. Este artículo trata de tres días de agosto en los que intenté que eso resultara encantador, y de lo que aprendí sobre la app al dar marcha atrás.

![Un pueblo de píxeles que crece en una tarjeta a medida que se usa]({img}/village.gif "Dibujado con la propia regla de la app del 5 de agosto: un brote por cada uso, una flor a los 4, un árbol a los 10, una casa a los 25.")

## Un sello y un presupuesto

Empezó el 4 de agosto con una frase que escribí al principio de un commit. Insertar un fragmento es como poner un sello. Presionas una vez, deja una marca y ya está.

Esa idea venía con una regla, y sigo pensando que la regla fue lo mejor que escribí esa semana. La llamé presupuesto de movimiento. Lo que más hace la gente en esta app, pulsar un fragmento guardado, ocurre entre 20 y 50 veces al día. Así que todo lo que ocurra con esa frecuencia tiene que ser corto y silencioso. Algo que pasa de vez en cuando puede durar un poco más. Solo algo que pasa una o dos veces llega a usar la pantalla entera.

![Los tres niveles del presupuesto de movimiento]({img}/budget.png "Del código del 4 de agosto. Estos tres números no han cambiado desde entonces.")

Si no lo respetas, escribí, una app que te ahorra tiempo empieza a gastarlo.

El resto de ese commit iba en la misma línea. La vibración al insertar un fragmento pasó del zumbido doble que iOS usa para las notificaciones a un solo toque firme, porque un patrón de notificación cuarenta veces al día era demasiado. La cuenta de cuántas veces habías usado un fragmento se convirtió en una marca que se oscurece, no en un número, porque un número se lee como una puntuación y hace que los bajos parezcan fracasos.

Todo eso era cuidadoso. La tarde siguiente no lo fue.

## Una tarde de teclas

A las 3:17 las teclas recibieron un faldón, el lateral de la tecla que se ve en un teclado de verdad. Pulsas una y se hunde por debajo de su propio borde. También recibió un clic. Usé el clic que ofrece el propio iOS, no un archivo de sonido mío, porque iOS solo lo reproduce si has activado los clics del teclado en tus ajustes. Si tienes el teléfono en silencio en una reunión, lo que haga ruido no puede ser mi teclado. Eso me dejó contento.

Diez minutos después, a las 3:27, había cuatro aspectos: Keycap (tecla con relieve), Mechanical (mecánico), Flat (plano) y Soft (suave). Un aspecto decidía cómo estaba hecha una tecla, no su color. El color ya tenía dos capas, un tema y tu propio color de tecla, y una tercera se habría peleado con ellas.

Ese commit también tiene una regla que escribí para proteger a la gente. Una actualización no debe cambiar el aspecto del teclado de nadie sin preguntar. Así que el aspecto por defecto era el que coincidía con cómo se veía el teclado hasta entonces.

Como se veía el teclado hasta entonces eran las teclas gruesas que yo había añadido diez minutos antes.

A las 5:01 el commit dice que las teclas con relieve son cuestión de gusto, y que quien prefiera las antiguas necesita un camino de vuelta. Ese camino fue un quinto aspecto llamado Classic (clásico), sin borde, sin brillo y con la sombra de siempre. El commit dice que sus valores no deben cambiarse nunca, porque «exactamente como era» es la única razón por la que existe. A las 5:52 Classic pasó a ser el aspecto por defecto. Las teclas con relieve eran para quien las eligiera.

![Los cinco aspectos de tecla y sus valores]({img}/skins.png)

## Cosas que viven en las tarjetas

Entremedias, a las 4:44, había añadido algo para la lista de dentro de la app. Lo llamé la capa viva.

Podías elegir un pueblo, nieve, un pájaro o un gato. Los dividí en cosas que se quedan y cosas que pasan. El pueblo y las huellas se calculaban a partir de cuánto habías usado cada fragmento, así que no se movían, no gastaban batería y seguían ahí en una captura de pantalla. El pájaro y el gato necesitaban temporizadores, así que se detenían en modo de bajo consumo o con Reducir movimiento activado.

Ya me había convencido a mí mismo de no hacer algunas cosas. La nieve no caía, porque la nieve que cae solo gasta batería y no deja nada. El gato no andaba por ahí todo el rato. En una herramienta que abres decenas de veces al día, algo que se mueve siempre pasa de gracioso a ruido al tercer día, así que el gato y el pájaro se asomaban cada minuto o dos y se iban. El pueblo no tenía ni una imagen. Cada edificio era una cuadrícula de 8 por 8 letras en el código, y su sitio salía del número de usos, no del azar. Si se moviera cada vez que te desplazas, parecería decoración y no algo que has construido.

A las 6:02 arreglé tres motivos por los que elegir el pueblo parecía no hacer nada. La mayoría de las tarjetas no se habían usado nunca, y una tarjeta con cero usos no dibujaba nada, así que encender el aspecto parecía no encender nada. Para eso puse una parcela de tierra vacía. La nieve y las huellas se dibujaban encima de los títulos y los tapaban. Y cambiar el ajuste no redibujaba la lista. También añadí pruebas que dibujan la capa en una imagen y cuentan los píxeles de color. La regla que planificaba el pueblo estaba bien. El dibujo había fallado en silencio, y ninguna prueba había mirado el dibujo.

## Una bóveda, una geoda y un minero

A las 8:01 de la mañana siguiente llegó el commit más grande de los tres días. Un aspecto de bóveda que se llenaba de monedas de píxeles a medida que la app contaba el tiempo que habías ahorrado. Una geoda que se agrietaba un poco más cada vez que usabas un fragmento y soltaba una gema cada tres. Y una nueva guía para el primer uso, conducida por un minero animado, que te hacía hacer las cosas en vez de leer sobre ellas.

El minero era un vídeo con fondo transparente, así que podía estar de pie en cualquier pantalla. Las instalaciones nuevas recibían la bóveda como aspecto por defecto.

## 10:48

Menos de tres horas después escribí otro tipo de commit. Empieza así: el valor de esta app no está en la lista. Está en el momento en que sacas algo con el teclado, en otra app.

Al abrir la app veías una lista de tarjetas. Alguien que hubiera instalado el teclado y no lo hubiera usado nunca podía mirar esa lista y seguir sin saber qué tenía. Así que la primera pantalla pasó a ser ese momento. Una burbuja de chat, un campo de texto y el teclado de verdad, el mismo código que funciona dentro de otras apps, con tus fragmentos encima.

Apagué todos los aspectos del día anterior, en las teclas y en las tarjetas, con un valor para cada uno. Me aseguré de que dos cosas ocurrieran juntas. Los aspectos desaparecieron de los ajustes, y quien hubiera elegido uno volvió al aspecto por defecto. Si no puedes elegir algo pero tu pantalla sigue viéndose distinta de la de todos los demás, eso es peor que cualquiera de las dos cosas. Las instalaciones nuevas dejaron de recibir la bóveda.

Luego saqué las imágenes. El commit dice unos 5,2 MB. Cuando sumé los archivos que había borrado, más de la mitad no tenía nada que ver con los aspectos.

![De qué estaban hechos los 5,2 MB]({img}/weight.png "Tamaños de los archivos borrados en ese commit, sumados por grupo.")

Tres megabytes eran imágenes del tutorial a las que ya no hacía referencia nada en el código. Otros 400 kilobytes eran imágenes de una bienvenida antigua, tampoco usadas. El minero y la geoda sumaban alrededor de 1,7 MB entre los dos. Había ido a buscar el peso de las ideas de un día y encontré las sobras de otras anteriores, que habían ido viajando dentro de la app.

## Guardado, apagado

A las 3:07 de esa tarde, recogiendo, dejé escrito lo que conservaba a propósito. El código de los aspectos no estaba muerto, estaba apagado. Para recuperarlo bastaría con cambiar un valor a true.

Eso dejó de ser verdad más tarde. El 30 de agosto, tras más avisos de cosas mal dibujadas en la lista, convertí cada tarjeta en una sola superficie plana. El grosor, la sombra y los dibujos de la capa viva salieron de las tarjetas en ese commit. El 1 de septiembre una limpieza borró nueve tipos que ya no usaba nada, y algunos eran partes de la bóveda.

![Los commits del 4 al 6 de agosto]({img}/days.png)

Los archivos de los aspectos siguen en el proyecto. El teclado todavía tiene el código para dibujar una tecla gruesa, y todos los sitios donde pregunta qué aspecto usar pasan por una función que, por ahora, siempre responde Classic. El archivo de la geoda tiene arriba una nota que dice que sus imágenes ya no están y que hay que devolverlas antes de que nadie la encienda. Así que un valor recuperaría los aspectos de las teclas. No recuperaría el pueblo.

Dos semanas después le puse un cocodrilo a la app entera, y también lo quité. Esa es otra historia.

## Lo que se quedó

Si miras lo que queda de esos tres días, son las cosas pequeñas. El presupuesto de movimiento sigue en el código con los mismos tres números, 0,18, 0,42 y 0,90 segundos. El toque único y firme sigue siendo la sensación de insertar un fragmento.

Y el clic de las 3:17 del 5 de agosto sigue ahí. Suena con cada tecla, pero solo si has activado los clics del teclado en iOS. De todo lo que hice esa tarde, lo que queda es lo que primero le pide permiso a tu teléfono.

Ahora las teclas de [ClipKeyboard]({app}) son planas y silenciosas. Si quieres el clic, está en los ajustes de sonido del propio iPhone, en la respuesta del teclado, no en los míos.
